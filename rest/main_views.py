from fastapi.responses import HTMLResponse
from . import router

@router.get("/", response_class=HTMLResponse)
async def home_page():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Главная</title>
    </head>
    <body>
        <h1>Добро пожаловать!</h1>
        <a href="/about">О нас</a>
        <br>
        <a href="/api/v1/books">API книг</a>
    </body>
    </html>
    """

@router.get("/about", response_class=HTMLResponse)
async def about_page():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>О нас</title>
    </head>
    <body>
        <h1>О нас</h1>
        <p>Это учебное FastAPI приложение</p>
        <a href="/">На главную</a>
    </body>
    </html>
    """