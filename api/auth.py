from fastapi import Header, HTTPException

def require_api_token(authorization: str | None = Header(default=None)):
    # API remains disabled unless an operator explicitly configures a token.
    from os import getenv
    token=getenv("INTERVISION_API_TOKEN")
    if not token: raise HTTPException(status_code=503,detail="API authentication is not configured")
    if authorization != f"Bearer {token}": raise HTTPException(status_code=401,detail="Invalid API token")
    return True
