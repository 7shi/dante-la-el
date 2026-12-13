MODEL = gpt-6.3-astra
# The language of the translations quoted is given as LANG on the command line
# (make LANG=eo). LANG from the environment is the locale and is ignored; when
# LANG is given, it is not passed on to the scripts, so they do not get it as a
# locale.
ifeq ($(origin LANG),command line)
LANG_CODE := $(LANG)
unexport LANG
endif
LANG_CODE ?= el
# The source text: it (Italian, default), grc (Musurus's Greek Inferno), en
# (the Italian of Carlyle's Inferno in texts/en/), or en-oelsner, en-purgatorio,
# en-paradiso (the Italian of the Temple Classics in texts/<source>/); these
# are compared by grammar with the English printed with them, so they take no LANG
SOURCE ?= it
PROSE_SOURCES = en en-oelsner en-purgatorio en-paradiso
PROSE = $(filter $(PROSE_SOURCES),$(SOURCE))
# Musurus's Greek explained against Oelsner's Italian/English + translations/en/grc/
GRC_EN = $(if $(filter grc,$(SOURCE)),$(filter en,$(LANG_CODE)))
# Serravalle's Latin explained against the Italian of texts/la, both with the
# literal English of ../verse/en/la-la/ and la-it/ (takes no LANG)
LA = $(filter la-la,$(SOURCE))
BLOCK_MODE = $(or $(PROSE),$(GRC_EN),$(LA))
NO_LANG = $(or $(PROSE),$(LA))
# The translations quoted, in ../verse/ (see its Makefile)
DIR = ../verse/$(LANG_CODE)/$(SOURCE)
# The language the commentaries are written in (grammar.py writes English only)
GRAMMAR_LANG = en
# The output, under $(GRAMMAR_LANG)/: <lang>-<source>, or <source> for a block-mode
# source (prose or grc with LANG=en), or la for la-la
OUT = $(GRAMMAR_LANG)/$(if $(LA),la,$(if $(BLOCK_MODE),$(SOURCE),$(LANG_CODE)-$(SOURCE)))
# The Japanese translation of the commentaries of $(OUT) (scripts/translate_ja.py)
JA_OUT = ja/$(patsubst $(GRAMMAR_LANG)/%,%,$(OUT))

.PHONY: help grammar grammar-notes expand ja expand-ja

help:
	@echo "Usage: make grammar CANTICLE=<inferno|purgatorio|paradiso> [CANTO=<spec>]"
	@echo "       make grammar-notes CANTICLE=<canticle> [CANTO=<spec>]"
	@echo "       make expand"
	@echo "       every target takes LANG=<el|eo|en> (default: el) and SOURCE=<it|grc> (default: it)"
	@echo "       with SOURCE=grc LANG=en, Musurus's Greek (and translations/en/grc/) is explained"
	@echo "       against Oelsner's Italian and English, in $(GRAMMAR_LANG)/grc/"
	@echo "       every target also takes SOURCE=en (the Italian of Carlyle's Inferno) or"
	@echo "       SOURCE=en-oelsner, en-purgatorio, en-paradiso (that of the Temple Classics),"
	@echo "       explained against the English printed with it (without LANG), in $(GRAMMAR_LANG)/<source>/"
	@echo "       SOURCE=la-la explains Serravalle's Latin against the Italian of texts/la"
	@echo "       (both with their literal English from ../verse/), in $(GRAMMAR_LANG)/la/ (without LANG)"
	@echo ""
	@echo "  grammar      Write $(OUT)/<canticle>/NN.md (for en, the Temple Classics, and"
	@echo "               SOURCE=grc LANG=en, named as in ../texts/<source>/), a grammar"
	@echo "               commentary in English on every line of the $(SOURCE) source"
	@echo "  grammar-notes List the translation notes of the grammar commentaries, without calling the model"
	@echo "  expand       Write build/$(OUT)/, the commentaries of $(OUT)/ with their quote references"
	@echo "               expanded into quote blocks from the sources and ../verse/"
	@echo "  ja           Translate the commentaries of $(OUT)/ into Japanese, into $(JA_OUT)/"
	@echo "  expand-ja    Write build/$(JA_OUT)/, as expand does for $(OUT)/, with the prose"
	@echo "               references replaced with the English of $(OUT)/"

grammar:
ifndef CANTICLE
	$(error CANTICLE is required: inferno, purgatorio, or paradiso)
endif
	uv run scripts/grammar.py $(CANTICLE) $(if $(CANTO),-c $(CANTO)) -m $(MODEL) $(if $(NO_LANG),,-l $(LANG_CODE)) $(if $(BLOCK_MODE),,-d $(DIR)) -s $(SOURCE) -o $(OUT)

grammar-notes:
ifndef CANTICLE
	$(error CANTICLE is required: inferno, purgatorio, or paradiso)
endif
	uv run scripts/grammar.py $(CANTICLE) $(if $(CANTO),-c $(CANTO)) -n $(if $(NO_LANG),,-l $(LANG_CODE)) -s $(SOURCE) -o $(OUT)

expand:
	uv run ../verse/scripts/quote_refs.py expand -d $(OUT) -o build/$(OUT)

ja:
ifndef CANTICLE
	$(error CANTICLE is required: inferno, purgatorio, or paradiso)
endif
	uv run scripts/translate_ja.py $(CANTICLE) $(if $(CANTO),-c $(CANTO)) -m $(MODEL) -i $(OUT) -o $(JA_OUT)

expand-ja:
	uv run ../verse/scripts/quote_refs.py expand -d $(JA_OUT) -e $(OUT) -o build/$(JA_OUT)
