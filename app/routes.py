from fastapi import APIRouter, Form, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from app.gemini_service import get_vehicle_info, compare_vehicles, get_maintenance_tips

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@router.post("/info", response_class=HTMLResponse)
async def get_info(request: Request, vehicle_name: str = Form(...)):
    answer = get_vehicle_info(vehicle_name)
    return templates.TemplateResponse("index.html", {
        "request": request,
        "response": answer,
        "active_tab": "info",
        "vehicle_name": vehicle_name
    })

@router.post("/compare", response_class=HTMLResponse)
async def compare(request: Request, vehicle1: str = Form(...), vehicle2: str = Form(...)):
    answer = compare_vehicles(vehicle1, vehicle2)
    return templates.TemplateResponse("index.html", {
        "request": request,
        "response": answer,
        "active_tab": "compare",
        "vehicle1": vehicle1,
        "vehicle2": vehicle2
    })

@router.post("/maintenance", response_class=HTMLResponse)
async def maintenance(request: Request, vehicle_type: str = Form(...)):
    answer = get_maintenance_tips(vehicle_type)
    return templates.TemplateResponse("index.html", {
        "request": request,
        "response": answer,
        "active_tab": "maintenance",
        "vehicle_type": vehicle_type
    })
