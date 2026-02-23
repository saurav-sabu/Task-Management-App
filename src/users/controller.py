from src.users.schemas import UserSchema, LoginSchema
from fastapi import Request
from sqlalchemy.orm import Session
from src.users.models import UserModel
from fastapi import HTTPException, status
from pwdlib import PasswordHash
import jwt
from src.utils.settings import settings
from datetime import datetime, timedelta
from jwt.exceptions import InvalidTokenError

# Initialize password hashing with recommended settings
password_hash = PasswordHash.recommended()


# Hash a plain text password
def get_password_hash(password):
    return password_hash.hash(password)

# Verify a plain password against its hash
def verify_password(plain_password, hash_password):
    return password_hash.verify(plain_password, hash_password)


# Register a new user
def register_user(body: UserSchema, db: Session):
    # Check if username already exists
    is_user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if is_user:
        raise HTTPException(400, detail="Username already exists")
    
    # Check if email already exists
    is_email = db.query(UserModel).filter(UserModel.email == body.email).first()
    if is_email:
        raise HTTPException(400, detail="Email already exists")
    
    # Hash the password
    hash_password = get_password_hash(body.password)
    body = body.model_dump()

    # Create new user record
    new_user = UserModel(
        name=body["name"],
        username=body["username"],
        hash_password=hash_password,
        email=body["email"]
    )

    # Save to database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


# Authenticate user and return JWT token
def login_user(body: LoginSchema, db: Session):
    # Find user by username
    user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You entered wrong username")
    
    # Verify password matches
    if not verify_password(body.password, user.hash_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You entered wrong password")
    
    # Create JWT token with expiration time
    exp_time = datetime.now() + timedelta(settings.EXP_TIME)
    token = jwt.encode({"_id": user.id, "exp": exp_time.timestamp()}, settings.SECRET_KEY, settings.ALGORITHM)
    return {"token": token}


# Verify JWT token from request headers and return authenticated user
def is_authenticated(request: Request, db: Session):
    try:
        # Extract token from Authorization header
        token = request.headers.get("authorization")
        if not token:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Headers missing")

        # Extract token value (remove "Bearer " prefix)
        token = token.split(" ")[-1]
        
        # Decode JWT token
        data = jwt.decode(token, settings.SECRET_KEY, [settings.ALGORITHM])
        user_id = data.get("_id")
    
        # Find user by ID from token
        user = db.query(UserModel).filter(UserModel.id == user_id).first()
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorized")
        
        return user
    
    except InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token is expired")
