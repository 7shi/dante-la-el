# The tables are built without a model from the drafts in evidence/ and the
# corrections; drafting is not part of it (see README.md).
.PHONY: all harvest join build check

all: build check

harvest:
	uv run python scripts/harvest.py all

join: harvest
	uv run python scripts/build_entities.py join

build: join
	uv run python scripts/build_foreign.py
	uv run python scripts/build_lexicon.py build
	uv run python scripts/build_entities.py build

check:
	uv run --directory ../../dante-corpus dante-corpus --glossary-root $(CURDIR)/build check
