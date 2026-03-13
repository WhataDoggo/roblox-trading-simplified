from fastapi import APIRouter

router = APIRouter()

@router.post("/analyze")
def analyze_trade():
    return {"status": "Coming soon, just started the project be patient"}