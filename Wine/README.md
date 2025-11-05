🍷 Wine Type Prediction (Red or White)

This project predicts whether a wine is Red or White using its chemical properties. It uses a Machine Learning model (Logistic Regression) trained on the wine-quality dataset and provides a clean Flask web interface with a wine-theme UI.

✅ Features

✅ Predicts wine type: Red Wine or White Wine

✅ Uses chemical features like acidity, pH, alcohol, etc.

✅ Machine Learning model saved as .pkl file

✅ Attractive wine-themed UI (Burgundy + Gold)

✅ Built using Flask + Scikit-Learn + HTML/CSS

📁 Project Structure
wine-type-prediction/
│
├─ wine-quality.csv             # Dataset
├─ train_wine_type.py           # Model training script
├─ wine_type_model.pkl          # Trained ML model
├─ wine_type_scaler.pkl         # StandardScaler for input data
├─ app.py                       # Flask web application
│
└─ templates/
   └─ index.html                # Wine-themed UI form

⚙️ Installation & Setup
1️⃣ Clone or download the project and open terminal inside the folder.
2️⃣ Install required Python libraries:
pip install flask pandas scikit-learn

3️⃣ Train the model (only needed if .pkl files do not exist):
python train_wine_type.py


This will generate:

wine_type_model.pkl

wine_type_scaler.pkl

4️⃣ Run the Flask App:
python app.py


Go to your browser and open:
👉 http://127.0.0.1:5000

🧪 Input Fields (Required in UI)
Feature Name	Description
fixed acidity	Acids that remain after fermentation
volatile acidity	Acetic acid content
citric acid	Adds freshness and flavor
residual sugar	Sugar after fermentation
chlorides	Salt content
free sulfur dioxide	Free SO₂ level
total sulfur dioxide	Total SO₂ level
density	Density of wine
pH	Acidity level
sulphates	Wine preservative
alcohol	Alcohol percentage
quality	Quality rating (0–10)
🎨 Wine-Themed UI Preview

Dark Wine (#2c1a1a) background

Gold headings (luxury wine label effect)

Glass-like form container

Responsive layout

💡 How It Works

User enters wine chemical properties

Flask collects the data from HTML form

Data is scaled using saved wine_type_scaler.pkl

ML model (wine_type_model.pkl) predicts wine type

UI displays: “Red Wine 🍷” or “White Wine 🍷”

🚀 Future Improvements

✅ Add Wine Glass Icon Based on Prediction

✅ Show probability (%) of Red vs White

✅ Deploy on Render / Heroku

✅ Store prediction history / charts

👨‍💻 Author

Developed by: Your Name
Feel free to modify and enhance this project!

⭐ If you like this project, don’t forget to star it and share! 🍷