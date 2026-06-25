import ast
from pathlib import Path

IGNORE_DIRS = {".git", "venv", "__pycache__", "node_modules", ".idea"}

def scan_directory(project_path: str):
    root_dir = Path(project_path).resolve()
    
    if not root_dir.exists() or not root_dir.is_dir():
        return {"nodes": [], "edges": []}

    nodes = []
    edges = []
    file_paths = []

    for file_path in root_dir.rglob("*.py"):
        if any(part in IGNORE_DIRS for part in file_path.parts):
            continue
        
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
                lines = content.split('\n')
                loc = len(lines)
            
            node_id = str(file_path)
            nodes.append({
                "id": node_id,
                "position": {"x": 0, "y": 0},   
                "data": {
                    "label": file_path.name,
                    "loc": loc
                }
            })
            file_paths.append(file_path)
        except Exception:
            pass

    for file_path in file_paths:
        source_id = str(file_path)
        
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                tree = ast.parse(f.read())
            
            imports = set()
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        imports.add(alias.name.split('.')[0])
                elif isinstance(node, ast.ImportFrom):
                    if node.module:
                        imports.add(node.module.split('.')[0])
            
            for imp in imports:
                for target_file in file_paths:
                    if target_file.stem == imp: 
                        target_id = str(target_file)
                        edges.append({
                            "id": f"e-{source_id}-{target_id}",
                            "source": source_id,
                            "target": target_id
                        })
        except Exception:
            pass

    return {"nodes": nodes, "edges": edges}