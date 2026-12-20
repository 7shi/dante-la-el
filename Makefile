.PHONY: help build build-home build-en build-temple build-grc build-la build-commentary serve deploy clean-dist

help:
	@echo "Usage: make <target>"
	@echo ""
	@echo "Targets:"
	@echo "  build            Build the static site into dist/ (see templates/README.md)"
	@echo "  build-home       Build only the landing page and the contents pages"
	@echo "  build-BOOK       Build only a book (en, temple, grc, la): its contents and text pages"
	@echo "  build-commentary Build only the appendix: the commentaries of commentary/"
	@echo "  serve            Serve dist/ locally at http://localhost:8000"
	@echo "  deploy           Build and publish dist/ to the gh-pages branch"
	@echo "  clean-dist       Remove dist/"

build:
	uv run python templates/build.py

build-home build-en build-temple build-grc build-la build-commentary:
	uv run python templates/build.py $(@:build-%=%)

serve:
	cd dist && uv run python -m http.server 8000

deploy: build
	bash templates/deploy.sh

clean-dist:
	rm -rf dist
