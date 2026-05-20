import time
from fastapi import APIRouter, UploadFile, File
from src.core.database import save_image

router = APIRouter()

@router.post("/upload-file/")
async def upload_file(file: UploadFile = File(...)):
    start_time = time.time()
    contents = await file.read()

    if save_image(file.filename, contents):
        process_time = round(time.time() - start_time, 2)
        return {
            "status": "success",
            "message": "Файл успешно сохранен!",
            "filename": file.filename,
            "upload_time_seconds": process_time
        }
    return {"status": "error", "message": "Ошибка сохранения в БД"}
