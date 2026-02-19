# GitHub Pages Setup

This project is already prepared for GitHub Pages with:

- `docs/index.html` (página de seleção de aulas)
- `docs/aulas/soma-de-vetores/*`
- `docs/aulas/movimento-uniforme/*`
- `docs/.nojekyll`

## 1) Publish for the first time

1. Create a GitHub repository.
2. Push this folder to GitHub.
3. On GitHub, open: `Settings` -> `Pages`.
4. In `Build and deployment`:
   - `Source`: `Deploy from a branch`
   - `Branch`: `main` (or your default branch)
   - `Folder`: `/docs`
5. Save and wait 1-2 minutes.

Your students can access:

`https://<your-username>.github.io/<your-repo-name>/`

## 2) Update slides after edits

Run:

```bash
./scripts/build_github_pages.sh
```

Optional: if you also want to re-render both scenes before exporting:

```bash
RENDER=1 ./scripts/build_github_pages.sh
```

Then commit and push:

```bash
git add docs scripts/build_github_pages.sh GITHUB_PAGES_SETUP.md
git commit -m "Update slides for GitHub Pages"
git push
```

## 3) Optional local preview

```bash
python3 -m http.server 8000 --directory docs
```

Open:

`http://localhost:8000`
