#Requires -Version 5.1
<#
  Step 1/2 - scan the lecture PDFs in ..\ (courseware), locate the trailing homework pages and
  write homework_pages.tsv. Slicing them out is step 2: _slice_homework.ps1

  Usage:
    powershell -ExecutionPolicy Bypass -File _extract.ps1
    powershell -ExecutionPolicy Bypass -File _extract.ps1 -OcrTailPages 4

  Depends on the poppler tools shipped with texlive: pdfinfo / pdftotext / pdftoppm.
  Image-only pages (the "note" decks keep headers as text but draw whole slides as pictures)
  fall back to Windows.Media.Ocr (zh-Hans-CN). Ranges that still cannot be read are listed as
  TAIL-2 or NO-HOMEWORK in the Note column - see _overrides.tsv to pin them by hand.

  NOTE: keep this file ASCII-only. Windows PowerShell 5.1 reads .ps1 as ANSI unless it has a BOM,
  so Chinese literals inside a script may silently break. Non-ASCII strings are built from code points.
#>
param(
    [string]$Courseware = (Split-Path -Parent $PSScriptRoot),
    [int]$OcrTailPages = 3
)

$ErrorActionPreference = 'Continue'
$HW = [string]([char]0x4F5C + [char]0x4E1A)   # "homework" (gong-zuo-ye)
$OUT = $PSScriptRoot
$TMP = Join-Path $env:TEMP ('hwscan_' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Force -Path $TMP | Out-Null

# ---------------------------------------------------------------- OCR (image pages)
$ocrReady = $false
try {
    Add-Type -AssemblyName System.Runtime.WindowsRuntime
    $asTaskGeneric = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
        $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and
        $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1'
    })[0]
    function Await($op, $type) {
        $m = $asTaskGeneric.MakeGenericMethod($type)
        $t = $m.Invoke($null, @($op)); $t.Wait(-1) | Out-Null; $t.Result
    }
    [Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime] | Out-Null
    [Windows.Graphics.Imaging.BitmapDecoder, Windows.Graphics.Imaging, ContentType = WindowsRuntime] | Out-Null
    [Windows.Media.Ocr.OcrEngine, Windows.Media, ContentType = WindowsRuntime] | Out-Null
    [Windows.Globalization.Language, Windows.Globalization, ContentType = WindowsRuntime] | Out-Null
    $script:ocrEngine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage(
        (New-Object Windows.Globalization.Language 'zh-Hans-CN'))
    $ocrReady = $null -ne $script:ocrEngine
}
catch { $ocrReady = $false }

function Get-OcrText([string]$png) {
    $sf = Await ([Windows.Storage.StorageFile]::GetFileFromPathAsync($png)) ([Windows.Storage.StorageFile])
    $rs = Await ($sf.OpenAsync([Windows.Storage.FileAccessMode]::Read)) ([Windows.Storage.Streams.IRandomAccessStream])
    $dec = Await ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($rs)) ([Windows.Graphics.Imaging.BitmapDecoder])
    $bmp = Await ($dec.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
    $res = Await ($script:ocrEngine.RecognizeAsync($bmp)) ([Windows.Media.Ocr.OcrResult])
    $txt = $res.Text
    $bmp.Dispose(); $rs.Dispose()
    return ($txt -replace '\s', '')
}

# ---------------------------------------------------------------- manual overrides
# _overrides.tsv : File<TAB>Start<TAB>End<TAB>Note   (wins over the automatic scan)
$overrides = @{}
$ovPath = Join-Path $OUT '_overrides.tsv'
if (Test-Path -LiteralPath $ovPath) {
    Get-Content -LiteralPath $ovPath -Encoding UTF8 | Where-Object { $_ -match '\S' -and $_ -notmatch '^\s*#' } | ForEach-Object {
        $c = $_ -split "`t"
        if ($c.Count -ge 3) {
            $overrides[$c[0].Trim()] = [pscustomobject]@{ Start = [int]$c[1]; End = [int]$c[2]; Note = ($c[3]).Trim() }
        }
    }
}

