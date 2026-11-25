#Requires -Version 5.1
<#
  Step 2/2 - slice the homework pages out of every lecture PDF listed in homework_pages.tsv.

  Usage:
    powershell -ExecutionPolicy Bypass -File _slice_homework.ps1            # one PDF per lecture
    powershell -ExecutionPolicy Bypass -File _slice_homework.ps1 -Png       # + one PNG per page
    powershell -ExecutionPolicy Bypass -File _slice_homework.ps1 -Only '2.5*'

  Reads homework_pages.tsv (produced by _extract.ps1). Edit that file or _overrides.tsv and re-run
  this script when a page range needs fixing - no re-scan required.
  The combined booklet is built separately by _make_merged_pdf.py, because pdfunite would keep the
  original embedded images (~155 MB) while the PNG based rebuild is ~10 MB.
  Keep this file ASCII-only (PowerShell 5.1 reads .ps1 as ANSI without a BOM).
#>
param(
    [string]$Tsv = (Join-Path $PSScriptRoot 'homework_pages.tsv'),
    [string]$Courseware = (Split-Path -Parent $PSScriptRoot),
    [switch]$Png,
    [string]$Only,
    [int]$Dpi = 130
)

$ErrorActionPreference = 'Continue'
$OUT  = $PSScriptRoot
$TMP  = Join-Path $env:TEMP ('hws_' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Force -Path $TMP | Out-Null

# poppler's pdfunite cannot open an output path containing non-ASCII characters on Windows,
# so every merged file is first written into the ASCII-only temp dir and then copied over.
function Unite-Pdf {
    param([string[]]$Parts, [string]$Destination)
    $stage = Join-Path $TMP ('m_' + [guid]::NewGuid().ToString('N') + '.pdf')
    $err = & pdfunite @Parts $stage 2>&1
    if (-not (Test-Path -LiteralPath $stage)) { return ($err -join ' | ') }
    Copy-Item -LiteralPath $stage -Destination $Destination -Force
    Remove-Item -LiteralPath $stage -Force -ErrorAction SilentlyContinue
    return $null
}

$pdfOut = Join-Path $OUT 'PDF'
$pngOut = Join-Path $OUT 'PNG'
New-Item -ItemType Directory -Force -Path $pdfOut | Out-Null
if ($Png) { New-Item -ItemType Directory -Force -Path $pngOut | Out-Null }

$rows = Import-Csv -LiteralPath $Tsv -Delimiter "`t" -Encoding UTF8
Write-Host ("records: {0}" -f $rows.Count)

$done = 0; $failed = 0
foreach ($r in $rows) {
    if ($r.Note -eq 'NO-HOMEWORK') { continue }
    if ($Only -and $r.File -notlike $Only) { continue }

    $src = Join-Path $Courseware $r.File
    if (-not (Test-Path -LiteralPath $src)) { Write-Host ("MISSING SOURCE: " + $src); $failed++; continue }

    $start = [int]$r.Start
    $end   = [int]$r.End

    $sep = Join-Path $TMP ('s_' + [guid]::NewGuid().ToString('N'))
    New-Item -ItemType Directory -Force -Path $sep | Out-Null
    $sepErr = & pdfseparate -f $start -l $end $src (Join-Path $sep 'x-%d.pdf') 2>&1
    $parts = @(Get-ChildItem -LiteralPath $sep -Filter *.pdf |
        Sort-Object { [int](($_.BaseName -replace '\D', '')) } |
        ForEach-Object { $_.FullName })
    if ($parts.Count -eq 0) {
        Write-Host ("SLICE FAILED: {0} ({1})" -f $r.File, ($sepErr -join ' | '))
        $failed++
        continue
    }

    $dst = Join-Path $pdfOut $r.File
    if ($parts.Count -eq 1) {
        $e = Copy-Item -LiteralPath $parts[0] -Destination $dst -Force -ErrorAction SilentlyContinue -ErrorVariable ev
        if ($ev) { Write-Host ("COPY FAILED: {0} :: {1}" -f $r.File, ($ev | ForEach-Object { $_.Exception.Message })); $failed++; continue }
    }
    else {
        $msg = Unite-Pdf -Parts $parts -Destination $dst
        if ($msg) { Write-Host ("UNITE FAILED: {0} :: {1}" -f $r.File, $msg); $failed++; continue }
    }
    $done++

    if ($Png) {
        for ($p = $start; $p -le $end; $p++) {
            $prefix = Join-Path $pngOut ('{0}-p{1:D2}' -f [IO.Path]::GetFileNameWithoutExtension($r.File), $p)
            & pdftoppm -f $p -l $p -r $Dpi -png $src $prefix 2>$null
        }
    }
}

Remove-Item -Recurse -Force $TMP -ErrorAction SilentlyContinue
Write-Host ("done={0} failed={1} | PDF={2} PNG={3}" -f `
    $done, $failed,
    (Get-ChildItem -LiteralPath $pdfOut -Filter *.pdf -ErrorAction SilentlyContinue).Count,
    (Get-ChildItem -LiteralPath $pngOut -Filter *.png -ErrorAction SilentlyContinue).Count)
