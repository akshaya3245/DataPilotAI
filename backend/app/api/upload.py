from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile

from app.services.data_analyzer import analyze_dataset


router = APIRouter(tags=["Upload"])

UPLOAD_DIR = Path("app/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".csv", ".xlsx"}


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only CSV and Excel (.xlsx) files are allowed.",
        )

    file_path = UPLOAD_DIR / file.filename

    with open(file_path, "wb") as buffer:
        while chunk := await file.read(1024 * 1024):
            buffer.write(chunk)

    await file.close()

    try:
        analysis = analyze_dataset(file_path, extension)

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=f"Could not analyze dataset: {error}",
        )

    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "status": "success",
        "analysis": analysis,
    }