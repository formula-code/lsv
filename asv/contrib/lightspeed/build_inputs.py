"""Build input classification shared with the FormulaCode verifier templates."""

import os

_SOURCE_SUFFIXES = (
    ".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".hxx",
    ".pyx", ".pxd", ".pxi", ".rs", ".cu", ".cuh", ".f", ".f90", ".f95",
)
COMPILED_SUFFIXES = (".tp",) + tuple(
    suffix + template for suffix in _SOURCE_SUFFIXES for template in ("", ".in", ".src", ".tp")
)
BUILD_FILES = frozenset({
    "setup.py", "setup.cfg", "pyproject.toml", "meson.build", "meson_options.txt",
    "CMakeLists.txt", "Cargo.toml", "Cargo.lock", "build.rs",
})


def is_compiled_source(path):
    return os.fspath(path).lower().endswith(COMPILED_SUFFIXES)


def is_build_file(path):
    return os.path.basename(path) in BUILD_FILES


def requires_rebuild(path):
    return is_compiled_source(path) or is_build_file(path)


if __name__ == "__main__":
    import sys

    paths = sys.stdin.buffer.read().split(b"\0")
    print("yes" if any(requires_rebuild(os.fsdecode(path)) for path in paths) else "no")
