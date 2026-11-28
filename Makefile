MAIN := main
LATEXFLAGS := -interaction=nonstopmode -file-line-error

.PHONY: all pdf pdf-latexmk watch clean

all: pdf

# Portable build: standard pdflatex + BibTeX sequence, no Perl needed.
pdf:
	pdflatex $(LATEXFLAGS) $(MAIN).tex
	bibtex $(MAIN)
	pdflatex $(LATEXFLAGS) $(MAIN).tex
	pdflatex $(LATEXFLAGS) $(MAIN).tex

# Alternative build using latexmk (requires Perl).
pdf-latexmk:
	latexmk -pdf $(LATEXFLAGS) $(MAIN).tex

watch:
	latexmk -pdf -pvc $(LATEXFLAGS) $(MAIN).tex

clean:
	rm -f $(MAIN).aux $(MAIN).bbl $(MAIN).blg $(MAIN).log $(MAIN).out \
	      $(MAIN).toc $(MAIN).lof $(MAIN).lot $(MAIN).pdf \
	      $(MAIN).fls $(MAIN).fdb_latexmk $(MAIN).synctex.gz \
	      $(MAIN).run.xml $(MAIN).bcf $(MAIN).xdv
