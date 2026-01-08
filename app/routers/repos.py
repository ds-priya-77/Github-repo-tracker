from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import RepoCreate, RepoResponse
from app.github_service import fetch_repo_details
from app.crud import create_repository
from app.crud import get_repository
from app.schemas import RepoUpdate
from app.crud import update_repository
from app.crud import delete_repository

router = APIRouter(prefix="/repos", tags=["Repositories"])

'''

@router.post("/", response_model=RepoResponse, status_code=201)
def create_repo(repo: RepoCreate, db: Session = Depends(get_db)):
    try:
        repo_data = fetch_repo_details(repo.repo_url)
    except ValueError as e:
        # Only catch expected validation errors
        raise HTTPException(status_code=400, detail=str(e))

    return create_repository(db, repo_data)

'''


@router.post("/", response_model=RepoResponse, status_code=201)
def create_repo(repo: RepoCreate, db: Session = Depends(get_db)):
    try:
        repo_data = fetch_repo_details(repo.repo_url)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    created_repo = create_repository(db, repo_data)

    if not created_repo:
        raise HTTPException(status_code=500, detail="Repository creation failed")

    return created_repo





@router.get("/{repo_id}", response_model=RepoResponse)
def read_repo(repo_id: int, db: Session = Depends(get_db)):
    repo = get_repository(db, repo_id)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    return repo




@router.put("/{repo_id}", response_model=RepoResponse)
def update_repo(repo_id: int, repo: RepoUpdate, db: Session = Depends(get_db)):
    updated_repo = update_repository(db, repo_id, repo)
    if not updated_repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    return updated_repo




@router.delete("/{repo_id}")
def delete_repo(repo_id: int, db: Session = Depends(get_db)):
    deleted_repo = delete_repository(db, repo_id)
    if not deleted_repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    return {"message": "Repository deleted successfully"}
