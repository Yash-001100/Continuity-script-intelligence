from app.scene_splitter import split_into_scenes
from app.call_sheet import parse_call_sheet
from fastapi import FastAPI, UploadFile, File
from app.parser import extract_text
import os
import shutil

app = FastAPI(
    title="ContinuityAI Script Intelligence API",
    version="1.0.0"
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/")
def root():
    return {
        "status": "running",
        "message": "ContinuityAI Script Intelligence API"
    }


@app.post("/upload-script")
async def upload_script(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "message": "File uploaded successfully",
        "filename": file.filename,
        "path": file_path
    }


@app.post("/parse-script")
async def parse_script(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text(file_path)
    scenes = split_into_scenes(text)

    return {
        "filename": file.filename,
        "scene_count": len(scenes),
        "first_scene": scenes[0] if scenes else "No scenes found"
    }


@app.post("/parse-call-sheet")
async def parse_call_sheet_api(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text(file_path)
    data = parse_call_sheet(text)

    return {
        "filename": file.filename,
        "call_sheet": data
    }
    