from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from db import supabase

security = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    res = supabase.auth.get_user(token)

    if res.user is None:
        raise HTTPException(status_code=401, detail="Invalid token")

    return {
        "id": res.user.id,
        "access_token": token
    }
