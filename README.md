# 🌱 GeoAgriPredict

GeoAgriPredict is an intelligent crop recommendation and yield prediction system that leverages Machine Learning to assist farmers in making data-driven agricultural decisions.

This project uses soil and environmental parameters such as Nitrogen (N), Phosphorus (P), Potassium (K), pH, temperature, humidity, and rainfall to recommend the most suitable crop and estimate yield.

---

## 🚀 Features

- 🌾 Crop Recommendation using Machine Learning (KNN Model)
- 📊 Yield Prediction Model
- 🌐 Interactive Web Interface (Frontend)
- ⚡ Fast Backend API (Python)
- 📈 High Accuracy (~97.95%)

---

## 🧠 Tech Stack

- **Backend:** Python, FastAPI / Flask
- **Frontend:** HTML, CSS, JavaScript
- **Machine Learning:** Scikit-learn
- **Libraries:** Pandas, NumPy

---

## 📁 Project Structure


GeoAgriPredict/
│
├── backend/
│ ├── app.py
│ ├── train_models.py
│ ├── evaluate_model.py
│
├── frontend/
│ ├── index.html
│ ├── script.js
│ ├── style.css
│
├── data/
│ └── crop_recommendation.csv
│
├── model/
│ ├── crop_model.pkl
│ ├── yield_model.pkl
│
├── requirements.txt
├── README.md
└── .gitignore


---

## ⚙️ How It Works

1. User inputs soil and climate parameters  
2. Frontend sends data to backend API  
3. ML model processes input  
4. System returns:
   - Recommended Crop 🌾
   - Predicted Yield 📊  

---

## ▶️ How to Run the Project

### 1. Clone the Repository

git clone https://github.com/YOUR_USERNAME/GeoAgriPredict.git

cd GeoAgriPredict


### 2. Install Dependencies

pip install -r requirements.txt


### 3. Run Backend

python backend/app.py


### 4. Open Frontend
Open `frontend/index.html` in your browser

---

## 📊 Model Details

- Algorithm: **K-Nearest Neighbors (KNN)**
- Features:
  - Nitrogen (N)
  - Phosphorus (P)
  - Potassium (K)
  - pH
  - Temperature
  - Humidity
  - Rainfall

- Accuracy: **97.95%**

---



## 📌 Future Improvements

- Deploy as a cloud-based application
- Add real-time weather API integration
- Mobile application support
- Improve model using ensemble methods

---

## 👨‍💻 Author

**Aarif Mohammed J K**

---

## 📜 License

This project is for educational and research purposes.