import git
import tempfile
import shutil
import os

def clone_repo(repo_url: str) -> str:
    """
    Clones a GitHub repository into a temporary directory.
    Returns the path to the temporary directory.
    """
    temp_dir = tempfile.mkdtemp()
    try:
        git.Repo.clone_from(repo_url, temp_dir, depth=1)
        return temp_dir
    except Exception as e:
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)
        raise Exception(f"Failed to clone repository: {str(e)}")
