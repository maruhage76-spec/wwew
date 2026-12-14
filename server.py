"""
Private server. Contains the protected logic.
Install: pip install -r server-requirements.txt
Run:     uvicorn server:app --host 0.0.0.0 --port 8000
"""
import os
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Keep keys out of the code. Set them as environment variables on the server:
# MYTOOL_VALID_KEYS="key1,key2,key3"
VALID_KEYS = set(filter(None, os.getenv("MYTOOL_VALID_KEYS", "").split(",")))


class Request(BaseModel):
    text: str


def secret_logic(text: str) -> str:
    # ===== YOUR VALUABLE IP GOES HERE =====
    # Replace this with your real algorithm.
    return text.upper()


@app.post("/run")
def run(req: Request, x_api_key: str = Header(...)):
    if x_api_key not in VALID_KEYS:
        raise HTTPException(status_code=401, detail="Invalid license key")
    return {"answer": secret_logic(req.text)}
