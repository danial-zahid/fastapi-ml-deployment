# FastAPI Machine Learning Deployment

This project serves a scikit-learn linear regression model through FastAPI. The application
is prepared for native Python deployment on Render.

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

Deploy by connecting the GitHub repository containing this project, selecting it in
Render, and entering the settings above.

Live deployment URL: `https://<your-render-service>.onrender.com`

## GitHub setup

The project has been initialized as a Git repository and contains an initial commit.
After creating a GitHub repository, set the remote and push:

```powershell
git remote add origin https://github.com/<username>/<repository>.git
git branch -M main
git push -u origin main
```

Do not replace `<username>/<repository>.git` until the actual repository URL is available.
