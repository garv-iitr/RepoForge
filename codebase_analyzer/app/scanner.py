import ast
from pathlib import Path

# Folders we definitely do not want to scan
IGNORE_DIRS = {".git", "venv", "__pycache__", "node_modules", ".idea"}

def scan_directory(project_path: str):
    """
    Scans a directory, calculates LOC, and parses Python imports to create edges.
    """
    root_dir = Path(project_path).resolve()
    
    if not root_dir.exists() or not root_dir.is_dir():
        return {"nodes": [], "edges": []}

    nodes = []
    edges = []
    file_paths = []

    # --- STEP 1: Find all files and create Nodes ---
    for file_path in root_dir.rglob("*.py"):
        # Skip ignored directories
        if any(part in IGNORE_DIRS for part in file_path.parts):
            continue
        
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
                lines = content.split('\n')
                loc = len(lines)
            
            # Create a React Flow Node
            node_id = str(file_path)
            nodes.append({
                "id": node_id,
                "position": {"x": 0, "y": 0}, # Frontend will calculate actual layout
                "data": {
                    "label": file_path.name,
                    "loc": loc
                }
            })
            file_paths.append(file_path)
        except Exception:
            pass # Skip files we can't read

    # --- STEP 2: Parse Dependencies to create Edges ---
    for file_path in file_paths:
        source_id = str(file_path)
        
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                # Parse the file into a Syntax Tree
                tree = ast.parse(f.read())
            
            # Find all import statements
            imports = set()
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        imports.add(alias.name.split('.')[0])
                elif isinstance(node, ast.ImportFrom):
                    if node.module:
                        imports.add(node.module.split('.')[0])
            
            # Match those imports to the local files we just found
            for imp in imports:
                for target_file in file_paths:
                    # If the imported module matches one of our local filenames
                    if target_file.stem == imp: 
                        target_id = str(target_file)
                        # Create a connecting Edge
                        edges.append({
                            "id": f"e-{source_id}-{target_id}",
                            "source": source_id,
                            "target": target_id
                        })
        except Exception:
            pass # Skip files with syntax errors

    return {"nodes": nodes, "edges": edges}