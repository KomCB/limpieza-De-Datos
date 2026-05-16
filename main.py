"""
main.py
Punto de entrada del programa de limpieza y aumento de datos.

Uso:
    python main.py
"""

import sys
print(sys.executable)
from pathlib import Path

from processor import ImageProcessor


def ask_input_path() -> Path:
    """Solicita al usuario la ruta del dataset y valida que exista."""
    while True:
        raw = input("\nIngrese la ruta del dataset: ").strip()
        if not raw:
            print("[ERROR] La ruta no puede estar vacía.")
            continue
        path = Path(raw).expanduser().resolve()
        if not path.exists():
            print(f"[ERROR] La ruta no existe: {path}")
            continue
        if not path.is_dir():
            print(f"[ERROR] La ruta no es una carpeta: {path}")
            continue
        return path


def build_output_root(input_root: Path) -> Path:
    """
    Construye la ruta de salida reemplazando el nombre de la carpeta raíz
    con 'datos_limpios/<nombre_original>'.

    Ejemplo:
        datos/cafe  →  datos_limpios/cafe
    """
    parent = input_root.parent
    name = input_root.name
    return parent / "datos_limpios" / name


def main() -> None:
    print("=" * 50)
    print("  Limpieza y Aumento de Datos — Café / Cacao")
    print("=" * 50)

    input_root = ask_input_path()
    output_root = build_output_root(input_root)

    print(f"\n  Entrada : {input_root}")
    print(f"  Salida  : {output_root}")

    confirm = input("\n¿Continuar? [s/N]: ").strip().lower()
    if confirm not in {"s", "si", "sí", "y", "yes"}:
        print("Operación cancelada.")
        sys.exit(0)

    processor = ImageProcessor(
        input_root=input_root,
        output_root=output_root,
    )
    processor.run()


if __name__ == "__main__":
    main()
