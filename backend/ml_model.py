import pandas as pd

from sklearn.ensemble import RandomForestClassifier

from sklearn.model_selection import train_test_split

from sklearn.metrics import accuracy_score

import joblib


# -----------------------------------
# Load Dataset
# -----------------------------------


data = pd.read_csv(
    'dataset/malware_dataset.csv'
)


# -----------------------------------
# Remove Missing Values
# -----------------------------------


data = data.dropna()


# -----------------------------------
# Select Features and Labels
# -----------------------------------

# Last column is malware label

X = data.iloc[:, :-1]

y = data.iloc[:, -1]


# -----------------------------------
# Convert Text Labels to Numbers
# -----------------------------------

from sklearn.preprocessing import LabelEncoder

encoder = LabelEncoder()

y = encoder.fit_transform(y)


# -----------------------------------
# Split Dataset
# -----------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# -----------------------------------
# Create Random Forest Model
# -----------------------------------

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# -----------------------------------
# Train Model
# -----------------------------------

model.fit(X_train, y_train)


# -----------------------------------
# Test Accuracy
# -----------------------------------

predictions = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    predictions
)

print(
    'Model Accuracy:',
    accuracy
)


# -----------------------------------
# Save Model
# -----------------------------------

joblib.dump(
    model,
    'dataset/trained_model.pkl'
)


# -----------------------------------
# Save Label Encoder
# -----------------------------------

joblib.dump(
    encoder,
    'dataset/label_encoder.pkl'
)


# -----------------------------------
# Prediction Function
# -----------------------------------


def predict_malware(features):

    import pandas as pd

    trained_model = joblib.load(
        'dataset/trained_model.pkl'
    )

    encoder = joblib.load(
        'dataset/label_encoder.pkl'
    )

    # Load dataset again to get column names

    data = pd.read_csv(
        'dataset/malware_dataset.csv'
    )

    X = data.iloc[:, :-1]

    # Create dataframe

    feature_df = pd.DataFrame(
        [features],
        columns=X.columns
    )

    # Predict

    prediction = trained_model.predict(
        feature_df
    )

    malware_name = encoder.inverse_transform(
        prediction
    )

    return malware_name[0]

# -----------------------------------
# Test Prediction
# -----------------------------------

if __name__ == '__main__':

    sample_features = X.iloc[0].tolist()

    result = predict_malware(
        sample_features
    )

    print(
        'Predicted Malware Type:',
        result
    )
