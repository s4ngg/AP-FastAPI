from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from services.openai_service import get_recommendations

router = APIRouter()

class RecommendRequest(BaseModel):
    categories: list[str]
    wishlist: list[str] = []

@router.post("/recommend")
def recommend(request: RecommendRequest):
    try:
        result = get_recommendations(request.categories, request.wishlist)
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))