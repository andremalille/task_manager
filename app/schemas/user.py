from pydantic import BaseModel, Field


class UserRequest(BaseModel):
    """
    Represents a user request
    """
    username: str = Field(min_length=3, max_length=50)
    email: str = Field(min_length=3, max_length=50)
    password: str


class PasswordRequest(BaseModel):
    """
    Represents a user request to change a password
    """
    old_password: str
    new_password: str


class Token(BaseModel):
    """
    Represents a token
    """
    access_token: str
    token_type: str
