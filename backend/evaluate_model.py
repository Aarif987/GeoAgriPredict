import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report

# Load the dataset from your local folder
try:
    df = pd.read_csv('Crop_recommendation.csv')

    # 1. Preprocessing the data
    X = df.drop('label', axis=1)
    y_labels = df['label']

    # Encode string labels into numbers
    label_encoder = LabelEncoder()
    y = label_encoder.fit_transform(y_labels)

    # 2. Splitting the dataset into training (80%) and testing (20%) sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    # 3. Scaling the features for the KNN model
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # 4. Training the K-Nearest Neighbors (KNN) model
    knn_model = KNeighborsClassifier(n_neighbors=5)
    knn_model.fit(X_train_scaled, y_train)

    # 5. Making predictions on the unseen test data
    y_pred = knn_model.predict(X_test_scaled)

    # 6. Calculating and printing the evaluation metrics
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, average='macro')
    recall = recall_score(y_test, y_pred, average='macro')
    f1 = f1_score(y_test, y_pred, average='macro')

    class_report = classification_report(y_test, y_pred, target_names=label_encoder.classes_)

    print("--- Model Performance Metrics ---")
    print(f"Accuracy: {accuracy:.2%}")
    print(f"Precision (Macro): {precision:.4f}")
    print(f"Recall (Macro): {recall:.4f}")
    print(f"F1-Score (Macro): {f1:.4f}")
    print("\n--- Detailed Classification Report ---")
    print(class_report)

except FileNotFoundError:
    print("Error: 'Crop_recommendation.csv' not found. Make sure it's in the same folder as this script.")
except Exception as e:
    print(f"An error occurred: {e}")