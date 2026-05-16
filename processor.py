"""
processor.py
Lógica principal de procesamiento: itera carpetas, aplica augmentations y guarda.
"""

from pathlib import Path
from dataclasses import dataclass, field
from tqdm import tqdm

from augmentations import AUGMENTATION_PIPELINE
from utils import (
    load_image,
    save_image,
    build_output_path,
    collect_images,
    get_class_folders,
    ensure_dir,
)


@dataclass
class ProcessingStats:
    """Estadísticas acumuladas del procesamiento."""
    folders_processed: int = 0
    images_original: int = 0
    images_generated: int = 0
    errors: list[str] = field(default_factory=list)

    def report(self) -> str:
        lines = [
            "\n" + "=" * 50,
            "  RESUMEN FINAL",
            "=" * 50,
            f"  Carpetas procesadas : {self.folders_processed}",
            f"  Imágenes originales : {self.images_original}",
            f"  Imágenes generadas  : {self.images_generated}",
            f"  Errores encontrados : {len(self.errors)}",
        ]
        if self.errors:
            lines.append("\n  Detalle de errores:")
            for err in self.errors:
                lines.append(f"    - {err}")
        lines.append("=" * 50)
        return "\n".join(lines)


class ImageProcessor:
    """
    Procesa imágenes de un dataset organizado por carpetas de clase.

    Parámetros
    ----------
    input_root  : carpeta raíz del dataset original (ej. datos/cafe)
    output_root : carpeta raíz de salida          (ej. datos_limpios/cafe)
    pipeline    : diccionario {sufijo: función} de augmentations a aplicar
    """

    def __init__(
        self,
        input_root: Path,
        output_root: Path,
        pipeline: dict | None = None,
    ) -> None:
        self.input_root = input_root
        self.output_root = output_root
        self.pipeline = pipeline if pipeline is not None else AUGMENTATION_PIPELINE
        self.stats = ProcessingStats()

    # ------------------------------------------------------------------
    # API pública
    # ------------------------------------------------------------------

    def run(self) -> ProcessingStats:
        """Punto de entrada principal: procesa todas las carpetas de clase."""
        class_folders = get_class_folders(self.input_root)

        if not class_folders:
            print(f"[AVISO] No se encontraron subcarpetas en: {self.input_root}")
            return self.stats

        print(f"\nSe detectaron {len(class_folders)} carpetas de clase.")

        for class_folder in class_folders:
            self._process_class(class_folder)

        print(self.stats.report())
        return self.stats

    # ------------------------------------------------------------------
    # Métodos privados
    # ------------------------------------------------------------------

    def _process_class(self, class_folder: Path) -> None:
        """Procesa todas las imágenes dentro de una carpeta de clase."""
        images = collect_images(class_folder)

        if not images:
            print(f"[INFO] Sin imágenes en: {class_folder.name} — se omite.")
            return

        print(f"\n[Carpeta] {class_folder.name}  ({len(images)} imágenes)")

        output_class = self.output_root / class_folder.relative_to(self.input_root)
        ensure_dir(output_class)

        for img_path in tqdm(images, desc=f"  {class_folder.name}", unit="img"):
            self._process_image(img_path)

        self.stats.folders_processed += 1

    def _process_image(self, img_path: Path) -> None:
        """Carga una imagen, guarda el original y aplica todas las augmentations."""
        image = load_image(img_path)

        if image is None:
            msg = f"Imagen corrupta o ilegible: {img_path}"
            self.stats.errors.append(msg)
            return

        self.stats.images_original += 1

        # 1. Guardar imagen original renombrada
        original_out = build_output_path(
            img_path, self.input_root, self.output_root, suffix="original"
        )
        if save_image(image, original_out):
            self.stats.images_generated += 1
        else:
            self.stats.errors.append(f"No se pudo guardar original: {original_out}")

        # 2. Aplicar cada augmentation del pipeline
        for suffix, transform_fn in self.pipeline.items():
            try:
                augmented = transform_fn(image)
                out_path = build_output_path(
                    img_path, self.input_root, self.output_root, suffix=suffix
                )
                if save_image(augmented, out_path):
                    self.stats.images_generated += 1
                else:
                    self.stats.errors.append(
                        f"No se pudo guardar {suffix}: {out_path}"
                    )
            except Exception as exc:
                msg = f"Error en '{suffix}' para {img_path.name}: {exc}"
                self.stats.errors.append(msg)


# ---------------------------------------------------------------------------
# NOTE: División train/val/test — preparado para implementación futura
# ---------------------------------------------------------------------------
# def split_dataset(source: Path, dest: Path,
#                   train: float = 0.7,
#                   val: float = 0.15,
#                   test: float = 0.15) -> None:
#     """
#     Divide el dataset procesado en train / validation / test.
#     TODO: implementar cuando sea requerido.
#     """
#     raise NotImplementedError("split_dataset aún no implementado.")
