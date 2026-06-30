"""
This  module traverses the directory scans for files and returns json payload for making graph.
Currently, it scans for Python, JS, TS, C++ projects
"""

import ast
import re
from pathlib import Path

limit = {".py", ".js", ".jsx", ".ts", ".tsx", ".java", ".cpp", ".c", ".h"}

patterns = {
    "js_ts_import": r"import\s+.*?\s+from\s+['\"]([^'\"]+)['\"]",
    "js_ts_require": r"require\(['\"]([^'\"]+)['\"]\)",
    "java": r"import\s+([\w\.]+);",
    "cpp": r'#include\s*[<"]([^>"]+)[>"]',
}


def gign(root: Path) -> set:
    path = root / ".gitignore"
    ignored = {".git", "venv", ".venv", "__pycache__", "node_modules", "build", "dist"}

    if path.exists() and path.is_file():
        try:
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    clean_line = line.strip()
                    if clean_line and not clean_line.startswith("#"):
                        clean_line = clean_line.rstrip("/")
                        ignored.add(clean_line)
        except Exception:
            pass
    return ignored


def lines_with_code(file_path: Path) -> int:
    loc = 0
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    loc += 1
    except Exception:
        return 0
    return loc


def get_deps(file_path: Path) -> set:
    imports = set()
    ext = file_path.suffix

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

            if ext == ".py":
                tree = ast.parse(content)
                for node in ast.walk(tree):
                    if isinstance(node, ast.Import):
                        for alias in node.names:
                            imports.add(alias.name.split(".")[-1])
                    elif isinstance(node, ast.ImportFrom):
                        if node.module:
                            imports.add(node.module.split(".")[-1])

            elif ext in {".js", ".jsx", ".ts", ".tsx"}:
                for match in re.findall(patterns["js_ts_import"], content):
                    imports.add(match)
                for match in re.findall(patterns["js_ts_require"], content):
                    imports.add(match)

            elif ext == ".java":
                for match in re.findall(patterns["java_import"], content):
                    imports.add(match)

            elif ext in {".cpp", ".c", ".h"}:
                for match in re.findall(patterns["cpp_include"], content):
                    imports.add(match)

    except Exception:
        pass

    final = set()
    for imp in imports:
        base_name = imp.split("/")[-1].split(".")[0]
        final.add(base_name)

    return final


def traversed(project: str):
    root = Path(project).resolve()

    if not root.exists() or not root.is_dir():
        return {"nodes": [], "edges": []}

    ignored = gign(root)
    nodes = []
    edges = []
    files = []

    for file in root.rglob("*"):
        if not file.is_file():
            continue
        if file.suffix not in limit:
            continue
        if any(part in ignored for part in file.parts):
            continue

        lwc = lines_with_code(file)
        deps = get_deps(file)

        node_id = str(file)
        nodes.append(
            {
                "id": node_id,
                "position": {"x": 0, "y": 0},
                "data": {
                    "label": file.name,
                    "loc": lwc,
                    "dependencies": list(deps),
                },
            }
        )
        files.append(file)

    for source in files:
        source_id = str(source)
        source_deps = get_deps(source)

        for dep in source_deps:
            for target in files:
                target_id = str(target)

                if target.stem == dep and source_id != target_id:
                    edges.append(
                        {
                            "id": f"e-{target_id}-{source_id}",
                            "source": target_id,
                            "target": source_id,
                        }
                    )

    return {"nodes": nodes, "edges": edges}
