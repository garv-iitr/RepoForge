import ast
from pathlib import Path

IGNORE_DIRS = {".git", "venv", "__pycache__", "node_modules", ".idea"}
def parse_gitignore(root_dir: Path) -> set:
    gitignore_path = root_dir / ".gitignore"
    ignored = {".git", "venv", ".venv", "__pycache__", "node_modules"}
    
    if gitignore_path.exists() and gitignore_path.is_file():
        try:
            # CHALLENGE 2: Open the file safely
            with open(gitignore_path, "r", encoding="utf-8") as f:
                for line in f:
                    # CHALLENGE 3: Clean the line
                    clean_line = line.strip()
                    
                    # Ignore empty lines and comments
                    if clean_line and not clean_line.startswith("#"):
                        # Remove trailing slashes (e.g., turns 'build/' into 'build')
                        # so it perfectly matches our Path.parts logic later.
                        clean_line = clean_line.rstrip("/")
                        
                        # Add to our ignore set
                        ignored.add(clean_line)
        except Exception:
            # If the file is locked or unreadable, safely ignore the error 
            # and just return our default set.
            pass

    return ignored

def chaanbin(project_path: str):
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
            loc=lives(file_path)
            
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
                        imports.add(alias.name.split('.')[-1])
                elif isinstance(node, ast.ImportFrom):
                    if node.module:
                        imports.add(node.module.split('.')[-1])
            
            for imp in imports:
                for target_file in file_paths:
                        target_id = str(target_file)
                        if target_file.stem == imp and source_id != target_id: 
                            edges.append({
                                "id": f"e-{source_id}-{target_id}",
                                "source": source_id,
                                "target": target_id
                            })
        except Exception:
            pass

    return {"nodes": nodes, "edges": edges}

def get_imports(file_path: Path) -> list:
    imports = []
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            tree = ast.parse(f.read())
            
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.append(node.module)
    except Exception:
        pass
    return imports

def lives(file_path: Path) -> int:
    loc = 0
    try:
        with open(file_path, "r", encoding="utf-8") as fuck:
            for live in fuck:
                if live.strip(): 
                    loc += 1
    except Exception:
        return 0
        
    return loc