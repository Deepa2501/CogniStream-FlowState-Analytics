
from fastapi import APIRouter, HTTPException, Query

from backend.services.analytics_service import (
    get_overview_analytics,
    get_developer_analytics,
    get_source_analytics,
    get_context_switch_analytics,
    get_focus_session_analytics,
)

router = APIRouter(
    prefix="/api/v1/analytics",
    tags=["Analytics"],
)


@router.get("/overview")
def overview():
    try:
        return get_overview_analytics()
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to fetch overview analytics.",
        )


@router.get("/developers")
def developers():
    try:
        return get_developer_analytics()
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to fetch developer analytics.",
        )


@router.get("/sources")
def sources():
    try:
        return get_source_analytics()
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to fetch source analytics.",
        )


@router.get("/context-switches")
def context_switches():
    try:
        return get_context_switch_analytics()
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to fetch context-switch analytics.",
        )


@router.get("/focus-sessions")
def focus_sessions(
    inactivity_threshold_seconds: int = Query(
        default=1800,
        gt=0,
    ),
):
    try:
        return get_focus_session_analytics(
            inactivity_threshold_seconds
        )
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to fetch focus-session analytics.",
        )
