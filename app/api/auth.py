from fastapi import APIRouter
from app.core.security import *
from app.api.deps import *
from app.schemas.user import *
from fastapi.security import OAuth2PasswordRequestForm


router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)


@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(db: db_dependency, user_request: UserRequest):
    """
    Register a new user
    :param db:
    :param user_request:
    :return:
    """
    create_user_model = User(
        username=user_request.username,
        email=user_request.email,
        hashed_password=hash_password(user_request.password),
        is_active=True,
        is_admin=False,
    )

    db.add(create_user_model)
    db.commit()


@router.post("/token", response_model=Token)
async def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
                                 db: db_dependency):
    """
    Get a JWT token upon login
    :param form_data:
    :param db:
    :return:
    """
    user = authenticate_user(form_data.username, form_data.password, db)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Incorrect username or password")
    token = create_access_token(user.username, user.id, user.is_admin, timedelta(minutes=30))
    return {"access_token": token, "token_type": "bearer"}
