from fastapi import HTTPException, Depends, status
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session
from core.security import decode_token
from core.database import get_db
from models.user import User

oauth2 = HTTPBearer()

def get_current_user(token=Depends(oauth2), db: Session = Depends(get_db)):
    try:
        payload = decode_token(token.credentials)
        if not payload or "sub" not in payload:
            raise Exception()

        user = db.query(User).filter(User.id == payload["sub"]).first()
        if not user:
            raise Exception()

        return user
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )


def require_admin(user=Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Forbidden: Not authorized for this action")
    return user


def require_tenant(user=Depends(get_current_user)):
    if user.role != "tenant_user":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Tenant only")
    return user