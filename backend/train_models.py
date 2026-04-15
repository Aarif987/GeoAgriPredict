import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder, OneHotEncoder
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.compose import ColumnTransformer

print("Starting model training process...")

# --- Part 1: Crop Recommendation Model ---
# This part remains the same.
print("Training Crop Recommendation Model...")

try:
    crop_df = pd.read_csv('Crop_recommendation.csv')
    X_crop = crop_df.drop('label', axis=1)
    y_crop_labels = crop_df['label']
    label_encoder = LabelEncoder()
    y_crop = label_encoder.fit_transform(y_crop_labels)
    scaler = StandardScaler()
    X_crop_scaled = scaler.fit_transform(X_crop)
    crop_model = KNeighborsClassifier(n_neighbors=5)
    crop_model.fit(X_crop_scaled, y_crop)
    crop_pipeline = {
        "model": crop_model,
        "scaler": scaler,
        "label_encoder": label_encoder
    }
    with open('crop_recommendation_model_v1.pkl', 'wb') as f:
        pickle.dump(crop_pipeline, f)
    print("Crop Recommendation Model trained and saved as 'crop_recommendation_model_v1.pkl'")
except FileNotFoundError:
    print("\nERROR: 'Crop_recommendation.csv' not found.")
    print("Please download it from Kaggle and place it in the same directory as this script.")
    exit()
except Exception as e:
    print(f"An error occurred during crop model training: {e}")
    exit()

# --- Part 2: Smart Dummy Yield Prediction Model ---
# This section is updated to learn all possible crop names.
print("\nTraining Smart Dummy Yield Prediction Model...")

try:
    # NEW: Load the crop dataset to get all possible crop names
    all_crop_names = crop_df['label'].unique().tolist()
    all_seasons = ['Kharif', 'Rabi', 'Zaid', 'Whole Year']

    # Create a more comprehensive dummy dataframe
    # This ensures the encoder learns every possible crop and season
    dummy_data = []
    for crop in all_crop_names:
        for season in all_seasons:
            dummy_data.append({
                'Crop': crop,
                'Season': season,
                'Area': np.random.uniform(1, 100),
                'Annual_Rainfall': np.random.uniform(500, 2500),
                'Fertilizer': np.random.uniform(50, 200),
                'Pesticide': np.random.uniform(10, 60)
            })
    dummy_df = pd.DataFrame(dummy_data)
    dummy_df['Yield'] = np.random.uniform(1, 10, size=len(dummy_df)) # Dummy yield

    # Define which columns are categorical and which are numerical
    categorical_features = ['Crop', 'Season']
    numerical_features = ['Area', 'Annual_Rainfall', 'Fertilizer', 'Pesticide']

    # Create a preprocessor to handle categorical data
    # handle_unknown='ignore' will prevent crashes if a new category somehow appears
    preprocessor = ColumnTransformer(
        transformers=[
            ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
        ],
        remainder='passthrough' # Keep the numerical columns as they are
    )

    # Create the full pipeline
    yield_pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('regressor', LinearRegression())
    ])

    # Train the pipeline on our new dummy data
    X_yield = dummy_df.drop('Yield', axis=1)
    y_yield = dummy_df['Yield']
    yield_pipeline.fit(X_yield, y_yield)

    # Save the new, smarter pipeline
    with open('pipe_yieldprediction.pkl', 'wb') as f:
        pickle.dump(yield_pipeline, f)
    
    print("Smart Dummy Yield Prediction Model created and saved as 'pipe_yieldprediction.pkl'")

except Exception as e:
    print(f"An error occurred during dummy yield model creation: {e}")
    exit()

print("\nModel training complete! You can now run your FastAPI server.")