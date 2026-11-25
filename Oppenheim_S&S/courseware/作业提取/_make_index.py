# -*- coding: utf-8 -*-
"""Build 作业指引.md from homework_pages.tsv (+ _overrides.tsv).

Usage:  python _make_index.py
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TSV = os.path.join(HERE, "homework_pages.tsv")
INDEX = os.path.join(HERE, "作业指引.md")
PDFDIR = "PDF"
PNGDIR = "PNG"

NOTE_TEXT = {
    "NO-HOMEWORK": "无作业页",
    "verified: 3.9.6 作业": "合并讲义，含 3.9.6 作业",
    "verified: 4.7.9 作业": "合并讲义，含 4.7.9 作业",
    "override": "人工核定",
}


def read_rows():
    with open(TSV, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def is_homework(rec):
    note = (rec.get("Note") or "").strip()
    return note != "NO-HOMEWORK"


def page_label(rec):
    start, end = int(rec["Start"]), int(rec["End"])
    total = int(rec["Pages"])
    return f"p{start}" if start == end else f"p{start}–{end}"


def main():
    rows = read_rows()
    rows.sort(key=lambda r: r["File"])

    hw = [r for r in rows if is_homework(r)]
    none = [r for r in rows if not is_homework(r)]

    def chapter_key(name):
        head = name.split(" ")[0]
        digits = "".join(ch for ch in head if ch.isdigit())
        return (int(digits[0]) if digits else 99, name)

    main_rows = [r for r in sorted(hw, key=lambda r: chapter_key(r["File"])) if "笔记版" not in r["File"] and "讲义" not in r["File"]]
    note_rows = [r for r in sorted(hw, key=lambda r: chapter_key(r["File"])) if "笔记版" in r["File"] or "讲义" in r["File"]]

    out = []
    out.append("# 课件作业页指引\n")
    out.append("`courseware` 下 86 份讲义 PDF 的作业页位置索引，以及从里面切出来的作业页。")
    out.append("每讲（含「（笔记版）」）末尾都有作业页，共 **%d 页 / %d 份讲义**；"
               "另有 %d 份讲义末尾确实没有作业（见文末）。\n"
               % (sum(int(r["Count"]) for r in hw), len(hw), len(none)))
    out.append("## 产物\n")
    out.append("| 文件 | 说明 |")
    out.append("| --- | --- |")
    out.append("| `PDF/<讲义名>.pdf` | 每讲一份，只含该讲的作业页（1–3 页），保留原始清晰度 |")
    out.append("| `PNG/<讲义名>-pNN-NN.png` | 与下表页码对应的高清图（130 dpi），便于截图、打印、贴进笔记 |")
    out.append("| `作业合集.pdf` | 纯作业合集（由 PNG 合成，约 10 MB，按讲次排序） |")
    out.append("| `homework_pages.tsv` | 扫描结果（页码范围），改完可只重跑切片 |")
    out.append("| `_overrides.tsv` | 人工核定的页码范围，优先于自动扫描 |")
    out.append("| `_extract.ps1` | 步骤 1：扫描讲义定位作业页，写入 `homework_pages.tsv` |")
    out.append("| `_slice_homework.ps1` | 步骤 2：按 tsv 切出 `PDF/` 与 `PNG/` |")
    out.append("| `_make_merged_pdf.py` | 步骤 3：用 PNG 合成 `作业合集.pdf` |")
    out.append("| `_make_index.py` | 步骤 4：重新生成本文档 |")
    out.append("| `傅里叶作业合集.pdf` | 傅里叶专题：第 3 章作业页（原版 + 笔记版）合成册，21 页 |")
    out.append("| `傅里叶习题.md` | 傅里叶专题：题面转录（Markdown + LaTeX），正文引用 `PNG/` 里的页面图 |")
    out.append("| `fourier_pages.tsv` | 傅里叶专题的选页表（讲次 / 起止页 / 原版或笔记版） |")
    out.append("| `_make_fourier.py` | 傅里叶专题：按选页表合成 PDF，并把页码对照表追加到 `傅里叶习题.md` |")
    out.append("| `_fourier_body.md` | `傅里叶习题.md` 的手写正文，`_make_fourier.py` 读它再拼页码表 |\n")
    out.append("## 傅里叶专题（第 3 章）\n")
    out.append("只要第 3 章（频域分析）的作业，用这两个文件：\n")
    out.append("```powershell")
    out.append("cd 'Oppenheim_S&S\\courseware\\作业提取'")
    out.append("python _make_fourier.py      # 重出 傅里叶作业合集.pdf 与 傅里叶习题.md")
    out.append("```\n")
    out.append("- 收录 **6 讲 21 页**：`3.2`(p11)、`3.4`(p10–11，本讲无作业页，收的是末尾例题)、`3.5`(p17–18)、")
    out.append("  `3.6`(p9)、`3.9`(p14–15)、`3.10`(p13–14)，每讲后接对应的「（笔记版）」手写解答页。")
    out.append("- 排序：按讲次，每讲先「原版」题目、再「（笔记版）」解答；`傅里叶习题.md` 的表按同一顺序列出所有页。")
    out.append("- 想加减页：改 `fourier_pages.tsv`（`Order<Tab>文件名<Tab>起始页<Tab>结束页<Tab>版本`）后重跑即可。")
    out.append("- PDF 由 pypdf 原样搬运页面对象，画质与讲义一致（13 MB）；不要改用 PNG 合成，130 dpi 的图会明显发糊。")
    out.append("- `3.1`、`3.3`、`3.7`、`3.8`、`专题7` 末尾没有作业页，其题面只以「例 n」散落在正文里，故未收录。")
    out.append("- `3.9` 的四道题以框图为主，框图里的符号文字层还原不出，`傅里叶习题.md` 中已用 ⚠ 标出并附页面图。\n")
    out.append("## 怎么用\n")
    out.append("```powershell")
    out.append("cd 'Oppenheim_S&S\\courseware\\作业提取'")
    out.append("powershell -ExecutionPolicy Bypass -File _extract.ps1              # 重扫，含 OCR，约 5 分钟")
    out.append("powershell -ExecutionPolicy Bypass -File _slice_homework.ps1 -Png  # 重切片 + 出图")
    out.append("python _make_merged_pdf.py                                       # 重合成合集")
    out.append("python _make_fourier.py                                          # 重出傅里叶专题")
    out.append("python _make_index.py                                            # 重生成指引")
    out.append("```\n")
    out.append("- 只想要作业：直接打开 `作业合集.pdf`，或 `PDF/` 里对应讲的文件。")
    out.append("- 页码不对：改 `_overrides.tsv`（`文件名<Tab>起始页<Tab>结束页<Tab>备注`）后重跑步骤 2、3。")
    out.append("- 扫描逻辑：先查 PDF 文字层找「作业」，查不到再对末 3 页做 Windows 中文 OCR；")
    out.append("  两者都读不出标题的图片型讲义，退化为「取末尾两页」（下表会标注）。\n")

    out.append(f"## 有作业页的讲义（{len(main_rows) + len(note_rows)} 份）\n")
    out.append("| 讲义 | 作业页 | 页数 | 拆分文件 | 备注 |")
    out.append("| --- | --- | --- | --- | --- |")
    for r in main_rows + note_rows:
        fname = r["File"]
        pdf = f"`{PDFDIR}/{fname}`"
        note = (r.get("Note") or "").strip()
        note = NOTE_TEXT.get(note, note)
        src = r.get("Source", "")
        if src == "ocr":
            note = (note + "；标题为图片，OCR 定位").strip("；")
        elif src == "text+ocr":
            note = (note + "；OCR 定位").strip("；")
        if "TAIL-2" in (r.get("Note") or ""):
            note = "标题为图片，取末尾两页"
        if "also-seen-on" in (r.get("Note") or ""):
            note = (note + "；第 2 页另有一处作业").strip("；")
        out.append(f"| {fname} | {page_label(r)} | {r['Count']} / {r['Pages']} | {pdf} | {note} |")

    out.append(f"\n## 末尾没有作业页的讲义（{len(none)} 份）\n")
    out.append("末页是例题/总结/表格或真题，不是作业：\n")
    for r in sorted(none, key=lambda r: chapter_key(r["File"])):
        out.append(f"- {r['File']}")

    out.append("\n## 说明\n")
    out.append("- 多数作业跨末两页（标题在倒数第二页，题目续到最后一页），表中给的是连续页码范围。")
    out.append("- 「（笔记版）」系列与 `1.2`、`1.5`、`1.6`、`2.1`、`3.4傅里叶变换的性质一` 的页面本身是图片，")
    out.append("  标题也是图元，文字层与 OCR 都读不到，因此这几份按「末尾两页」取，请自行核对一眼。")
    out.append("- 有些作业页会重复挂上一节的作业（如 `2.3`、`4.8`、`4.9`），拆出来的文件里会一并保留。")
    out.append("- 作业页都是幻灯片截图，PDF 里抽不出可用的文字（公式是图片），因此这里以图为准；")
    out.append("  需要文本时建议对着 `PNG/` 手抄或 OCR，不要直接复制 PDF 文字层。")
    out.append("- 原讲义保留不动；本目录所有文件都是衍生品，可随时删掉重生成。")
    out.append("- 体积：`PDF/` 约 155 MB（保留原始清晰度），`PNG/` 约 20 MB，`作业合集.pdf` 约 10 MB。")
    out.append("  若仓库体积敏感，可只保留 `PNG/` 与 `作业合集.pdf`，`PDF/` 随时能脚本重建。\n")

    with open(INDEX, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))
    print(f"wrote {INDEX}  ({len(main_rows) + len(note_rows)} with homework, {len(none)} without)")


if __name__ == "__main__":
    main()
