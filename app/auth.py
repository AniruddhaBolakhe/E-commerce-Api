from fastapi import APIRouter, HTTPException
from schemas import UserRegister, UserLogin
from crud import get_user_by_email, get_user_by_username, create_user, get_user_by_credentials

router = APIRouter()

@router.post("/register")
def register(user: UserRegister):

    # 1. Check if email already exists
    if get_user_by_email(user.email):
        raise HTTPException(status_code=400, detail="Email already registered")

    # 2. Check if username already exists
    if get_user_by_username(user.username):
        raise HTTPException(status_code=400, detail="Username already taken")

    # 3. Validate password length
    if len(user.password) < 6:
        raise HTTPException(status_code=400, detail="Password must be at least 6 characters")

    # 4. Save to database
    new_user = create_user(user.username, user.email, user.password)

    # 5. Return response
    return {
        "id": new_user[0],
        "username": new_user[1],
        "email": new_user[2],
        "message": "User registered successfully"
    }

@router.post("/login")
def login(user: UserLogin):

    # 1. Check if user exists with this email and password
    existing_user = get_user_by_credentials(user.email, user.password)

    # 2. If not found → wrong email or password
    if not existing_user:
        raise HTTPException(status_code=400, detail="Invalid email or password")

    # 3. Return success response with token
    return {
        "message": "Login successful",
        "username": existing_user[1],
        "token": f"simple-token-{existing_user[1]}"
    }