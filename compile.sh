#!/bin/bash
# 编译《世界模型导论》。
# 每章参考文献放在 refsection 里，必须用 biber 一次处理全部分章。
# 只对主文件跑 bibtex 时，章末文献表会是空的。
set -euo pipefail
cd "$(dirname "$0")"

JOB="${JOB:-world-models-intro}"
OUTDIR="${OUTDIR:-output}"

# ElegantBook 文档类放在 template/，参考文献放在 bib/
export TEXINPUTS="./template:${TEXINPUTS:-}"
export BIBINPUTS="./bib:${BIBINPUTS:-}"

if ! command -v xelatex >/dev/null 2>&1; then
  echo "未找到 xelatex。请先安装 TeX Live 的 XeLaTeX。" >&2
  exit 1
fi
if ! command -v biber >/dev/null 2>&1; then
  echo "未找到 biber。请安装 biber（TeX Live 包名通常是 biber）。" >&2
  exit 1
fi

mkdir -p "$OUTDIR"

# 清掉旧的 bibtex 后端产物，避免和 biber 的 .bcf 混在一起
rm -f "${JOB}.aux" "${JOB}.bbl" "${JOB}.bcf" \
      "${JOB}.blg" "${JOB}.run.xml" "${JOB}"*-blx.*

if command -v latexmk >/dev/null 2>&1; then
  latexmk -xelatex -interaction=nonstopmode -jobname="$JOB" main.tex
else
  xelatex -interaction=nonstopmode -jobname="$JOB" main.tex
  biber "$JOB"
  xelatex -interaction=nonstopmode -jobname="$JOB" main.tex
  xelatex -interaction=nonstopmode -jobname="$JOB" main.tex
fi

# 把阅读用 PDF 放到 output/，中间文件留在仓库根目录并由 .gitignore 忽略
if [[ -f "${JOB}.pdf" ]]; then
  cp -f "${JOB}.pdf" "${OUTDIR}/世界模型导论.pdf"
  cp -f "${JOB}.pdf" "${OUTDIR}/${JOB}.pdf"
fi

echo "完成：${OUTDIR}/世界模型导论.pdf"
