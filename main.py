from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import cv2
import numpy as np
from PIL import Image
import io

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Blinds AI backend is running"}

@app.post("/auto_fit")
async def auto_fit(room: UploadFile = File(...), product: UploadFile = File(...)):
    # Placeholder logic to test server upload
    return {"ok": True, "message": "Files received", "room": room.filename, "product": product.filename}
