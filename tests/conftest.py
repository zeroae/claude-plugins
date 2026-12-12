"""Shared fixtures: a local git repo that plays an upstream, and zae-vendor.py
pointed at a throwaway plugin folder."""
from __future__ import annotations

import importlib.util
import json
import subprocess
from pathlib import Path
from typing import Any

import pytest

REPO = Path(__file__).resolve().parent.parent
MIT = "MIT License\n\nPermission is hereby granted, free of charge, to any person obtaining a copy\n"


def git(*args: str, cwd: Path) -> str:
    return subprocess.run(
        ["git", *args], cwd=cwd, check=True, capture_output=True, text=True
    ).stdout.strip()


class Upstream:
    """A git repo on disk with an MIT LICENSE at its root."""

    def __init__(self, root: Path) -> None:
        self.root = root
        root.mkdir(parents=True)
        git("init", "-q", "-b", "main", cwd=root)
        git("config", "user.email", "test@example.com", cwd=root)
        git("config", "user.name", "Test", cwd=root)
        git("config", "uploadpack.allowFilter", "true", cwd=root)
        git("config", "uploadpack.allowAnySHA1InWant", "true", cwd=root)
        self.write({"LICENSE": MIT}, "add the license")

    @property
    def url(self) -> str:
        return self.root.as_uri()

    def write(self, files: dict[str, str | None], message: str = "change") -> str:
        """Write each file (or delete it, for None), commit, and return the commit sha."""
        for rel, text in files.items():
            path = self.root / rel
            if text is None:
                path.unlink()
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text)
        git("add", "-A", cwd=self.root)
        git("commit", "-q", "-m", message, cwd=self.root)
        return git("rev-parse", "HEAD", cwd=self.root)


@pytest.fixture
def upstream(tmp_path: Path) -> Upstream:
    return Upstream(tmp_path / "upstream")


@pytest.fixture
def vendor(tmp_path: Path):
    """scripts/zae-vendor.py as a module, working on tmp_path/plugins/zae."""
    module = load_script("zae-vendor")
    plugin = tmp_path / "plugins" / "zae"
    plugin.mkdir(parents=True)
    (plugin / "vendored.json").write_text(json.dumps({"components": {}}) + "\n")
    module.PLUGIN = plugin
    module.LOCK = plugin / "vendored.json"
    module.LICENSES = plugin / "licenses"
    module.FORKS = plugin / "forked.json"
    return module


def load_script(name: str):
    """A script under scripts/ (its file name may hold dashes) as a module."""
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), REPO / "scripts" / f"{name}.py")
    assert spec and spec.loader
    module: Any = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
