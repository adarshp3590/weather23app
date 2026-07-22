from django.shortcuts import render
from decouple import config
import requests


API_KEY = config("WEATHER_API_KEY")


def get_weather(city=None, lat=None, lon=None):
    """
    Fetch current weather and 5-day forecast.
    Returns:
        weather_data, forecast_data
    """

    weather_data = None
    forecast_data = []

    # ----------------------------
    # Current Weather URL
    # ----------------------------
    if city:
        weather_url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={city}&appid={API_KEY}&units=metric"
        )

        forecast_url = (
            f"https://api.openweathermap.org/data/2.5/forecast"
            f"?q={city}&appid={API_KEY}&units=metric"
        )

    else:
        weather_url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
        )

        forecast_url = (
            f"https://api.openweathermap.org/data/2.5/forecast"
            f"?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
        )

    # ----------------------------
    # Current Weather
    # ----------------------------
    weather_response = requests.get(weather_url)

    if weather_response.status_code == 200:

        data = weather_response.json()

        weather_data = {

            "city": data["name"],

            "temp": round(data["main"]["temp"]),

            "feels_like": round(data["main"]["feels_like"]),

            "humidity": data["main"]["humidity"],

            "pressure": data["main"]["pressure"],

            "wind": data["wind"]["speed"],

            "visibility": data.get("visibility", 0) // 1000,

            "description": data["weather"][0]["description"],

            "icon": data["weather"][0]["icon"],

        }

    # ----------------------------
    # Forecast
    # ----------------------------
    forecast_response = requests.get(forecast_url)

    if forecast_response.status_code == 200:

        forecast_json = forecast_response.json()

        for item in forecast_json["list"][::8]:

            forecast_data.append({

                "date": item["dt_txt"].split(" ")[0],

                "temp": round(item["main"]["temp"]),

                "icon": item["weather"][0]["icon"],

                "description": item["weather"][0]["description"],

            })

    return weather_data, forecast_data


# ==========================================
# Home
# ==========================================

def home(request):

    weather = None
    forecast = []

    if request.method == "POST":

        city = request.POST.get("city")

        weather, forecast = get_weather(city=city)

    return render(request, "index.html", {

        "weather": weather,

        "forecast": forecast,

    })


# ==========================================
# Current Location
# ==========================================

def location_weather(request):

    lat = request.GET.get("lat")
    lon = request.GET.get("lon")

    weather, forecast = get_weather(

        lat=lat,

        lon=lon,

    )

    return render(request, "index.html", {

        "weather": weather,

        "forecast": forecast,

    })