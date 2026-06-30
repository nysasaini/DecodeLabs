# ==============================
# Titanic Survival Prediction
# Project 2 - DecodeLabs
# ==============================

# Import the pandas library
import pandas as pd
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Load the dataset
df = pd.read_csv("dataset/train.csv")

# Display the first 5 rows
print("First 5 Rows of the Dataset:")
print(df.head())

# Display the shape of the dataset
print("\nDataset Shape:")
print(df.shape)

# Display information about the dataset
print("\nDataset Information:")
print(df.info())

# Display the column names
print("\nColumn Names:")
print(df.columns)

# Display missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Display basic statistics
print("\nStatistical Summary:")
print(df.describe())

# ==============================
# Data Preprocessing
# ==============================

# Fill missing Age values with the median age
df["Age"] = df["Age"].fillna(df["Age"].median())

# Fill missing Embarked values with the most common port
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

# Drop the Cabin column
df.drop("Cabin", axis=1, inplace=True)

# Convert categorical columns into numbers
df["Sex"] = df["Sex"].map({"male": 0, "female": 1})
df["Embarked"] = df["Embarked"].map({"S": 0, "C": 1, "Q": 2})

# Remove columns not used for training
df.drop(["PassengerId", "Name", "Ticket"], axis=1, inplace=True)

# Display the cleaned dataset
print("\nCleaned Dataset:")
print(df.head())

# ==============================
# Select Features and Target
# ==============================

# Features (Input)
X = df.drop("Survived", axis=1)

# Target (Output)
y = df["Survived"]

print("\nFeatures:")
print(X.head())

print("\nTarget:")
print(y.head())


from sklearn.model_selection import train_test_split
# ==============================
# Split Dataset
# ==============================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Data Shape:", X_train.shape)
print("Testing Data Shape:", X_test.shape)

from sklearn.tree import DecisionTreeClassifier
# ==============================
# Train the Model
# ==============================

model = DecisionTreeClassifier(random_state=42)

model.fit(X_train, y_train)

print("\nModel trained successfully!")
# ==============================
# Make Predictions
# ==============================

y_pred = model.predict(X_test)

print("\nFirst 10 Predictions:")
print(y_pred[:10])
# ==============================
# Evaluate the Model
# ==============================

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:")
print(f"{accuracy * 100:.2f}%")

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))