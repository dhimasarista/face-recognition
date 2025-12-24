from sqlmodel import Session
from src.repositories.user_repo import user_repo
from src.schemas.user_schema import UserCreate
from src.models.user import User

class UserService:
    def __init__(self, repo):
        self.repo = repo

    def create_user(self, db: Session, user_in: UserCreate) -> User:
        # Check if user already exists
        existing_user = self.repo.get_by_email(db, email=user_in.email)
        if existing_user:
            raise ValueError("User with this email already exists")

        # The repository now handles hashing and creation
        db_user = self.repo.create(db, obj_in=user_in)
        return db_user

user_service = UserService(user_repo)
