from fastapi import APIRouter, HTTPException, Annotated, Query, Path, Header
from sqlalchemy import select

router = APIRouter(prefix="/auth", tags=["Auth"])




#query param -shartli teshkiruv
@router.get("/dashboard/ ")
async def enter_dashboard(api_key:Annotated[str, Query(description="API key for dashboard access")]):
    secret_key ="eshamt123"
    if api_key != secret_key:
        raise HTTPException(status_code=401, detail="Invalid API key")
    return {"message": "Dashboard accessed successfully"}

@router.get("/profile/{user_id}/")
async def get_profile(user_id:int, include_posts:Annotated[bool, Query(description="Include user's posts in the response")] = False):
    profile_data = {"user_id": user_id, "name": "John Doe", "bio": "Sample bio"}

    if include_posts:
        profile_data["posts"] = [
            {"post_id": 1, "title": "First Post"},
            {"post_id": 2, "title": "Second Post"},
        ]

    return profile_data

@router.get("/admikn/{admin_id}/")
async def get_admin_profile(admin_id: Annotated[int, Path(title="Admin ID", ge=1)], token: Annotated[str, Query(title="Maxfif token")]):
    if admin_id == 1 and token != "maxfif123":
        raise HTTPException(status_code=403, detail="Forbidden: Invalid token for admin access")

    raise HTTPException(
        status_code=404, detail="Admin profile not found"
    )
    
@router.get("/search-data/")
async def get_secret_data(x_token: Annotated[str | None, Header(description="Secret token header")] = None):
    if x_token != "secrettoken123":
        raise HTTPException(status_code=403, detail="Forbidden: Invalid or missing token")

    raise HTTPException(
        status_code=404, detail="Data not found"
    )
