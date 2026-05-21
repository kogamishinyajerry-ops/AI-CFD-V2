"""Shared pytest fixtures."""
from __future__ import annotations

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SRC = REPO_ROOT / "src"
TOOLS = REPO_ROOT / "tools"

# Make `cfdtrust` importable without requiring an install step.
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))
# Make `cwos_paths` (and other tools/ utilities) importable in tests so the
# shared path-safety contract has exactly one definition.
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import pytest


@pytest.fixture
def repo_root() -> Path:
    return REPO_ROOT


@pytest.fixture
def sample_case_dir() -> Path:
    return REPO_ROOT / "cases" / "flat_plate_rans_sst"
