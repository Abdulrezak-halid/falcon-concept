# Help / Repository Layout

This repository contains a small pedagogical demo of a lattice-style
signature flow. Files of interest:

- `falcon_concept/demo.py` - main implementation (package module)
- `falcon_concept_demo.py` - original top-level thin runner (keeps
  compatibility for old usage)
- `run_demo.py` - convenience script to run the demo
- `docs/USAGE.md` - usage instructions
- `CONTRIBUTING.md` - how to contribute

If you want the repository to show more code or examples on GitHub, you
can add the following:

- `examples/` with short parameter variations
- `tests/` with simple sign/verify unit tests
- a `.github/workflows` CI workflow to run tests on push
