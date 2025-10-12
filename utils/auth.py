from fastapi import Header, HTTPException, status

TOKEN = "work123"

def verify_token(x_token: str = Header(...)):
    if x_token != TOKEN:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing token"
        )
