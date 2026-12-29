#!/bin/bash
# 清理编译中间文件。默认保留 output/ 中的 PDF。
set -euo pipefail
cd "$(dirname "$0")/.."

rm -f ./*.aux ./*.bbl ./*.bcf ./*.blg ./*.fdb_latexmk ./*.fls \
      ./*.log ./*.out ./*.run.xml ./*.toc ./*.xdv ./*.synctex.gz \
      ./*-blx.aux ./*-blx.bib ./missfont.log

if [[ "${1:-}" == "--all" ]]; then
  rm -f ./world-models-intro.pdf ./main.pdf
  rm -f ./output/*.pdf
  echo "已清理中间文件和 PDF。"
else
  echo "已清理中间文件。output/ 中的 PDF 仍保留。若要一并删除 PDF，请运行：bash scripts/clean.sh --all"
fi
