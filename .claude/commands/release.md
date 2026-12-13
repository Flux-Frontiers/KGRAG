# Release Workflow (kgrag)

Follow the generic `release` skill. This file holds only what is particular
to this repository.

## Before the version bump

- Check the lock and the floors in `pyproject.toml` against PyPI for every
  fleet package. A lock behind PyPI blocks the tag. Raise a floor only when
  kgrag needs something the newer release added.
- `poetry install --with dev --all-extras --sync` removes the spaCy model.
  Run `poetry run python -m spacy download en_core_web_sm` afterward, or
  diary tests fail.

## Files that declare the version

- `pyproject.toml`
- `src/kg_rag/__init__.py`
- `README.md`: badge, APA citation and BibTeX entry
- `CITATION.cff`: `version` and `date-released`

`README.md` also keeps a short entry for each release. Add one above the last;
the version numbers in older entries are history and stay as they are.

`docs/FLEET_VERSIONS.md` is generated in the fleet's private coordination
repo and copied here. Refresh it after the bump.

## The tag

Pushing `v*` runs `.github/workflows/release.yml`, which builds the wheel and
publishes the GitHub Release and PyPI. The Release notes are
`release-notes.md` from the tagged commit, written as prose.
