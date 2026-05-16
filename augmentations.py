"""
augmentations.py
Módulo de transformaciones y data augmentation usando Albumentations + OpenCV.
"""

import cv2
import numpy as np
import albumentations as A
from pathlib import Path


# ---------------------------------------------------------------------------
# Grupo 1 — Transformaciones geométricas obligatorias
# ---------------------------------------------------------------------------

def rotate_90(image: np.ndarray) -> np.ndarray:
    """Rota la imagen 90° en sentido antihorario."""
    return cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)


def rotate_180(image: np.ndarray) -> np.ndarray:
    """Rota la imagen 180°."""
    return cv2.rotate(image, cv2.ROTATE_180)


def rotate_270(image: np.ndarray) -> np.ndarray:
    """Rota la imagen 270° (equivale a 90° horario)."""
    return cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)


def flip_horizontal(image: np.ndarray) -> np.ndarray:
    """Espejo horizontal (flip sobre el eje Y)."""
    return cv2.flip(image, 1)


def flip_vertical(image: np.ndarray) -> np.ndarray:
    """Espejo vertical (flip sobre el eje X)."""
    return cv2.flip(image, 0)


# ---------------------------------------------------------------------------
# Grupo 1 — Transformaciones geométricas opcionales aleatorias
# ---------------------------------------------------------------------------

def random_rotate(image: np.ndarray, limit: int = 15) -> np.ndarray:
    """Rotación libre aleatoria entre -limit° y +limit°."""
    transform = A.Rotate(limit=limit, p=1.0, border_mode=cv2.BORDER_REFLECT_101)
    return transform(image=image)["image"]


def random_crop(image: np.ndarray, crop_ratio: float = 0.85) -> np.ndarray:
    """
    Recorte aleatorio que conserva al menos crop_ratio del tamaño original
    y redimensiona al tamaño original.
    """
    h, w = image.shape[:2]
    new_h = int(h * crop_ratio)
    new_w = int(w * crop_ratio)
    transform = A.Compose([
        A.RandomCrop(height=new_h, width=new_w, p=1.0),
        A.Resize(height=h, width=w, p=1.0),
    ])
    return transform(image=image)["image"]


def random_zoom(image: np.ndarray, zoom_range: float = 0.10) -> np.ndarray:
    """Zoom aleatorio ±zoom_range del tamaño original."""
    transform = A.RandomScale(scale_limit=zoom_range, p=1.0)
    result = transform(image=image)["image"]
    # Redimensionar al tamaño original
    h, w = image.shape[:2]
    return cv2.resize(result, (w, h), interpolation=cv2.INTER_LINEAR)


# ---------------------------------------------------------------------------
# Grupo 2 — Transformaciones de color y luz
# ---------------------------------------------------------------------------

def adjust_brightness(image: np.ndarray, limit: float = 0.20) -> np.ndarray:
    """Variación de brillo ±limit."""
    transform = A.RandomBrightnessContrast(
        brightness_limit=limit,
        contrast_limit=0,
        p=1.0
    )
    return transform(image=image)["image"]


def adjust_contrast(image: np.ndarray, limit: float = 0.15) -> np.ndarray:
    """Variación de contraste ±limit."""
    transform = A.RandomBrightnessContrast(
        brightness_limit=0,
        contrast_limit=limit,
        p=1.0
    )
    return transform(image=image)["image"]


def adjust_saturation(image: np.ndarray, limit: float = 0.20) -> np.ndarray:
    """Variación de saturación ±limit."""
    transform = A.HueSaturationValue(
        hue_shift_limit=0,
        sat_shift_limit=int(limit * 255),
        val_shift_limit=0,
        p=1.0
    )
    return transform(image=image)["image"]


def adjust_hue(image: np.ndarray, limit: int = 10) -> np.ndarray:
    """Variación de hue ±limit grados."""
    transform = A.HueSaturationValue(
        hue_shift_limit=limit,
        sat_shift_limit=0,
        val_shift_limit=0,
        p=1.0
    )
    return transform(image=image)["image"]


def apply_gaussian_noise(image: np.ndarray, var_limit: tuple = (10.0, 50.0)) -> np.ndarray:
    """Ruido gaussiano leve para simular cámaras de baja calidad."""
    transform = A.GaussNoise(var_limit=var_limit, p=1.0)
    return transform(image=image)["image"]


def apply_blur(image: np.ndarray, blur_limit: int = 5) -> np.ndarray:
    """Blur suave para simular imágenes fuera de foco."""
    transform = A.GaussianBlur(blur_limit=(3, blur_limit), p=1.0)
    return transform(image=image)["image"]


# ---------------------------------------------------------------------------
# Mapa de transformaciones: nombre → función
# Facilita la extensión futura del pipeline
# ---------------------------------------------------------------------------

AUGMENTATION_PIPELINE: dict = {
    # Geométricas obligatorias
    "rot90":   rotate_90,
    "rot180":  rotate_180,
    "rot270":  rotate_270,
    "flipH":   flip_horizontal,
    "flipV":   flip_vertical,
    # Geométricas opcionales
    "randRot": random_rotate,
    "crop":    random_crop,
    "zoom":    random_zoom,
    # Color y luz
    "brightness": adjust_brightness,
    "contrast":   adjust_contrast,
    "saturation": adjust_saturation,
    "hue":        adjust_hue,
    "noise":      apply_gaussian_noise,
    "blur":       apply_blur,
}
