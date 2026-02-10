
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from urllib.request import urlopen
from urllib.parse import urlencode
import contextlib

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

def shorten_url(url):
    api = "http://tinyurl.com/api-create.php?"
    try:
        with contextlib.closing(
            urlopen(api + urlencode({"url": url}))
        ) as res:
            return res.read().decode()
    except:
        return "Something went wrong"

("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
("/shorten", response_class=HTMLResponse)
def shorten(request: Request, url: str = Form(...)):
    short = shorten_url(url)
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "short_url": short}
    )