'''

from pydantic import BaseModel, HttpUrl
from typing import Optional


# Request schema (what client sends)
class RepoCreate(BaseModel):
    repo_url: HttpUrl


# Response schema (what API returns)
class RepoResponse(BaseModel):
    id: int
    repo_name: str
    owner: str
    stars: int
    description: Optional[str] = None

    class Config:
        from_attributes = True   # ✅ Pydantic v2 FIX


# Update schema
class RepoUpdate(BaseModel):
    stars: Optional[int] = None
    description: Optional[str] = None

'''


from pydantic import BaseModel, HttpUrl, ConfigDict
from typing import Optional


# Request schema
class RepoCreate(BaseModel):
    repo_url: HttpUrl


# Response schema
class RepoResponse(BaseModel):
    id: int
    repo_name: str
    owner: str
    stars: int
    description: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


# Update schema
class RepoUpdate(BaseModel):
    stars: Optional[int] = None
    description: Optional[str] = None
