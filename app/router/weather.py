#API_KEY = "2cdd1e2dc87511cb12e543c3adeb354b"

from fastapi import HTTPException, APIRouter
from schemas.weather import WeatherRequest
import httpx

router = APIRouter(prefix="/weather", tags=["Weather"])
API_KEY = "2cdd1e2dc87511cb12e543c3adeb354b"
@router.get("/weather/today/", response_model=WeatherRequest)
async def get_weather(city:str):
    try: 
        async with httpx.AsyncClient() as client:
            resp = await client.get(
                url = "https://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={API_KEY}"
            )
            resp.raise_for_status()
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    
    return resp.json()

    