# ---------------------------------------------------------------- scan
$records = @()
$i = 0
$pdfs = Get-ChildItem -LiteralPath $Courseware -Filter *.pdf -File | Sort-Object Name
foreach ($pdf in $pdfs) {
    $i++
    $pages = 0
    try { $pages = [int]((& pdfinfo $pdf.FullName 2>$null | Select-String 'Pages').ToString().Split(':')[1].Trim()) }
    catch { }
    if ($pages -le 0) {
        Write-Host ("[{0:D3}] SKIP (cannot read page count): {1}" -f $i, $pdf.Name)
        continue
    }

    # text layer, one string per page
    $txtPath = Join-Path $TMP ($pdf.BaseName + '.txt')
    & pdftotext -enc UTF-8 $pdf.FullName $txtPath 2>$null
    $pageText = @()
    if (Test-Path $txtPath) {
        $all = [IO.File]::ReadAllText($txtPath)
        $parts = $all -split "`f"
        if ($parts.Count -gt 1 -and $parts[-1].Trim() -eq '') { $parts = $parts[0..($parts.Count - 2)] }
        $pageText = $parts
    }
    $flatAll = ($pageText -join '') -replace '\s', ''
    $hasTextLayer = $flatAll.Length -gt 200
    # The "(note)" decks and a few plain decks keep headers/footers as text but put the slides
    # themselves in images, so their homework headline is unreadable by both text and OCR.
    # Those decks end with the homework anyway -> fall back to the last pages instead of skipping.
    $imageDeck = $flatAll.Length -lt 800

    # pass 1 - text layer
    $hits = @()
    $how = 'text'
    if ($hasTextLayer) {
        for ($p = 1; $p -le [Math]::Min($pages, $pageText.Count); $p++) {
            if (($pageText[$p - 1] -replace '\s', '') -like "*$HW*") { $hits += $p }
        }
    }

    # pass 2 - OCR fallback. The note decks carry a text layer made of headers/footers only,
    # while the homework slides themselves are images, so "no hit + text layer" proves nothing.
    if ($hits.Count -eq 0 -and $ocrReady) {
        $how = if ($hasTextLayer) { 'text+ocr' } else { 'ocr' }
        $from = [Math]::Max(1, $pages - $OcrTailPages + 1)
        $pngs = @()
        for ($p = $from; $p -le $pages; $p++) {
            & pdftoppm -f $p -l $p -r 150 -png $pdf.FullName (Join-Path $TMP ('p{0:D3}' -f $p)) 2>$null
            $made = Get-ChildItem -LiteralPath $TMP -Filter ('p{0:D3}-*.png' -f $p) -ErrorAction SilentlyContinue
            if ($made) { $pngs += [pscustomobject]@{ Page = $p; Path = $made[0].FullName } }
        }
        foreach ($x in $pngs) {
            if ((Get-OcrText $x.Path) -like "*$HW*") { $hits += $x.Page }
        }
        foreach ($x in $pngs) { Remove-Item -LiteralPath $x.Path -Force -ErrorAction SilentlyContinue }
    }
    elseif (-not $hasTextLayer -and -not $ocrReady) { $how = 'none' }

    if ($hits.Count -gt 0) {
        $start = ($hits | Measure-Object -Maximum).Maximum
        $note = ''
        if ($hits.Count -gt 1) { $note = 'also-seen-on:' + (($hits | Where-Object { $_ -ne $start }) -join ',') }
    }
    else {
        # no homework heading found: fall back to the tail pages
        $start = [Math]::Max(1, $pages - 1)
        $note = if ($imageDeck) { 'TAIL-2 (headline not readable)' } else { 'NO-HOMEWORK' }
    }
    $end = $pages

    if ($overrides.ContainsKey($pdf.Name)) {
        $ov = $overrides[$pdf.Name]
        $start = $ov.Start; $end = $ov.End
        $note = if ($ov.Note) { $ov.Note } else { 'override' }
        $how = 'override'
    }
    $count = $end - $start + 1

    $records += [pscustomobject]@{
        File = $pdf.Name
        Pages = $pages
        Source = $how
        TextChars = $flatAll.Length
        HitPages = ($hits -join ',')
        Start = $start
        End = $end
        Count = $count
        Note = $note
    }
    Write-Host ("[{0:D3}] {1} -> p{2}-{3} ({4}) {5}" -f $i, $pdf.Name, $start, $end, $how, $note)
}

$tsv = Join-Path $OUT 'homework_pages.tsv'
$records | Export-Csv -LiteralPath $tsv -Delimiter "`t" -NoTypeInformation -Encoding UTF8
Write-Host ("`nscanned {0} pdf -> {1}" -f $records.Count, $tsv)

Remove-Item -Recurse -Force $TMP -ErrorAction SilentlyContinue
