# Makefile for the IEEE VGTC conference-style paper template.
# Uses local latexmk when available, or falls back to Docker (texlive/texlive:latest).
# Override anytime with: USE_DOCKER=1 make pdf

MAINTEXFILE ?= $(shell grep -l '^[^%]*\\documentclass' *.tex 2>/dev/null | head -n 1)
DOCKER_IMAGE ?= texlive/texlive:latest
HAS_LOCAL_LATEXMK := $(shell command -v latexmk 2>/dev/null)

ifeq ($(USE_DOCKER),1)
  RUNNER := docker run --rm -u $(shell id -u):$(shell id -g) -e HOME=/tmp -v "$(CURDIR):/workdir" -w /workdir $(DOCKER_IMAGE)
else ifeq ($(HAS_LOCAL_LATEXMK),)
  RUNNER := docker run --rm -u $(shell id -u):$(shell id -g) -e HOME=/tmp -v "$(CURDIR):/workdir" -w /workdir $(DOCKER_IMAGE)
else
  RUNNER :=
endif

DOCKER_INTERACTIVE_FLAGS := $(shell [ -t 0 ] && echo -it)
DOCKER_WATCH := docker run --rm $(DOCKER_INTERACTIVE_FLAGS) -u $(shell id -u):$(shell id -g) -e HOME=/tmp -v "$(CURDIR):/workdir" -w /workdir $(DOCKER_IMAGE)

.PHONY: all pdf watch clean distclean lint check docker-pdf docker-check

all: pdf

pdf:
	$(RUNNER) latexmk -pdf $(MAINTEXFILE)

watch:
ifeq ($(RUNNER),)
	latexmk -pdf -pvc $(MAINTEXFILE)
else
	$(DOCKER_WATCH) latexmk -pdf -pvc $(MAINTEXFILE)
endif

clean:
	$(RUNNER) latexmk -c $(MAINTEXFILE)
	rm -f *.bbl *.brf *.out *.synctex.gz

distclean:
	$(RUNNER) latexmk -C $(MAINTEXFILE)
	rm -f *.bbl *.brf *.out

lint:
	python3 .agents/skills/vis-paper-writing/scripts/check_manuscript.py $(MAINTEXFILE)

check: lint
	$(RUNNER) latexmk -pdf -gg -Werror $(MAINTEXFILE)

docker-pdf:
	$(MAKE) USE_DOCKER=1 pdf

docker-check:
	$(MAKE) USE_DOCKER=1 check
