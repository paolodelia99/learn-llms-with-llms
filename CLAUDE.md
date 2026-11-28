# CLAUDE.md

The canonical project instructions for this repository live in `AGENTS.md`.
Read it before making changes.

@AGENTS.md

## Quick reference

- Build: `latexmk -pdf -interaction=nonstopmode -jobname=llm_study -outdir=output main.tex`
- Test: `cd code/week01 && python tests.py`
- Commits: Conventional Commits, e.g. `docs(repo): update agent guidance`
- Never commit generated PDFs or LaTeX auxiliary files.
