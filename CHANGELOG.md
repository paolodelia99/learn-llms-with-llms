# Changelog

All notable changes to this book are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.1.0] - 2026-11-28

### Added

- Modular book skeleton: `main.tex` plus `config/`, `chapters/`, `figures/`
  and `code/` directories.
- Week 1 chapter, "Transformer Fundamentals: From Tokens to Attention",
  split into topic files (tokenization, attention, multi-head attention,
  architectures, block, complexity, implementation lab, exercises).
- Shared notation in `config/commands.tex` and shared styling in
  `config/formatting.tex`.
- TikZ diagram bodies under `figures/week01/`.
- Runnable PyTorch baseline under `code/week01/`, included in the PDF with
  `\lstinputlisting`.
- Shared BibTeX database (`references.bib`) and back-matter bibliography.
- `latexmk` Makefile, `.gitignore`, README and this changelog.

### Changed

- Converted the single `article` document into a `book` with front matter,
  parts, numbered chapters and `\input`-based composition.
