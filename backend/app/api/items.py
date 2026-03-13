from fastapi import APIRouter

router = APIRouter()

@router.get("/{asset_id}")
def get_item(asset_id: int):
    return {"asset_id": asset_id}