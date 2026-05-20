import torch
import cv2
import numpy as np
from basicsr.archs.rrdbnet_arch import RRDBNet
from realesrgan import RealESRGANer
from gfpgan import GFPGANer

class ImageEnhancerService:
    _face_enhancer = None
    _device = None

    @classmethod
    def get_device(cls):
        if cls._device is None:
            cls._device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        return cls._device

    @classmethod
    def _init_models(cls):
        if cls._face_enhancer is None:
            device = cls.get_device()
            model_bg = RRDBNet(num_in_ch=3, num_out_ch=3, num_feat=64, num_block=23, num_grow_ch=32, scale=4)
            upsampler_bg = RealESRGANer(
                scale=4,
                model_path='https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth',
                model=model_bg,
                tile=400,
                half=True,
                device=device
            )
            cls._face_enhancer = GFPGANer(
                model_path='https://github.com/TencentARC/GFPGAN/releases/download/v1.3.0/GFPGANv1.3.pth',
                upscale=4,
                arch='clean',
                channel_multiplier=2,
                bg_upsampler=upsampler_bg,
                device=device
            )

    @classmethod
    def enhance(cls, img: np.ndarray) -> np.ndarray:
        cls._init_models()
        with torch.no_grad():
            _, _, output = cls._face_enhancer.enhance(
                img,
                has_aligned=False,
                only_center_face=False,
                paste_back=True
            )
        
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
            
        return output
