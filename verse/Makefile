MODEL = gpt-6.2-astra
CHECK_MODEL = $(MODEL)
# The target language is given as LANG on the command line (make LANG=eo).
# LANG from the environment is the locale and is ignored; when LANG is given,
# it is not passed on to the scripts, so they do not get it as a locale.
ifeq ($(origin LANG),command line)
LANG_CODE := $(LANG)
unexport LANG
endif
LANG_CODE ?= el
# The source text: it (Italian, default), grc (Musurus's Greek Inferno),
# la-la or la-it (Serravalle's Latin and the Italian printed with it);
# the translation goes to <lang>/<source>/
SOURCE ?= it
DIR = $(LANG_CODE)/$(SOURCE)
CHECK_DIR = check/$(DIR)

.PHONY: help generate check-quotes check-lines report-lines apply-lines extract check-sync

help:
	@echo "Usage: make generate CANTICLE=<inferno|purgatorio|paradiso> [CANTO=<spec>]"
	@echo "       make check-quotes"
	@echo "       make check-lines [CANTICLE=<canticle>] [CANTO=<spec>] [CHECK_MODEL=<model>]"
	@echo "       make report-lines [CANTICLE=<canticle>] [CANTO=<spec>] [KIND=\"<kind> ...\"]"
	@echo "       make apply-lines KIND=\"<kind> ...\" [CANTICLE=<canticle>] [CANTO=<spec>]"
	@echo "       make extract SOURCE=grc LANG=<en|ja> [CANTO=<spec>]"
	@echo "       make check-sync SOURCE=grc LANG=<en|ja> [CANTO=<spec>]"
	@echo "       every target takes LANG=<el|eo|en> (default: el)"
	@echo "       and SOURCE=<it|grc|la-la|la-it> (default: it); the translations are in <lang>/<source>/"
	@echo ""
	@echo "  generate   Write $(DIR)/<canticle>/NN.txt, a translation of every line,"
	@echo "             in $(LANG_CODE) with $(MODEL); CANTO takes the SPEC syntax"
	@echo "             (e.g. 1, 1-3, 12-), all cantos if omitted"
	@echo "  check-quotes Check that the quote marks of every $(DIR)/*/NN.txt follow the original"
	@echo "  check-lines  Ask $(CHECK_MODEL) whether every $(DIR)/*/NN.txt follows the original line by line;"
	@echo "               answers are saved in $(CHECK_DIR)/ and only cantos changed since are asked again"
	@echo "  report-lines Report the answers saved by check-lines, with their fixes, without calling the model"
	@echo "  apply-lines  Apply the saved fixes of the given kinds (moved, function, missing, added) to NN.txt"
	@echo "  extract    Take the verse of ../translations/$(LANG_CODE)/grc/ out into $(LANG_CODE)/grc/inferno/NN.txt"
	@echo "  check-sync Report the lines where $(LANG_CODE)/grc/ and the verse of ../translations/$(LANG_CODE)/grc/ differ"

generate:
ifndef CANTICLE
	$(error CANTICLE is required: inferno, purgatorio, or paradiso)
endif
	uv run scripts/translate.py $(CANTICLE) $(if $(CANTO),-c $(CANTO)) -m $(MODEL) -l $(LANG_CODE) -s $(SOURCE) -d $(DIR)

check-quotes:
	uv run scripts/check_quotes.py -l $(LANG_CODE) -s $(SOURCE) -d $(DIR)

check-lines:
	uv run scripts/check_lines.py $(CANTICLE) $(if $(CANTO),-c $(CANTO)) -m $(CHECK_MODEL) -l $(LANG_CODE) -s $(SOURCE) -d $(DIR) -o $(CHECK_DIR)

report-lines:
	uv run scripts/check_lines.py $(CANTICLE) $(if $(CANTO),-c $(CANTO)) -r $(foreach k,$(KIND),-k $(k)) -s $(SOURCE) -d $(DIR) -o $(CHECK_DIR)

apply-lines:
ifndef KIND
	$(error KIND is required: one or more of moved, function, missing, added)
endif
	uv run scripts/check_lines.py $(CANTICLE) $(if $(CANTO),-c $(CANTO)) -a $(foreach k,$(KIND),-k $(k)) -l $(LANG_CODE) -s $(SOURCE) -d $(DIR) -o $(CHECK_DIR)

extract:
	uv run scripts/extract_verse.py $(if $(CANTO),-c $(CANTO)) -l $(LANG_CODE) -d $(LANG_CODE)/grc

check-sync:
	uv run scripts/extract_verse.py $(if $(CANTO),-c $(CANTO)) -l $(LANG_CODE) -d $(LANG_CODE)/grc --check
