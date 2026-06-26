"""
senses.py — Directory traversal and dependency graph builder.

Changes from v1:
- Single pass: each file is read and parsed exactly once (was twice).
- Stem index: edge lookup is O(1) per dep (was O(n) full scan).
- Relative paths as node IDs: safe to send to frontend (was absolute).
- abs_path kept in node data for summary requests.
- Cyclomatic complexity added for Python files (free, AST already parsed).
- Duplicate edge prevention via seen set.
- UTF-8 decode errors handled with fallback.
"""

import ast
import re
from pathlib import Path

SUPPORTED_EXTS = {
    ".py", ".js", ".jsx", ".ts", ".tsx", ".java", ".cpp", ".c", ".h"
    }

REGEX_PATTERNS = {
    "js_ts_import": r"import\s+.*?\s+from\s+['\"]([^'\"]+)['\"]",
    "js_ts_require": r"require\(['\"]([^'\"]+)['\"]\)",
    "java_import": r"import\s+([\w\.]+);",
    "cpp_include": r'#include\s*[<"]([^>"]+)[>"]',
}

DEFAULT_IGNORES = {
    ".git", "venv", ".venv", "__pycache__",
    "node_modules", "build", "dist", ".next", ".cache",
}


def parse_gitignore(root: Path) -> set:
    ignored = set(DEFAULT_IGNORES)
    gitignore = root / ".gitignore"
    if not (gitignore.exists() and gitignore.is_file()):
        return ignored
    try:
        for line in gitignore.read_text(encoding="utf-8").splitlines():
            clean = line.strip().rstrip("/")
            if clean and not clean.startswith("#"):
                ignored.add(clean)
    except Exception:
        pass
    return ignored


def cyclomatic_complexity(tree: ast.AST) -> int:
    complexity = 1
    for node in ast.walk(tree):
        if isinstance(node, (
            ast.If, ast.For, ast.While, ast.ExceptHandler,
            ast.With, ast.Assert, ast.comprehension,
        )):
            complexity += 1
        elif isinstance(node, ast.BoolOp):
            complexity += len(node.values) - 1
    return complexity


def extract_deps(file_path: Path, content: str) -> set[str]:
    imports: set[str] = set()
    ext = file_path.suffix

    try:
        if ext == ".py":
            tree = ast.parse(content)
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        imports.add(alias.name.split(".")[0])
                elif isinstance(node, ast.ImportFrom):
                    if node.module:
                        imports.add(node.module.split(".")[0])

        elif ext in {".js", ".jsx", ".ts", ".tsx"}:
            for m in re.findall(REGEX_PATTERNS["js_ts_import"], content):
                imports.add(m)
            for m in re.findall(REGEX_PATTERNS["js_ts_require"], content):
                imports.add(m)

        elif ext == ".java":
            for m in re.findall(REGEX_PATTERNS["java_import"], content):
                imports.add(m)

        elif ext in {".cpp", ".c", ".h"}:
            for m in re.findall(REGEX_PATTERNS["cpp_include"], content):
                imports.add(m)

    except Exception:
        pass

    return {imp.split("/")[-1].split(".")[0] for imp in imports if imp}


def chaanbin(project_path: str) -> dict:
    root = Path(project_path).resolve()
    if not root.exists() or not root.is_dir():
        return {"nodes": [], "edges": []}

    ignore_set = parse_gitignore(root)

    file_info: dict[str, dict] = {}
    stem_index: dict[str, list[str]] = {}

    for fp in root.rglob("*"):
        if not fp.is_file():
            continue
        if fp.suffix not in SUPPORTED_EXTS:
            continue
        if any(part in ignore_set for part in fp.parts):
            continue

        try:
            content = fp.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue

        rel_id = str(fp.relative_to(root)).replace("\\", "/")
        loc = sum(1 for line in content.splitlines() if line.strip())

        complexity = 0
        if fp.suffix == ".py":
            try:
                complexity = cyclomatic_complexity(ast.parse(content))
            except SyntaxError:
                pass

        deps = extract_deps(fp, content)

        file_info[rel_id] = {
            "abs": str(fp),
            "name": fp.name,
            "loc": loc,
            "complexity": complexity,
            "deps": deps,
        }
        stem_index.setdefault(fp.stem, []).append(rel_id)

    nodes = [
        {
            "id": rel_id,
            "position": {"x": 0, "y": 0},
            "data": {
                "label": info["name"],
                #"abs_path": info["abs"],    
                "loc": info["loc"],
                #"complexity": info["complexity"],
                "dependencies": list(info["deps"]),
            },
        }
        for rel_id, info in file_info.items()
    ]

    edges = []
    seen: set[tuple[str, str]] = set()

    for source_id, info in file_info.items():
        for dep in info["deps"]:
            for target_id in stem_index.get(dep, []):
                if target_id == source_id:
                    continue
                key = (source_id, target_id)
                if key not in seen:
                    seen.add(key)
                    edges.append({
                        "id": f"{source_id}->{target_id}",
                        "source": source_id,
                        "target": target_id,
                    })

    return {"nodes": nodes, "edges": edges}