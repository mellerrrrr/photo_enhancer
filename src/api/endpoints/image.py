import uuid
import time
import cv2
import numpy as np
from pathlib import Path
from fastapi import APIRouter, UploadFile, File
from fastapi.responses import Response
from src.services.image_service import ImageEnhancerService
from src.core.database import save_image, get_image

router = APIRouter()

@router.post("/enhance-photo/")
async def enhance_photo(file: UploadFile = File(...)):
    start_time = time.time()

    contents = await file.read()
    nparr = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    if img is None:
        return {"status": "error", "message": "Не удалось прочитать изображение"}

    try:
        output = ImageEnhancerService.enhance(img)
    except Exception as e:
        return {"status": "error", "message": f"Ошибка обработки: {str(e)}"}

    safe_filename = f"enhanced_{uuid.uuid4().hex}.jpg"
    success, encoded_image = cv2.imencode('.jpg', output)
    if not success:
        return {"status": "error", "message": "Не удалось закодировать изображение"}
    image_bytes = encoded_image.tobytes()

    if not save_image(safe_filename, image_bytes):
        return {"status": "error", "message": "Ошибка сохранения в БД"}

    process_time = round(time.time() - start_time, 2)

    return {
        "status": "success",
        "processing_time": f"{process_time}s",
        "download_url": f"/download/{safe_filename}"
    }

@router.get("/download/{filename}")
async def download_file(filename: str):
    safe_name = Path(filename).name
    data = get_image(safe_name)
    if data:
        return Response(content=data, media_type="image/jpeg")
    return {"error": "Файл не найден"}
