from dataclasses import dataclass

from framework.models.auth import AuthRequest


@dataclass
class AuthBuilder:
    username: str
    password: str

    @classmethod
    def valid_admin(cls) -> "AuthBuilder":
        return cls(username="admin", password="password123")

    @classmethod
    def invalid_credentials(cls) -> "AuthBuilder":
        return cls(username="bad-user", password="bad-password")

    def with_username(self, username: str) -> "AuthBuilder":
        self.username = username
        return self

    def with_password(self, password: str) -> "AuthBuilder":
        self.password = password
        return self

    def build(self) -> AuthRequest:
        return AuthRequest(username=self.username, password=self.password)
