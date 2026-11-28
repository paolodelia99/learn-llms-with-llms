# Understanding Large Language Models

A mathematical and systems-oriented study of large language models, written as a
modular LaTeX book. Each week adds one chapter; shared notation, diagrams and
runnable PyTorch code live outside the prose so they can be reused and tested.

## Project structure

```
.
├── main.tex                     # Entry point: document structure only
├── references.bib               # Shared BibTeX database
├── README.md
├── CHANGELOG.md
├── Makefile                     # local build shortcuts
│
├── config/
│   ├── packages.tex             # Package loading
│   ├── formatting.tex           # Layout, colours, TikZ and listing styles
│   └── commands.tex             # Shared mathematical notation
│
├── chapters/
│   ├── 00_introduction.tex      # Front matter: goals, schedule, notation
│   └── 01_transformer_fundamentals/
│       ├── chapter.tex          # Composes the chapter from topic files
│       ├── tokenization_embeddings.tex
│       ├── attention.tex
│       ├── multi_head_attention.tex
│       ├── transformer_architectures.tex
│       ├── transformer_block.tex
│       ├── complexity.tex
│       ├── implementation_lab.tex
│       ├── exercises.tex
│       ├── further_reading.tex
│       └── outlook.tex
│
├── figures/
│   └── week01/                  # TikZ figure bodies, one file per diagram
│
├── code/
│   └── week01/                  # Runnable Python used by the listings
│       ├── attention.py
│       ├── transformer_block.py
│       └── tests.py
```

Only `main.tex` decides the order of the book. Chapters are composed with
`\input`, which supports nested inclusion and does not force page breaks.

`main.pdf` and the LaTeX auxiliary files are generated in the project root and
are git-ignored. The `output/` directory is not used.

## Building

Requirements: a TeX distribution (TeX Live or MiKTeX), plus Python 3 and PyTorch
for the labs. `latexmk` additionally needs Perl.

```sh
# Portable build: pdflatex + BibTeX + two more pdflatex passes
make

# Or run the same sequence directly
pdflatex -interaction=nonstopmode -file-line-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -file-line-error main.tex
pdflatex -interaction=nonstopmode -file-line-error main.tex

# Alternative when latexmk and Perl are available
latexmk -pdf -interaction=nonstopmode -file-line-error main.tex

make clean    # remove generated files
```

The PDF is written to `main.pdf` in the project root and is intentionally not
committed. MiKTeX can install missing packages on the fly; enable its
auto-install feature if a package is not found.

Run the code checks with:

```sh
cd code/week01
python tests.py
```

## Adding a new week

1. Create `chapters/NN_topic_name/` and a `chapter.tex` inside it that inputs the
   topic files.
2. Put new diagrams in `figures/weekNN/` as TikZ figure bodies.
3. Put runnable code in `code/weekNN/` and include it with `\lstinputlisting`.
4. Add one `\part{...}` and one `\input{chapters/NN_topic_name/chapter}` to
   `main.tex`.
5. Add any new references to `references.bib` (never inline bibliographies).
6. Update `CHANGELOG.md` and tag the release.

## Conventions

- **Notation:** define every symbol once in `config/commands.tex`
  (`\dmodel`, `\softmax`, `\FFN`, ...). Do not redefine it per chapter.
- **Math:** use `\R`, `\transpose`, `\dhead`, `\dff` from the shared file.
- **Figures:** keep the `figure` environment, caption and label in the chapter;
  keep only the TikZ body in `figures/`.
- **Code:** the listing is included from `code/`, which is the single source of
  truth. Do not paste a second copy into the chapter.
- **Chapter template:** motivation, mathematical foundations, architecture and
  diagrams, worked example, PyTorch implementation, complexity and trade-offs,
  exercises, references.

## Version control

The repository — not a numbered pile of `.tex` files — is the source of truth.

```sh
git add .
git commit -m "feat(week02): add Modern Transformer architectures"
git tag -a v0.2.0 -m "Week 2 completed"
```

Commits follow [Conventional Commits](https://www.conventionalcommits.org/);
see `AGENTS.md` for the allowed types and scopes.

Suggested semantic versioning: `v0.1.0` after Week 1, `v0.2.0` after Week 2,
`v1.0.0` for the first complete edition, patch releases for corrections and
minor releases for substantial additions.
