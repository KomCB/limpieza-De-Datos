"""
utils.py
Utilidades generales: carga/guardado de imágenes, validación, nombres únicos.
"""

import cv2
import numpy as np
from pathlib import Path

# Extensiones válidas de imagen
VALID_EXTENSIONS: set = {".jpg", ".jpeg", ".png"}


def is_valid_image(path: Path) -> bool:
    """Verifica si el archivo tiene una extensión de imagen válida."""
    return path.suffix.lower() in VALID_EXTENSIONS


def load_image(path: Path) -> np.ndarray | None:
    """
    Carga una imagen en formato BGR con OpenCV.
    Retorna None si la imagen está corrupta o no se puede leer.
    """
    try:
        image = cv2.imread(str(path))
        if image is None:
            return None
        # Verificar que tiene dimensiones válidas
        if image.ndim < 2 or image.shape[0] == 0 or image.shape[1] == 0:
            return None
        return image
    except Exception:
        return None


def save_image(image: np.ndarray, output_path: Path) -> bool:
    """
    Guarda una imagen en disco.
    Retorna True si fue exitoso, False en caso contrario.
    """
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        success = cv2.imwrite(str(output_path), image)
        return success
    except Exception:
        return False


def build_output_path(
    input_path: Path,
    input_root: Path,
    output_root: Path,
    suffix: str,
) -> Path:
    """
    Construye la ruta de salida manteniendo la estructura de carpetas.

    Ejemplo:
        input_root  = datos/cafe
        input_path  = datos/cafe/hongoscafe1/img1.jpg
        output_root = datos_limpios/cafe
        suffix      = rot90
        → datos_limpios/cafe/hongoscafe1/img1_rot90.jpg
    """
    relative = input_path.relative_to(input_root)
    stem = relative.stem
    extension = relative.suffix.lower()
    new_name = f"{stem}_{suffix}{extension}"
    return output_root / relative.parent / new_name


def collect_images(folder: Path) -> list[Path]:
    """
    Recolecta recursivamente todas las imágenes válidas dentro de una carpeta.
    Retorna lista de Paths ordenada.
    """
    images = [
        p for p in sorted(folder.rglob("*"))
        if p.is_file() and is_valid_image(p)
    ]
    return images


def ensure_dir(path: Path) -> None:
    """Crea el directorio y sus padres si no existen."""
    path.mkdir(parents=True, exist_ok=True)


def get_class_folders(root: Path) -> list[Path]:
    """
    Retorna todas las subcarpetas directas de root (carpetas de clase/hongo).
    """
    return sorted([p for p in root.iterdir() if p.is_dir()])
