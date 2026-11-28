# AGENTS.md

Guidance for AI coding agents working in this repository. Read this file before
editing. `CLAUDE.md` imports it, so this is the single source of truth.

## What this project is

*Understanding Large Language Models* is a modular LaTeX book developed one
week/topic at a time. Week 1 covers Transformer fundamentals; later weeks add
modern architectures (RMSNorm, RoPE, SwiGLU), pretraining, attention
efficiency, and related topics.

The repository is the single source of truth: prose, diagrams, runnable code
and the bibliography live together and are versioned with Git. Do not create
separate `*_v1.tex`, `*_v2.tex` documents.

## Repository map

```
main.tex                     entry point; document structure only
references.bib               shared BibTeX database
README.md                    project overview and user-facing docs
CHANGELOG.md                 Keep a Changelog format
Makefile                     latexmk shortcuts

config/
  packages.tex               package loading only
  formatting.tex             layout, colours, headers, TikZ/listing styles
  commands.tex               shared notation and semantic macros

chapters/
  00_introduction.tex        unnumbered front matter: goals, schedule, notation
  01_transformer_fundamentals/
    chapter.tex              composes the chapter from topic files
    tokenization_embeddings.tex
    attention.tex
    multi_head_attention.tex
    transformer_architectures.tex
    transformer_block.tex
    complexity.tex
    implementation_lab.tex
    exercises.tex
    further_reading.tex
    outlook.tex

figures/week01/              TikZ figure bodies only
code/week01/                 runnable Python used by the listings
```

`main.pdf` and the LaTeX auxiliary files are generated in the project root and
are git-ignored. Do not use an `output/` directory.

A chapter directory may contain as many topic files as needed. `chapter.tex`
must contain only the `\chapter` declaration, labels, and `\input` lines.

## Build and test

Requirements: TeX Live or MiKTeX, plus Python 3 and PyTorch for the labs.
`latexmk` additionally needs Perl, so prefer the portable sequence below when
Perl is unavailable.

```sh
# Portable build in the project root (pdflatex + BibTeX + two more passes)
make

# Or run the sequence directly
pdflatex -interaction=nonstopmode -file-line-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -file-line-error main.tex
pdflatex -interaction=nonstopmode -file-line-error main.tex

# Alternative when latexmk and Perl are available
latexmk -pdf -interaction=nonstopmode -file-line-error main.tex
```

```sh
# Run the code checks for the current week
cd code/week01
python tests.py
```

The PDF is `main.pdf` in the project root. Never commit PDFs, `.aux`, `.log`,
`.bbl`, or other build artefacts.

If the TeX or Python toolchain is unavailable in your environment, say so
explicitly. Do not claim a successful build or test run that you did not
execute.

## Editing rules

### LaTeX structure

- Keep `main.tex` structural. It may declare parts and `\input` chapters, but
  it must not contain prose, derivations, or listings.
- Use `\input` for inclusion, never `\include`. Chapters are already split, and
  `\include` adds forced page breaks and is not nestable.
- One week/topic maps to one chapter directory. Add new parts and chapters in
  `main.tex`; leave the commented placeholders in place until the content is
  ready.
- Do not reintroduce a monolithic document or duplicate a section in two files.
- Keep the package load order in `config/packages.tex`: load `hyperref` last,
  after `float`, `titlesec` and the other packages that patch captions or
  sectioning. Loading `float` after `hyperref` produces duplicate figure
  anchors.

### Notation and style

- Define shared symbols once in `config/commands.tex`. Use the existing macros
  (`\dmodel`, `\dhead`, `\dff`, `\softmax`, `\LayerNorm`, `\FFN`, `\R`,
  `\transpose`, `\keyterm`, `\note`, `\caution`, ...). Never redefine the same
  symbol locally.
- Preserve the notation table in `chapters/00_introduction.tex`: $B$, $T$, $V$,
  $\dmodel$, $H$, $\dhead$, $\dff$, $L$, $M$.
- Follow the established chapter structure: motivation, mathematical
  foundations, architecture and diagrams, worked example, PyTorch
  implementation, complexity and trade-offs, exercises, references.
- Keep the pedagogical baseline honest. Do not present the original
  Post-LN/ReLU Transformer as if it were a modern Pre-LN/SwiGLU decoder.

### Figures

- Keep the `figure` environment, `\caption` and `\label` in the chapter file.
- Put only the TikZ body in `figures/weekNN/`.
- Load it with `\input{figures/weekNN/name}`.
- Use labels of the form `fig:...`, `tab:...`, `eq:...`, `sec:...`, `chap:...`,
  `lst:...`, and reference them with `\ref`.

### Code

- `code/weekNN/` is the only copy of runnable code. Never paste a second copy
  into a `.tex` file.
- Include code with `\lstinputlisting`, using the global Python style from
  `config/formatting.tex`.
- Keep Python compatible with Python 3, use type hints and short docstrings,
  and keep the pedagogical implementation explicit rather than micro-optimized.
- Add or update a `tests.py` check whenever behaviour changes.

### Bibliography

- Add every reference to `references.bib` and cite it with `\cite{...}`.
- Never hand-write a reference list inside a chapter.
- Use stable, descriptive keys such as `vaswani2017attention`.

## Adding a new week

1. Create `chapters/NN_topic_name/` with a `chapter.tex` that inputs the topic
   files.
2. Put diagrams in `figures/weekNN/` as TikZ bodies.
3. Put runnable code in `code/weekNN/`.
4. Add one `\part{...}` and one
   `\input{chapters/NN_topic_name/chapter}` to `main.tex`.
5. Add references to `references.bib`.
6. Update `CHANGELOG.md` and the structure tree in `README.md`.
7. Commit and tag the release.

## Commit conventions

Use [Conventional Commits](https://www.conventionalcommits.org/). The subject
line must be `type(scope): summary`.

Allowed types: `feat`, `fix`, `docs`, `refactor`, `test`, `build`, `chore`,
`ci`, `perf`, `style`, `revert`.

Preferred scopes: `repo`, `config`, `chapters`, `week01`, `week02`, `figures`,
`code`, `docs`, `build`.

Rules:

- Use the imperative mood, lowercase after the colon, and no trailing period.
- Keep the subject at or below 72 characters.
- Explain *why* in the body when the change is not obvious; use `-` bullets.
- Mark breaking changes with `!` after the type/scope and add a
  `BREAKING CHANGE:` footer.
- Do not add AI-attribution footers.

Examples:

```
feat(week02): add RMSNorm and SwiGLU sections
fix(week01): correct the attention scaling derivation
docs(repo): document the chapter layout
refactor(config): split formatting into layout and listings
test(code): add a padding-mask regression test
refactor(chapters)!: renumber weeks as book chapters
```

Commit coherent units, not arbitrary file saves. Use annotated semantic
version tags for milestones: `v0.1.0` after Week 1, `v0.2.0` after Week 2,
`v1.0.0` for the first complete edition, patch releases for corrections.

## Verification before finishing

- Build the book and check for errors, undefined references and missing
  citations. The final pass must finish without errors or undefined
  references/citations.
- Run the relevant `code/weekNN/tests.py` checks when Python changed.
- Confirm that every `\input`, `\lstinputlisting` and `\cite` target exists.
- Check `git status`: no generated files or `__pycache__` should be staged.
- Update `CHANGELOG.md` for user-visible changes.

## Avoid

- Committing `main.pdf` or any generated LaTeX auxiliary file.
- Duplicating code, figures, or references across files.
- Renaming or deleting unfamiliar files without inspecting them first.
- Rewriting existing explanations wholesale when a targeted edit is enough.
