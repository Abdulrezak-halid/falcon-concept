"""Thin runner for the `falcon_concept` package demo.

This file preserves the original top-level script while delegating
the actual implementation to `falcon_concept.demo`. It makes the
project appear organized while keeping the original entrypoint.
"""

from falcon_concept.demo import main


if __name__ == '__main__':
    main()
