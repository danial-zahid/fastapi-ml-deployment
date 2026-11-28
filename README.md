# FastAPI Machine Learning Deployment

This project integrates the existing scikit-learn linear regression API with Render's
official [FastAPI example](https://github.com/render-examples/fastapi) deployment pattern.
The model and prediction endpoint are retained, and Render uses native Python deployment.

## Technologies

- Python
- FastAPI
- Uvicorn
- Pydantic
- scikit-learn
- joblib
- requests

## Project structure

```text
main.py
model.joblib
train_model.py
requirements.txt
render.yaml
test_api.py
.gitignore
README.md
DEPLOYMENT_REPORT.md
screenshots/
```

`model.joblib` contains the existing trained `LinearRegression` model. It predicts
`feature_1 + feature_2` and is loaded when `main.py` starts.

## Installation

```powershell
cd "<project-folder>"
py -3.13 -m pip install -r requirements.txt
```

## Run locally

```powershell
uvicorn main:app --reload
```

Open:

- Swagger UI: `http://127.0.0.1:8000/docs`
- API root: `http://127.0.0.1:8000/`
- OpenAPI schema: `http://127.0.0.1:8000/openapi.json`

## API endpoint

### `POST /predict`

Request body:

```json
{
  "feature_1": 5.1,
  "feature_2": 3.5
}
```

Example response:

```json
{
  "prediction": 8.6
}
```

The status code is `200` when the request is valid.

## Programmatic testing

Local:

```powershell
py -3.13 test_api.py
```

Live Render service:

```powershell
$env:API_BASE_URL="https://<your-render-service>.onrender.com"
py -3.13 test_api.py
```

## Render deployment

Use native Python deployment, not Docker:

- Language: Python 3
- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Instance type: Free, if available

Render configuration is also recorded in `render.yaml`. Create a Render Web Service
from the GitHub repository below, or create a Blueprint from this repository and use
that manifest.

Live deployment URL: Pending Render deployment

## GitHub repository

The deployment project is pushed to
[danial-zahid/fastapi-ml-deployment](https://github.com/danial-zahid/fastapi-ml-deployment).
The original repository was not modified.
