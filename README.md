# falcon-concept

Toy, pedagogical demonstration of a lattice-style signature flow
(in the style of Falcon/Dilithium concepts). This repository contains
an intentionally small and insecure example to illustrate the
high-level operations of key generation, signing, and verification.

This is NOT secure cryptographic software — it is for learning only.

Files in this repository
- `falcon_concept/demo.py`: The refactored demo module implementing the
	toy scheme (keygen, sign, verify) and a `main()` entry.
- `falcon_concept_demo.py`: Thin top-level runner that calls the
	package demo. Kept for compatibility with the original file layout.
- `run_demo.py`: Convenience CLI to run the demo.
- `docs/USAGE.md`: Short usage guide and examples.
- `CONTRIBUTING.md`: How to contribute.
- `HELP.md`: Quick help / explanation for the repository structure.

Quick start

Run the demo with Python 3.9+:

```bash
python3 run_demo.py
```

Or use the original script entrypoint for compatibility:

```bash
python3 falcon_concept_demo.py
```

Notes
- This is a teaching example; do NOT use it for real cryptography.
- The implementation uses tiny parameters purely for readability.

If you want, I can also:
- Add tests showing sign/verify behavior
- Add a GitHub Actions workflow to run basic checks
- Create an example with a few different parameter sets

---
_Generated and organized by the repository maintainer._