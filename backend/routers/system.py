from fastapi import APIRouter

router = APIRouter(tags=["System"])


@router.get("/")
def home():
    return {"message": "Welcome to CricketIQ API!", "status": "Running Successfully"}


@router.get("/health")
def health():
    return {"status": "healthy", "project": "CricketIQ"}
