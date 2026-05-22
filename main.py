from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
import pandas as pd
import joblib
from pathlib import Path

app = FastAPI(title="Luxury Watch Price Predictor", version="1.0")

# Загружаем финальную модель
MODEL_PATH = Path(__file__).parent / "models" / "final_model.pkl"
model = joblib.load(MODEL_PATH) if MODEL_PATH.exists() else None

FEATURE_COLS = ['brand_grouped', 'mvmt', 'casem', 'bracem', 'sex', 'age', 'is_gold', 'is_vintage']

TOP_BRANDS = [
    'Rolex', 'Omega', 'Patek Philippe', 'Audemars Piguet', 'Cartier',
    'IWC', 'Breitling', 'TAG Heuer', 'Panerai', 'Jaeger-LeCoultre',
    'Vacheron Constantin', 'Richard Mille', 'Hublot', 'A. Lange & Söhne', 'Zenith'
]


class WatchFeatures(BaseModel):
    brand: str
    mvmt: str       # тип механизма
    casem: str      # материал корпуса
    bracem: str     # материал браслета
    sex: str        # пол
    yop: int        # год производства


class PredictionResponse(BaseModel):
    predicted_price_usd: float
    brand_grouped: str


@app.get("/")
def root():
    return {"message": "Watch Price Predictor API. Используйте POST /predict"}


@app.post("/predict", response_model=PredictionResponse)
def predict(watch: WatchFeatures):
    age = 2026 - watch.yop
    is_vintage = int(age > 30)
    is_gold = int('gold' in watch.casem.lower())
    brand_grouped = watch.brand if watch.brand in TOP_BRANDS else 'Other'

    X = pd.DataFrame([{
        'brand_grouped': brand_grouped,
        'mvmt': watch.mvmt,
        'casem': watch.casem,
        'bracem': watch.bracem,
        'sex': watch.sex,
        'age': age,
        'is_gold': is_gold,
        'is_vintage': is_vintage,
    }])

    price = float(model.predict(X)[0])

    return PredictionResponse(
        predicted_price_usd=round(price, 2),
        brand_grouped=brand_grouped
    )


@app.get("/brands")
def get_brands():
    return {"top_brands": TOP_BRANDS, "other": "Other"}


@app.get("/options")
def get_options():
    return {
        "mvmt": ["Automatic", "Manual winding", "Quartz", "Unknown"],
        "casem": ["Stainless Steel", "Yellow Gold", "White Gold", "Rose Gold",
                  "Titanium", "Platinum", "Ceramic", "Unknown"],
        "bracem": ["Stainless Steel", "Leather", "Rubber", "Yellow Gold",
                   "White Gold", "Titanium", "Fabric", "Unknown"],
        "sex": ["Men's watch/Unisex", "Women's watch", "Unknown"],
    }
