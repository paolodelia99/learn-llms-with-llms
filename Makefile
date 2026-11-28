MAIN   := main
JOB    := llm_study
OUTDIR := output

LATEXMK := latexmk -pdf -interaction=nonstopmode -file-line-error \
           -jobname=$(JOB) -outdir=$(OUTDIR)

.PHONY: all pdf watch clean

all: pdf

pdf:
	$(LATEXMK) $(MAIN).tex

watch:
	$(LATEXMK) -pvc $(MAIN).tex

clean:
	latexmk -C -jobname=$(JOB) -outdir=$(OUTDIR) $(MAIN).tex
