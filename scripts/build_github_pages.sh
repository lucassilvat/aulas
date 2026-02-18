#!/usr/bin/env bash
set -euo pipefail

SCENE_NAME="${1:-SomaDeVetoresIntro}"
SCENE_FILE="${2:-vector_sum_intro_slides.py}"
MANIM_BIN="${MANIM_BIN:-/home/lucassilvat/aulas/.venv-manim/bin}"

echo "Rendering scene: ${SCENE_NAME} from ${SCENE_FILE}"
"${MANIM_BIN}/manim" -ql "${SCENE_FILE}" "${SCENE_NAME}"

echo "Converting slide deck to docs/index.html"
mkdir -p docs
"${MANIM_BIN}/manim-slides" convert --folder slides "${SCENE_NAME}" docs/index.html

touch docs/.nojekyll
echo "GitHub Pages content ready in docs/"
