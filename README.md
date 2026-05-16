# Limpieza y Aumento de Datos — Café / Cacao

Procesa imágenes de enfermedades/hongos en café o cacao aplicando limpieza
y data augmentation, conservando la estructura de carpetas original.

---

## Requisitos del sistema

- Python 3.11+


---


```bash
# 1. Crear entorno virtual
python -m venv .venv

# 2. Activar el entorno
source .venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt
```

---

## Estructura del proyecto

```
project/
├── main.py           # Punto de entrada
├── processor.py      # Lógica de procesamiento e iteración
├── augmentations.py  # Todas las transformaciones (geométricas + color)
├── utils.py          # Carga, guardado, validación de imágenes
├── requirements.txt
└── README.md
```

---

## Estructura de entrada esperada

```
datos/
└── cafe/
    ├── hongoscafe1/
    │   ├── img1.jpg
    │   └── img2.jpg
    └── hongoscafe2/
        ├── img1.jpg
        └── img2.jpg
```

---

## Ejecución

```bash
# Con el entorno virtual activo:
python main.py
```

El programa pedirá la ruta del dataset:

```
Ingrese la ruta del dataset: datos/cafe
```

---

## Estructura de salida

```
datos_limpios/
└── cafe/
    ├── hongoscafe1/
    │   ├── img1_original.jpg
    │   ├── img1_rot90.jpg
    │   ├── img1_rot180.jpg
    │   ├── img1_rot270.jpg
    │   ├── img1_flipH.jpg
    │   ├── img1_flipV.jpg
    │   ├── img1_randRot.jpg
    │   ├── img1_crop.jpg
    │   ├── img1_zoom.jpg
    │   ├── img1_brightness.jpg
    │   ├── img1_contrast.jpg
    │   ├── img1_saturation.jpg
    │   ├── img1_hue.jpg
    │   ├── img1_noise.jpg
    │   └── img1_blur.jpg
    └── hongoscafe2/
        └── ...
```

Cada imagen original genera **15 imágenes** (1 original + 14 augmentations).

---

## Transformaciones aplicadas

| Sufijo       | Tipo            | Descripción                      |
|-------------|-----------------|----------------------------------|
| original    | —               | Imagen limpia original           |
| rot90       | Geométrica      | Rotación 90°                     |
| rot180      | Geométrica      | Rotación 180°                    |
| rot270      | Geométrica      | Rotación 270°                    |
| flipH       | Geométrica      | Espejo horizontal                |
| flipV       | Geométrica      | Espejo vertical                  |
| randRot     | Geométrica      | Rotación libre ±15°              |
| crop        | Geométrica      | Recorte aleatorio 85%            |
| zoom        | Geométrica      | Zoom aleatorio ±10%              |
| brightness  | Color / Luz     | Brillo ±20%                      |
| contrast    | Color / Luz     | Contraste ±15%                   |
| saturation  | Color / Luz     | Saturación ±20%                  |
| hue         | Color / Luz     | Tono ±10°                        |
| noise       | Color / Luz     | Ruido gaussiano leve             |
| blur        | Color / Luz     | Blur suave (fuera de foco)       |

---

## Extensibilidad

Para agregar una nueva augmentation:

1. Definir la función en `augmentations.py`.
2. Agregarla al diccionario `AUGMENTATION_PIPELINE` con su sufijo.

No es necesario modificar `processor.py` ni `main.py`.

---

## División train / val / test (próximamente)

El código tiene preparado el esqueleto comentado en `processor.py`
(`split_dataset`) para implementar la división del dataset en el futuro.

---

## Resumen al finalizar

```
==================================================
  RESUMEN FINAL
==================================================
  Carpetas procesadas :  2
  Imágenes originales :  80
  Imágenes generadas  :  1200
  Errores encontrados :  0
==================================================
```
