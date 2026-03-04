from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from repo_cloner import clone_repo
from parser import parse_repository
from doc_generator import generate_documentation
from cleanup import cleanup_dir
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Repo Doc Generator API")

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class RepoRequest(BaseModel):
    repo_url: str

@app.post("/analyze_repo")
async def analyze_repo(request: RepoRequest):
    temp_path = None
    try:
        logger.info(f"Cloning repository: {request.repo_url}")
        temp_path = clone_repo(request.repo_url)
        
        logger.info("Parsing repository structure")
        repo_data = parse_repository(temp_path)
        
        logger.info("Generating documentation via LLM")
        documentation = generate_documentation(repo_data)
        
        return {"documentation": documentation}
        
    except Exception as e:
        logger.error(f"Error during analysis: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if temp_path:
            logger.info(f"Cleaning up temporary directory: {temp_path}")
            cleanup_dir(temp_path)

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
