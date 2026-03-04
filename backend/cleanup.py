import shutil
import os

def cleanup_dir(path: str):
    """
    Deletes the specified directory and its contents.
    """
    if os.path.exists(path):
        try:
            shutil.rmtree(path)
        except Exception as e:
            print(f"Error during cleanup of {path}: {str(e)}")
