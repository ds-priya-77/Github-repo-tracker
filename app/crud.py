from sqlalchemy.orm import Session
from app.models import Repository
from app.schemas import RepoUpdate


def create_repository(db: Session, repo_data: dict):
    repo = Repository(
        repo_name=repo_data["repo_name"],
        owner=repo_data["owner"],
        stars=repo_data["stars"],
        description=repo_data["description"],
    )

    db.add(repo)
    db.commit()
    db.refresh(repo)
    return repo


def get_repository(db: Session, repo_id: int):
    return db.query(Repository).filter(Repository.id == repo_id).first()


def update_repository(db: Session, repo_id: int, repo_data: RepoUpdate):
    repo = db.query(Repository).filter(Repository.id == repo_id).first()
    if not repo:
        return None

    if repo_data.stars is not None:
        repo.stars = repo_data.stars
    if repo_data.description is not None:
        repo.description = repo_data.description

    db.commit()
    db.refresh(repo)
    return repo


def delete_repository(db: Session, repo_id: int):
    repo = db.query(Repository).filter(Repository.id == repo_id).first()
    if not repo:
        return None

    db.delete(repo)
    db.commit()
    return repo
