# Liveness and readiness for the compose deployment.

from fastapi import APIRouter

from app.services.interactions import INTERACTION_TABLE

router = APIRouter(tags=["system"])


@router.get("/api/health")
async def health():
    return {
        "status": "ok",
        "interaction_rules": len(INTERACTION_TABLE),
    }


@router.get("/api/health/ready")
async def ready():
    # agents register during lifespan startup; readiness reports static config
    return {"ready": True, "checks": {"config": "loaded", "rules": "loaded"}}
