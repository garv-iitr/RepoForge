"""
This  module traverses the directory scans for files and returns json payload for making graph.
Currently, it scans for Python, JS, TS, C++ projects
"""

import ast
import re
from pathlib import Path

SUPPORTED_EXTS = {".py", ".js", ".jsx", ".ts", ".tsx", ".java", ".cpp", ".c", ".h"}

REGEX_PATTERNS = {
    "js_ts_import": r"import\s+.*?\s+from\s+['\"]([^'\"]+)['\"]",
    "js_ts_require": r"require\(['\"]([^'\"]+)['\"]\)",
    "java_import": r"import\s+([\w\.]+);",
    "cpp_include": r'#include\s*[<"]([^>"]+)[>"]',
}


def parse_gitignore(root_dir: Path) -> set:
    gitignore_path = root_dir / ".gitignore"
    ignored = {".git", "venv", ".venv", "__pycache__", "node_modules", "build", "dist"}

    if gitignore_path.exists() and gitignore_path.is_file():
        try:
            with open(gitignore_path, "r", encoding="utf-8") as f:
                for line in f:
                    clean_line = line.strip()
                    if clean_line and not clean_line.startswith("#"):
                        clean_line = clean_line.rstrip("/")
                        ignored.add(clean_line)
        except Exception:
            pass
    return ignored


def count_loc(file_path: Path) -> int:
    loc = 0
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    loc += 1
    except Exception:
        return 0
    return loc


def extract_dependencies(file_path: Path) -> set:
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
                            imports.add(alias.name.split(".")[0])
                    elif isinstance(node, ast.ImportFrom):
                        if node.module:
                            imports.add(node.module.split(".")[0])

            elif ext in {".js", ".jsx", ".ts", ".tsx"}:
                for match in re.findall(REGEX_PATTERNS["js_ts_import"], content):
                    imports.add(match)
                for match in re.findall(REGEX_PATTERNS["js_ts_require"], content):
                    imports.add(match)

            elif ext == ".java":
                for match in re.findall(REGEX_PATTERNS["java_import"], content):
                    imports.add(match)

            elif ext in {".cpp", ".c", ".h"}:
                for match in re.findall(REGEX_PATTERNS["cpp_include"], content):
                    imports.add(match)

    except Exception:
        pass

    cleaned_imports = set()
    for imp in imports:
        base_name = imp.split("/")[-1].split(".")[0]
        cleaned_imports.add(base_name)

    return cleaned_imports


def chaanbin(project_path: str):
    root_dir = Path(project_path).resolve()

    if not root_dir.exists() or not root_dir.is_dir():
        return {"nodes": [], "edges": []}

    ignore_set = parse_gitignore(root_dir)
    nodes = []
    edges = []
    file_paths = []

    for file_path in root_dir.rglob("*"):
        if not file_path.is_file():
            continue
        if file_path.suffix not in SUPPORTED_EXTS:
            continue
        if any(part in ignore_set for part in file_path.parts):
            continue

        loc = count_loc(file_path)
        deps = extract_dependencies(file_path)

        node_id = str(file_path)
        nodes.append(
            {
                "id": node_id,
                "position": {"x": 0, "y": 0},
                "data": {
                    "label": file_path.name,
                    "loc": loc,
                    "dependencies": list(deps),
                },
            }
        )
        file_paths.append(file_path)

    for source_file in file_paths:
        source_id = str(source_file)
        source_deps = extract_dependencies(source_file)

        for dep in source_deps:
            for target_file in file_paths:
                target_id = str(target_file)

                if target_file.stem == dep and source_id != target_id:
                    edges.append(
                        {
                            "id": f"e-{source_id}-{target_id}",
                            "source": source_id,
                            "target": target_id,
                        }
                    )

    return {"nodes": nodes, "edges": edges}
