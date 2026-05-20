import os
import torch
import cv2
from pathlib import Path


from basicsr.archs.rrdbnet_arch import RRDBNet
from realesrgan import RealESRGANer


from gfpgan import GFPGANer


CURRENT_DIR = Path(__file__).resolve().parent
SRC_DIR = CURRENT_DIR.parent
INPUT_DIR = SRC_DIR / "image_bad"
OUTPUT_DIR = SRC_DIR / "image_good"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("Инициализация гибридного конвейера ИИ ")


device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"Используем устройство: {device}")

print("Загружаем модель фона")
model_bg = RRDBNet(num_in_ch=3, num_out_ch=3, num_feat=64, num_block=23, num_grow_ch=32, scale=4)
upsampler_bg = RealESRGANer(
    scale=4,
    model_path='https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth',
    model=model_bg,
    tile=0,
    tile_pad=10,
    pre_pad=0,
    half=True,
    device=device
)

print("Загружаем модель лиц (GFPGAN)...")
face_enhancer = GFPGANer(
    model_path='https://github.com/TencentARC/GFPGAN/releases/download/v1.3.0/GFPGANv1.3.pth',
    upscale=4,
    arch='clean',
    channel_multiplier=2,
    bg_upsampler=upsampler_bg,
    device=device
)

print(f"Ищем картинки в: {INPUT_DIR}")


for img_path in INPUT_DIR.glob('*.*'):
    if img_path.suffix.lower() not in ['.jpg', '.jpeg', '.png']:
        continue

    print(f"Обрабатываю файл: {img_path.name}...")
    img = cv2.imread(str(img_path))

    if img is None:
        print(f"Ошибка чтения файла: {img_path.name}")
        continue

    with torch.no_grad():
        _, _, output = face_enhancer.enhance(
            img,
            has_aligned=False,
            only_center_face=False,
            paste_back=True
        )

    out_filename = f"best_{img_path.name}"
    out_path = OUTPUT_DIR / out_filename
    cv2.imwrite(str(out_path), output)

    torch.cuda.empty_cache()
    print(f"Готово! Сохранено как: {out_filename}")

print("\nВсе фотографии успешно улучшены!")