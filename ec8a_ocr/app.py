from fastapi import FastAPI, UploadFile, File
import shutil
from preprocess import preprocess_image
from ocr_engine import run_ocr
from ec8a_detector import looks_like_ec8a
from parser import extract_totals

app = FastAPI()

@app.post("/upload")
async def upload_form(file: UploadFile = File(...)):

    path = f"temp_{file.filename}"

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    img, processed = preprocess_image(path)

    ocr_texts = run_ocr(img)

    if not looks_like_ec8a(ocr_texts):
        return {"error": "Not an EC8A form"}

    totals = extract_totals(ocr_texts)

    return {
        "detected": True,
        "totals": totals
    }
