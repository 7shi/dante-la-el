# Conversion scripts for `texts/`

One script per book converts its page transcriptions in `ocr/{dir}/` into the section files
of `texts/{dir}/`, overwriting them: the files are not edited by hand, and corrections go
into `ocr/`. Run them with [uv](https://docs.astral.sh/uv/) from the repository root, e.g.
`uv run texts/scripts/convert_en.py`. The layout and the per-book decisions they implement
are in [texts/PLAN.md](../PLAN.md).

| Script | Book | Output |
|---|---|---|
| `convert_en.py` | Carlyle's edition (`ocr/en/`, 1889) | `texts/en/` |
| `convert_en_oelsner.py` | Temple Classics volumes edited by Oelsner: the *Inferno* (`ocr/en-oelsner/`, 1903; the default) and, with `purgatorio` or `paradiso`, the *Purgatorio* (`ocr/en-purgatorio/`, 1904) and the *Paradiso* (`ocr/en-paradiso/`, 1910) | `texts/en-oelsner/`, `texts/en-purgatorio/` |
| `crop_en_oelsner_images.py` | the frontispieces, maps, diagrams and plates of the same, cut from the scans (`inferno`, `purgatorio` or `paradiso`); with `carlyle`, the frontispiece of Carlyle's edition | `texts/en-oelsner/images/`, `texts/en-purgatorio/images/`, `texts/en-paradiso/images/`, `texts/en/images/` |
| `convert_la.py` | Serravalle's translation and commentary (`ocr/la/`, 1891) | `texts/la/` |
| `convert_grc.py` | Musurus's Greek translation (`ocr/grc/`, 1882) | `texts/grc/` |

The scripts keep the misprint marks of `ocr/` ([../README.md](../README.md)) with the help of
`sic.py`, which joins a marked word at a line-end hyphen and puts the marks into a heading
written anew; its `fixed()` reads the marks as corrected, for the scripts that read `texts/`
(the site's `templates/build.py`, `translations/scripts/`, `verse/scripts/`, …).

A script reports what it leaves for review (`convert_la.py`: `HYPHEN` for each line-end
hyphen it resolved, `NO NUMBER` for the tercets printed without a number).
`ocr/la/scripts/lemmacheck.py` imports `convert_la.py` for its list of canto pages.
