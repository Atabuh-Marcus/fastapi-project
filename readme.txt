uv --version

mkdir fastapi-app

cd fastapi-app

Create a virtual environment with : uv venv
Activate it: .venv\Scripts\activate
Install FastAPI + Uvicorn using uv: uv pip install fastapi uvicorn

Then open it in VS Code to create main: code main.py

uv init

uv add fastapi

now run and open the folder

Run the FastAPI app (development): uvicorn main:app --reload
if it dosn't run 

repeat 
.venv\Scripts\Activate
pip install fastapi uvicorn
(or if you’re using uv)
uv pip install fastapi uvicorn
uvicorn --version

uvicorn main:app --reload --port 8000


You should see:Uvicorn running on http://127.0.0.1:8000


Open in browser

API: 👉 http://127.0.0.1:8000

Swagger UI (auto docs): 👉 http://127.0.0.1:8000/docs

ReDoc: 👉 http://127.0.0.1:8000/redoc



fastapi-app/
│── .venv/
│── main.py
│── requirements.txt (optional)


To export dependencies:uv pip freeze > requirements.txt



