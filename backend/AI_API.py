import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pickle
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI()

# This CORS configuration is correct for your setup.
origins = [
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "http://127.0.0.1:5501",
    "http://localhost:5501",
    "null"
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ScoringItem(BaseModel):
    N: float
    P: float
    K: float
    temperature: float
    humidity: float
    Ph: float
    rainfall: float
    area: float
    fertilizer: float
    pesticide: float
    season: str

# ----------- Load Models -----------
# Get the absolute path to the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Create the full path to the model files
YIELD_MODEL_PATH = os.path.join(script_dir, 'pipe_yieldprediction.pkl')
CROP_MODEL_PATH = os.path.join(script_dir, 'crop_recommendation_model_v1.pkl')

# Add checks to ensure model files exist before loading
if not os.path.exists(YIELD_MODEL_PATH):
    raise FileNotFoundError(f"FATAL: Yield model not found at '{YIELD_MODEL_PATH}'. Please run train_models.py first.")
if not os.path.exists(CROP_MODEL_PATH):
    raise FileNotFoundError(f"FATAL: Crop recommendation model not found at '{CROP_MODEL_PATH}'. Please run train_models.py first.")

try:
    with open(YIELD_MODEL_PATH, 'rb') as f:
        yield_model = pickle.load(f)

    with open(CROP_MODEL_PATH, 'rb') as f:
        crop_pipeline = pickle.load(f)
    
    if not isinstance(crop_pipeline, dict):
         raise TypeError("The 'crop_recommendation_model_v1.pkl' file should contain a dictionary.")

    crop_scaler = crop_pipeline.get("scaler")
    crop_model = crop_pipeline.get("model")
    crop_le = crop_pipeline.get("label_encoder")

    if not all([crop_scaler, crop_model, crop_le]):
        raise KeyError("The crop_recommendation_model_v1.pkl file is missing 'scaler', 'model', or 'label_encoder' keys.")

except Exception as e:
    raise RuntimeError(f"An error occurred while loading the models: {e}")

# ----------- Logic Functions -----------
def recommend_crop(N, P, K, temperature, humidity, ph, rainfall):
    data = pd.DataFrame([{'N': N, 'P': P, 'K': K, 'temperature': temperature, 'humidity': humidity, 'ph': ph, 'rainfall': rainfall}])
    scaled_data = crop_scaler.transform(data)
    pred_idx = crop_model.predict(scaled_data)[0]
    pred_crop = crop_le.inverse_transform([pred_idx])[0]
    return pred_crop.capitalize()

# FINAL FIX: This function now correctly formats the DataFrame for the new yield prediction pipeline.
def predict_yield(crop, season, area, rainfall, fertilizer, pesticide):
    # Create a DataFrame with the exact column names the model was trained on.
    df_to_predict = pd.DataFrame([{
        'Crop': crop,
        'Season': season,
        'Area': area,
        'Annual_Rainfall': rainfall,
        'Fertilizer': fertilizer,
        'Pesticide': pesticide
    }])
    # The pipeline now handles all transformations internally.
    result = yield_model.predict(df_to_predict)
    return result[0]

# ----------- API Endpoint -----------
@app.post('/api/recommend')
async def scoring_endpoint(item: ScoringItem):
    try:
        recommended_crop = recommend_crop(
            item.N, item.P, item.K,
            item.temperature, item.humidity,
            item.Ph, item.rainfall
        )
        
        final_yield = predict_yield(
            recommended_crop, item.season, item.area,
            item.rainfall, item.fertilizer, item.pesticide
        )
        
        print(f"Recommendation successful: Crop={recommended_crop}, Yield={final_yield}")
        return {"recommended_crop": recommended_crop, "predicted_yield": final_yield}

    except Exception as e:
        print(f"ERROR in /api/recommend endpoint: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ----------- Start Server -----------
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)