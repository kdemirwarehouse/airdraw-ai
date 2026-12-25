"""The prediction package must stay independent of the web layer."""

import ast
from pathlib import Path

import airdraw

FORBIDDEN = {"airdraw_server", "fastapi", "starlette", "uvicorn", "websockets"}


def _imported_roots(path: Path) -> set[str]:
    """Return the top-level module names imported anywhere in a Python file."""
    roots: set[str] = set()
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            roots.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            roots.add(node.module.split(".")[0])
    return roots


def test_airdraw_does_not_import_web_code() -> None:
    files = list(Path(airdraw.__file__).parent.rglob("*.py"))
    assert files
    offending = {
        str(path): sorted(bad) for path in files if (bad := _imported_roots(path) & FORBIDDEN)
    }
    assert not offending
