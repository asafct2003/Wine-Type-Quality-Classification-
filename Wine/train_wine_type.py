# step 1: imports
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import pickle

# step 2: load data
# your CSV already has a "type" column with 'white'/'red'
df = pd.read_csv("wine-quality.csv")

# step 3: X (features) / y (target)
X = df.drop(columns=["type"])                 # numeric features
y = (df["type"] == "white").astype(int)       # 1 = white, 0 = red

# step 4: split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# step 5: scale
scaler = StandardScaler()
X_train_sc = scaler.fit_transform(X_train)
X_test_sc  = scaler.transform(X_test)

# step 6: model
clf = LogisticRegression(max_iter=1000)
clf.fit(X_train_sc, y_train)

# step 7: evaluate
pred = clf.predict(X_test_sc)
print("Accuracy:", accuracy_score(y_test, pred))
print(classification_report(y_test, pred, target_names=["red","white"]))

# step 8: save artifacts
with open("wine_type_model.pkl", "wb") as f:
    pickle.dump(clf, f)

with open("wine_type_scaler.pkl", "wb") as f:
    pickle.dump(scaler, f)
