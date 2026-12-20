MODEL = gpt-6.2-astra
# The target language is given as LANG on the command line (make LANG=eo).
# LANG from the environment is the locale and is ignored; when LANG is given,
# it is not passed on to the scripts, so they do not get it as a locale.
ifeq ($(origin LANG),command line)
LANG_CODE := $(LANG)
unexport LANG
endif
LANG_CODE ?= el
# The line translations quoted (see ../verse/Makefile)
VERSE_DIR = ../verse/$(LANG_CODE)/it

.PHONY: help generate ranges check-ranges expand

help:
	@echo "Usage: make generate CANTICLE=<inferno|purgatorio|paradiso> [CANTO=<spec>]"
	@echo "       make ranges | check-ranges | expand"
	@echo "       every target takes LANG=<el|eo|en> (default: el)"
	@echo ""
	@echo "  generate   Write $(LANG_CODE)/<canticle>/NN.md, a commentary in $(LANG_CODE) with $(MODEL)"
	@echo "             that quotes the translation of $(VERSE_DIR)/ (made first in ../verse/);"
	@echo "             CANTO takes the SPEC syntax (e.g. 1, 1-3, 12-), all cantos if omitted"
	@echo "  ranges     Add to every $(LANG_CODE)/*/NN.md without them the lines each section covers"
	@echo "             (<!-- lines 13-18 --> under its heading), from its quotes"
	@echo "  check-ranges"
	@echo "             Report the files of $(LANG_CODE)/ whose ranges are missing or do not tile the canto"
	@echo "  expand     Write build/$(LANG_CODE)/<canticle>/NN.md, every $(LANG_CODE)/*/NN.md with its quote"
	@echo "             references expanded into quote blocks from dante-corpus and $(VERSE_DIR)/"

generate:
ifndef CANTICLE
	$(error CANTICLE is required: inferno, purgatorio, or paradiso)
endif
	uv run scripts/generate.py $(CANTICLE) $(if $(CANTO),-c $(CANTO)) -m $(MODEL) -l $(LANG_CODE) -d $(LANG_CODE) -t $(VERSE_DIR)

ranges:
	uv run scripts/line_ranges.py write -d $(LANG_CODE)

check-ranges:
	uv run scripts/line_ranges.py check -d $(LANG_CODE)

expand:
	uv run ../verse/scripts/quote_refs.py expand -d $(LANG_CODE) -o build/$(LANG_CODE)
