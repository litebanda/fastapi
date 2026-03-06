from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm
from core.security import create_access_token, hash_password, verify_password

router = APIRouter(tags=["Auth"])

fake_user = {
    "username": "admin",
    "hashed_password": hash_password("admin123")
}

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    username = form_data.username
    password = form_data.password

    if username != fake_user["username"]:
        raise HTTPException(status_code=400, detail="Invalid username")

    if not verify_password(password, fake_user["hashed_password"]):
        raise HTTPException(status_code=400, detail="Invalid password")

    token = create_access_token({"sub": username})

    return {
        "access_token": token,
        "token_type": "bearer"
    }
