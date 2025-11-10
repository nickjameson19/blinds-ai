from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Blinds AI - Minimal")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Blinds AI backend is running (minimal)"}



@app.post("/auto_fit")
async def auto_fit(room: UploadFile = File(...), product: UploadFile = File(...)):
    # Just echo filenames to prove endpoint works
    return {"ok": True, "room": room.filename, "product": product.filename}
