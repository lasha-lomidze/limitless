from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from config import GAMES_DATA, templates

main_router = APIRouter()


@main_router.get("/", response_class=HTMLResponse, name="index")
async def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="main/home.html",
        context={"games": GAMES_DATA},
    )


@main_router.get("/leaderboard", response_class=HTMLResponse, name="leaderboard")
async def leaderboard(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="main/leaderboard.html",
    )


@main_router.get("/dashboard", response_class=HTMLResponse, name="dashboard")
async def dashboard(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="main/dashboard.html",
    )


"""
rank by popularity / hard of use
leaderboard also by mobile vs desktop
"""
