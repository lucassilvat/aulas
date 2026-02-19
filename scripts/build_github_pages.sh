#!/usr/bin/env bash
set -euo pipefail

MANIM_BIN="${MANIM_BIN:-/home/lucassilvat/aulas/.venv-manim/bin}"
DOCS_DIR="${DOCS_DIR:-docs}"
LESSONS_DIR="${DOCS_DIR}/aulas"
MU_SCENE="${MU_SCENE:-MovimentoUniformeLesson}"
SV_SCENE="${SV_SCENE:-SomaDeVetoresIntro}"
RENDER="${RENDER:-0}"

if [[ "${RENDER}" == "1" ]]; then
  echo "Rendering updated lessons before export..."
  "${MANIM_BIN}/manim" -ql movimento_uniforme_slides.py "${MU_SCENE}"
  "${MANIM_BIN}/manim" -ql vector_sum_intro_slides.py "${SV_SCENE}"
fi

echo "Preparing docs structure..."
mkdir -p "${LESSONS_DIR}/movimento-uniforme" "${LESSONS_DIR}/soma-de-vetores"
rm -rf "${DOCS_DIR}/index_assets"
rm -rf "${LESSONS_DIR}/movimento-uniforme/index_assets" "${LESSONS_DIR}/soma-de-vetores/index_assets"

echo "Converting '${MU_SCENE}' to ${LESSONS_DIR}/movimento-uniforme/index.html"
"${MANIM_BIN}/manim-slides" convert --folder slides "${MU_SCENE}" "${LESSONS_DIR}/movimento-uniforme/index.html"

echo "Converting '${SV_SCENE}' to ${LESSONS_DIR}/soma-de-vetores/index.html"
"${MANIM_BIN}/manim-slides" convert --folder slides "${SV_SCENE}" "${LESSONS_DIR}/soma-de-vetores/index.html"

touch "${DOCS_DIR}/.nojekyll"
echo "GitHub Pages content ready in ${DOCS_DIR}/"
