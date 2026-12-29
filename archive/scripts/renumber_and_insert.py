#!/usr/bin/env python3
"""Renumber existing chapters and insert the three new chapters."""

from pathlib import Path
import re

ROOT = Path("/mnt/workspace/syl/book_revise")
TEX = ROOT / "elegantbook-cn.tex"
MAP = {3: 4, 4: 5, 5: 6, 6: 7, 7: 8, 8: 10, 9: 11, 10: 13}


def map_num(n: int) -> int:
    return MAP.get(n, n)


def remap_section_token(text: str) -> str:
    def repl(m: re.Match) -> str:
        chap = int(m.group(1))
        rest = m.group(2)
        return f"{map_num(chap)}.{rest}"

    # 第10.3.3 / 第 10.1 / 第~8.2
    text = re.sub(
        r"(第\s*~?\s*)(10|[3-9])\.(\d+(?:\.\d+)*)",
        lambda m: f"{m.group(1)}{map_num(int(m.group(2)))}.{m.group(3)}",
        text,
    )
    # 3.2 节 / 3.2-3.4 节 / 10.1-10.3
    def repl_bare(m: re.Match) -> str:
        prefix = text[max(0, m.start() - 6) : m.start()]
        if re.search(r"第\s*~?\s*$", prefix):
            return m.group(0)
        if _looks_like_section(text, m):
            return f"{map_num(int(m.group(1)))}.{m.group(2)}"
        return m.group(0)

    text = re.sub(
        r"(?<![\d.])(10|[3-9])\.(\d+(?:\.\d+)*)",
        repl_bare,
        text,
    )
    return text


def _looks_like_section(full: str, m: re.Match) -> bool:
    after = full[m.end() : m.end() + 8]
    before = full[max(0, m.start() - 6) : m.start()]
    if re.match(r"\s*节", after):
        return True
    if re.match(r"\s*[-–—]\s*(10|[1-9])\.", after):
        return True
    if "第" in before or before.endswith("~"):
        return True
    # 阅读 3.2-3.4 节 already covered by 节 on the range end; keep conservative
    if re.search(r"(节|章)", after):
        return True
    return False


def remap_chapter_lists(text: str) -> str:
    # 第1、2、3、5、10章 / 第8、9章 / 第2, 3章 / 第3--7章 / 第3-7章 / 第3至第9章
    pattern = re.compile(
        r"第\s*~?\s*"
        r"((?:10|[1-9])(?:\s*[、,，]\s*(?:10|[1-9])|"
        r"\s*(?:--|—|-|至第)\s*(?:10|[1-9]))*)"
        r"\s*章"
    )

    def repl_list(m: re.Match) -> str:
        body = m.group(1)

        def num_repl(nm: re.Match) -> str:
            return str(map_num(int(nm.group(0))))

        new_body = re.sub(r"10|[1-9]", num_repl, body)
        prefix = m.group(0)[: m.start(1) - m.start()]
        # reconstruct with original 第 prefix spacing
        start = m.group(0).find(body)
        return m.group(0)[:start] + new_body + "章"

    text = pattern.sub(repl_list, text)

    # 第 3 至第 9 章
    text = re.sub(
        r"第\s*(10|[1-9])\s*至第\s*(10|[1-9])\s*章",
        lambda m: f"第 {map_num(int(m.group(1)))} 至第 {map_num(int(m.group(2)))} 章",
        text,
    )
    return text


def remap_bare_chapter_cells(text: str) -> str:
    """Remap table cells that are only chapter numbers, e.g. '2、3、10' or '1.9、8'."""

    cell_re = re.compile(
        r"(?<![\d.])((?:1\.\d+|(?:10|[1-9]))(?:\s*[、,，]\s*(?:1\.\d+|(?:10|[1-9])))*)(?=\s*(?:\\\\|&|$))"
    )

    def remap_cell(cell: str) -> str:
        def repl_sec(m: re.Match) -> str:
            chap = int(m.group(1))
            return f"{map_num(chap)}.{m.group(2)}"

        cell = re.sub(r"(?<![\d.])(10|[3-9])\.(\d+)", repl_sec, cell)

        def repl_num(m: re.Match) -> str:
            return str(map_num(int(m.group(0))))

        return re.sub(r"(?<![\d.])(10|[3-9])(?![\d.])", repl_num, cell)

    lines = []
    for line in text.splitlines(keepends=True):
        if "&" in line and ("\\\\" in line or line.strip().endswith("\\")):
            parts = line.split("&")
            # only touch the last cell-like field
            last = parts[-1]
            stripped = last.strip()
            core = re.sub(r"\\\\.*", "", stripped).strip()
            if re.fullmatch(
                r"(?:1\.\d+|(?:10|[1-9]))(?:\s*[、,，]\s*(?:1\.\d+|(?:10|[1-9])))*",
                core,
            ):
                parts[-1] = remap_cell(last)
                line = "&".join(parts)
        lines.append(line)
    return "".join(lines)


def remap_comments(text: str) -> str:
    def repl(m: re.Match) -> str:
        return f"第{map_num(int(m.group(1)))}章"

    lines = []
    for line in text.splitlines(keepends=True):
        if line.lstrip().startswith("%"):
            line = re.sub(r"第(10|[3-9])章", repl, line)
        lines.append(line)
    return "".join(lines)


def insert_chapters(text: str) -> str:
    ch3 = (ROOT / "ch03_omni.tex").read_text()
    ch9 = (ROOT / "ch09_code.tex").read_text()
    ch12 = (ROOT / "ch12_multiagent.tex").read_text()

    marker_latent = "\\chapter{经典潜在状态世界模型}"
    marker_embodied = "\\chapter{具身基础模型}"
    marker_eval = "\\chapter{评测、部署与展望}"

    if marker_latent not in text or marker_embodied not in text or marker_eval not in text:
        raise SystemExit("insertion markers not found")

    text = text.replace(marker_latent, ch3 + "\n\n" + marker_latent, 1)
    text = text.replace(marker_embodied, ch9 + "\n\n" + marker_embodied, 1)
    text = text.replace(marker_eval, ch12 + "\n\n" + marker_eval, 1)
    return text


def main() -> None:
    text = TEX.read_text()
    text = remap_section_token(text)
    text = remap_chapter_lists(text)
    text = remap_bare_chapter_cells(text)
    text = remap_comments(text)
    text = insert_chapters(text)
    TEX.write_text(text)
    print("renumbered and inserted")


if __name__ == "__main__":
    main()
