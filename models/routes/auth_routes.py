from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse, PlainTextResponse

from config import templates

auth_router = APIRouter(prefix="/auth")


@auth_router.get("/signup", response_class=HTMLResponse, name="signup")
async def signup_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="auth/signup.html",
    )


@auth_router.post("/signup", response_class=PlainTextResponse)
async def signup(username: str = Form(...), password: str = Form(...)):
    return username


@auth_router.get("/login", response_class=HTMLResponse, name="login")
async def login_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="auth/login.html",
    )


@auth_router.post("/login", response_class=HTMLResponse)
async def login(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="auth/login.html",
    )
