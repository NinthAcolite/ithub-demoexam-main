from fastapi import FastAPI
from fastapi.templating import Jinja2Templates

app = FastAPI(title="Корочки.есть")

templates = Jinja2Templates(directory="templates")

@app.get("/login")
async def login_page(request:Request):
    return templates.TemplateResponse
("login.html", 
        {"request":request,
        "error":None,
        "success":None,
        "user":None
        })

