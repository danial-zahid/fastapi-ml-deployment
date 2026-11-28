# Render Deployment Report

## Assignment objective

Container-free deployment of the existing FastAPI machine-learning application on Render,
with GitHub integration and API verification.

## Project overview

The existing application exposes FastAPI with `app = FastAPI(...)` in `main.py`. It loads
`model.joblib` at startup and provides `POST /predict`.

The model accepts exactly two numeric features:

```json
{
  "feature_1": 5.1,
  "feature_2": 3.5
}
```

The existing linear model was trained with coefficients `[1, 1]`, so this example returns
`8.6`.

## Local preparation

- Inspected all project files.
- Confirmed `main.py`, `model.joblib`, `requirements.txt`, and `/predict`.
- Installed pinned dependencies.
- Preserved the existing model and prediction implementation.
- Updated `test_api.py` to accept a configurable live API URL.
- Created `.gitignore`.

## GitHub integration

The project must be committed and pushed to a repository. The exact repository URL cannot be
invented and must be provided by the student after creating the repository.

Git commands:

```powershell
cd "<project-folder>"
git init
git add .
git commit -m "Prepare FastAPI ML app for Render deployment"
git branch -M main
git remote add origin https://github.com/<username>/<repository>.git
git push -u origin main
```

If the remote already exists, replace `git remote add origin ...` with:

```powershell
git remote set-url origin https://github.com/<username>/<repository>.git
```

## Render configuration

- Language: Python 3
- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Instance type: Free if available

## API testing results

Local testing was performed with Uvicorn on `http://127.0.0.1:8000`.

- Local Swagger URL: `http://127.0.0.1:8000/docs`
- `/docs` HTTP status: `200`
- Prediction endpoint: `POST /predict`
- Local request: `{"feature_1": 5.1, "feature_2": 3.5}`
- Local Python test status: `200`
- Local prediction: `8.6`
- Live Swagger URL: pending manual Render deployment
- Live `/predict` URL: pending manual Render deployment
- Live HTTP status: pending live verification
- Live prediction: pending live verification

## Screenshot references

The `screenshots` folder is inside the project root. Capture each listed PNG only after the
corresponding manual step succeeds:

1. `01_project_structure.png`
2. `02_local_api.png`
3. `03_github_repository.png`
4. `04_render_configuration.png`
5. `05_render_deployment.png`
6. `06_live_swagger.png`
7. `07_successful_prediction.png`
8. `08_python_api_test.png`

Screenshots `01_project_structure.png`, `02_local_api.png`, and
`08_python_api_test.png` have been captured from the actual local project and application.
Screenshot `03_github_repository.png` shows the uploaded project in GitHub.
Screenshot `04_render_configuration.png` shows the native Python, build, start, and Free
instance configuration. Render requires card verification before it can start the Free
deployment, so live screenshots and live API results remain pending the user's card action.

## Final deployment URLs

- GitHub repository: https://github.com/danial-zahid/fastapi-ml-deployment
- Render live service: pending
- Render Swagger documentation: pending
