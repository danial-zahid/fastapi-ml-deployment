import joblib
from sklearn.linear_model import LinearRegression


# Small reproducible example model: predicts feature_1 + feature_2.
X = [
    [0.0, 0.0],
    [1.0, 1.0],
    [2.0, 2.0],
    [3.0, 3.0],
    [4.0, 4.0],
]
y = [0.0, 2.0, 4.0, 6.0, 8.0]

model = LinearRegression()
model.fit(X, y)
joblib.dump(model, "model.joblib")
