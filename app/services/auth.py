from app.repositories.users import UserRepository
from app.security import create_access_token, verify_password

class InvalidCredentialsError(Exception):
    pass

class AuthService:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def login(self, username: str, password: str) -> str:
        user = self.repository.get_by_username(username)
        if user is None or not verify_password(user.password_hash, password):
            raise InvalidCredentialsError
        return create_access_token(user.username)