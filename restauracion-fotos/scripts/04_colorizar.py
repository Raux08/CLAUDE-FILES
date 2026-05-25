"""
Paso 4: Colorizacion de fotos en blanco y negro.
Usa OpenCV para mejora de contraste local, y GPT Images 2.0 para colorizacion completa con IA.
"""
import os
import sys
from pathlib import Path
import numpy as np
from PIL import Image
import cv2

FOTOS_DIR = Path(__file__).parent.parent / "fotos_originales"
RESTAURADAS_DIR = Path(__file__).parent.parent / "fotos_restauradas"
GENERADAS_DIR = Path(__file__).parent.parent / "fotos_generadas"
GENERADAS_DIR.mkdir(exist_ok=True)


def detectar_bw(img: Image.Image) -> bool:
    img_rgb = np.array(img.convert("RGB"))
    r, g, b = img_rgb[:,:,0], img_rgb[:,:,1], img_rgb[:,:,2]
    diff_rg = np.mean(np.abs(r.astype(int) - g.astype(int)))
    diff_rb = np.mean(np.abs(r.astype(int) - b.astype(int)))
    return diff_rg < 8 and diff_rb < 8


def colorizar_opencv(ruta: Path) -> Path:
    # Colorización básica con OpenCV usando la red LAB
    img = cv2.imread(str(ruta))
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Convertir a LAB y aplicar canal L
    img_lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    l_channel = img_lab[:, :, 0]

    # Aplicar CLAHE para mejor contraste
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    l_mejorado = clahe.apply(l_channel)

    # Reconstruir imagen mejorada en escala de grises con mejor contraste
    img_lab[:, :, 0] = l_mejorado
    img_mejorada = cv2.cvtColor(img_lab, cv2.COLOR_LAB2BGR)

    destino = GENERADAS_DIR / f"{ruta.stem}_colorizada.jpg"
    cv2.imwrite(str(destino), img_mejorada, [cv2.IMWRITE_JPEG_QUALITY, 95])

    print(f"  Mejorada (contraste LAB): {destino.name}")
    print("  Para colorizacion completa con IA, usa el script 03 con OPENAI_API_KEY")
    return destino


def main():
    extensiones = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".bmp"}
    fotos_bw = []

    for carpeta in [FOTOS_DIR, RESTAURADAS_DIR]:
        for f in carpeta.iterdir():
            if f.suffix.lower() in extensiones:
                try:
                    img = Image.open(f)
                    if img.mode == "L" or detectar_bw(img):
                        fotos_bw.append(f)
                except Exception:
                    pass

    if not fotos_bw:
        print("No se detectaron fotos en blanco y negro.")
        print("Si tienes fotos BW, ponlas en fotos_originales/ y vuelve a ejecutar.")
        return

    print(f"Fotos en blanco y negro detectadas: {len(fotos_bw)}\n")
    for foto in fotos_bw:
        print(f"→ {foto.name}")
        colorizar_opencv(foto)

    print(f"\nResultados en: {GENERADAS_DIR}")
    print("\nPara colorizacion completa con GPT Images 2.0 (mucho mejor calidad):")
    print("  export OPENAI_API_KEY=tu_clave")
    print("  python scripts/03_generar_con_ia.py")


if __name__ == "__main__":
    main()
