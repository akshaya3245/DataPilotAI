from fastapi import APIRouter, UploadFile, File
import os
import shutil

router = APIRouter()


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    upload_folder = "app/uploads"

    os.makedirs(upload_folder, exist_ok=True)

    file_path = os.path.join(upload_folder, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "message": "File uploaded successfully!"
    }