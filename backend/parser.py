import ast
import os
from typing import List, Dict, Any

class RepoParser:
    def __init__(self, repo_path: str):
        self.repo_path = repo_path

    def is_binary(self, file_path):
        """
        Check if a file is binary by looking for null bytes.
        """
        try:
            with open(file_path, 'rb') as f:
                return b'\x00' in f.read(1024)
        except:
            return True

    def parse_repo(self) -> List[Dict[str, Any]]:
        """
        Scans the repository for all relevant source files and extracts metadata.
        """
        repo_data = []
        # Blacklist of directories and extensions to ignore
        ignore_dirs = {
            "node_modules", ".git", "__pycache__", ".next", "dist", "build", 
            "venv", ".venv", "env", "target", "vendor", ".idea", ".vscode"
        }
        ignore_exts = {
            ".png", ".jpg", ".jpeg", ".gif", ".ico", ".svg", ".pdf", ".zip", 
            ".exe", ".bin", ".pyc", ".lock", ".log", ".pt", ".bin", ".h5"
        }

        for root, dirs, files in os.walk(self.repo_path):
            # Prune ignore directories
            dirs[:] = [d for d in dirs if d not in ignore_dirs]

            for file in files:
                ext = os.path.splitext(file)[1].lower()
                if ext in ignore_exts:
                    continue

                file_path = os.path.join(root, file)
                if self.is_binary(file_path):
                    continue

                rel_path = os.path.relpath(file_path, self.repo_path)
                
                if file.endswith(".py"):
                    file_content = {
                        "type": "python",
                        "analysis": self._parse_python_file(file_path)
                    }
                else:
                    file_content = {
                        "type": "source_code",
                        "extension": ext[1:] if ext else "txt",
                        "summary": self._get_file_summary(file_path)
                    }

                repo_data.append({
                    "file": rel_path,
                    "content": file_content
                })
        return repo_data

    def _get_file_summary(self, file_path: str) -> str:
        """
        Reads a snippet of the file for non-Python files.
        """
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                # Read the first 100 lines or 5000 characters
                content = f.read(5000)
                return content if len(content) < 5000 else content + "... [truncated]"
        except Exception:
            return "[Error reading file]"

    def _parse_python_file(self, file_path: str) -> Dict[str, Any]:
        """
        Parses a single Python file using AST.
        """
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                tree = ast.parse(f.read())
        except Exception as e:
            return {"error": f"Failed to parse file: {str(e)}"}

        file_info = {
            "imports": [],
            "classes": [],
            "functions": [],
            "constants": []
        }

        for node in ast.iter_child_nodes(tree):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        file_info["imports"].append(alias.name)
                else:
                    module = node.module or ""
                    for alias in node.names:
                        file_info["imports"].append(f"{module}.{alias.name}")
            
            elif isinstance(node, ast.Assign):
                # Extract top-level constants (all caps typically)
                for target in node.targets:
                    if isinstance(target, ast.Name) and target.id.isupper():
                        file_info["constants"].append(target.id)

            elif isinstance(node, ast.ClassDef):
                docstring = ast.get_docstring(node) or ""
                decorators = [ast.unparse(d) if hasattr(ast, 'unparse') else "decorator" for d in node.decorator_list]
                file_info["classes"].append({
                    "name": node.name,
                    "docstring": docstring,
                    "decorators": decorators,
                    "methods": [n.name for n in node.body if isinstance(n, ast.FunctionDef)]
                })

            elif isinstance(node, ast.FunctionDef):
                docstring = ast.get_docstring(node) or ""
                decorators = [ast.unparse(d) if hasattr(ast, 'unparse') else "decorator" for d in node.decorator_list]
                file_info["functions"].append({
                    "name": node.name,
                    "docstring": docstring,
                    "decorators": decorators,
                    "args": [arg.arg for arg in node.args.args]
                })

        return file_info

def parse_repository(path: str) -> List[Dict[str, Any]]:
    parser = RepoParser(path)
    return parser.parse_repo()
