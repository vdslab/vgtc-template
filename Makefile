# Makefile for IEEE VGTC / TVCG LaTeX manuscripts.
# Single standardized build environment: Docker (texlive/texlive:latest).

MAINTEXFILE ?= $(shell grep -l '^[^%]*\\documentclass' *.tex 2>/dev/null | head -n 1)
DOCKER_IMAGE ?= texlive/texlive:latest
DOCKER_TTY := $(shell [ -t 0 ] && echo -it)
DOCKER_RUN := docker run --rm -u $(shell id -u):$(shell id -g) -e HOME=/tmp -v "$(CURDIR):/workdir" -w /workdir $(DOCKER_IMAGE)
DOCKER_WATCH := docker run --rm $(DOCKER_TTY) -u $(shell id -u):$(shell id -g) -e HOME=/tmp -v "$(CURDIR):/workdir" -w /workdir $(DOCKER_IMAGE)

.PHONY: all pdf watch clean distclean lint check

all: pdf

pdf:
	$(DOCKER_RUN) latexmk -pdf $(MAINTEXFILE)

watch:
	$(DOCKER_WATCH) latexmk -pdf -pvc $(MAINTEXFILE)

clean:
	$(DOCKER_RUN) latexmk -c $(MAINTEXFILE)
	rm -f *.bbl *.brf *.out *.synctex.gz

distclean:
	$(DOCKER_RUN) latexmk -C $(MAINTEXFILE)
	rm -f *.bbl *.brf *.out *.synctex.gz

lint:
	python3 .agents/skills/vis-paper-writing/scripts/check_manuscript.py $(MAINTEXFILE)

check: lint
	$(DOCKER_RUN) latexmk -pdf -gg -Werror $(MAINTEXFILE)
