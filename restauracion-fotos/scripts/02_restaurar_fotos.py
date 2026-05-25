"""
Paso 2: Restauración automática de fotos.
Aplica correcciones según diagnóstico: contraste, ruido, nitidez, escala.
"""
import os
from pathlib import Path
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
import json

FOTOS_DIR = Path(__file__).parent.parent / "fotos_originales"
RESTAURADAS_DIR = Path(__file__).parent.parent / "fotos_restauradas"
REPORTS_DIR = Path(__file__).parent.parent / "reports"
RESTAURADAS_DIR.mkdir(exist_ok=True)


def restaurar_imagen(ruta: Path, diagnostico: dict) -> Path:
    img = Image.open(ruta).convert("RGB")
    problemas = diagnostico.get("problemas_detectados", [])

    # 1. Corrección de exposición / brillo
    if "subexpuesta (muy oscura)" in problemas:
        enhancer = ImageEnhance.Brightness(img)
        img = enhancer.enhance(1.6)
    elif "sobreexpuesta (muy clara)" in problemas:
        enhancer = ImageEnhance.Brightness(img)
        img = enhancer.enhance(0.75)

    # 2. Corrección de contraste
    if "bajo contraste" in problemas:
        enhancer = ImageEnhance.Contrast(img)
        img = enhancer.enhance(1.8)
        enhancer = ImageEnhance.Color(img)
        img = enhancer.enhance(1.3)

    # 3. Mejora de nitidez
    if "desenfocada o baja nitidez" in problemas:
        img = img.filter(ImageFilter.UnsharpMask(radius=2, percent=150, threshold=3))
    else:
        # Suavizado ligero para reducir ruido
        img = img.filter(ImageFilter.UnsharpMask(radius=1, percent=80, threshold=3))

    # 4. Upscaling con alta calidad si la imagen es pequeña
    w, h = img.size
    if w < 800 or h < 800:
        factor = max(800 / w, 800 / h)
        nuevo_w = int(w * factor)
        nuevo_h = int(h * factor)
        img = img.resize((nuevo_w, nuevo_h), Image.LANCZOS)
        print(f"  Escalada: {w}x{h} → {nuevo_w}x{nuevo_h}")

    # Guardar resultado
    destino = RESTAURADAS_DIR / f"{ruta.stem}_restaurada.jpg"
    img.save(destino, "JPEG", quality=95, optimize=True)
    return destino


def main():
    diagnostico_path = REPORTS_DIR / "diagnostico.json"
    if not diagnostico_path.exists():
        print("Ejecuta primero: python scripts/01_analizar_fotos.py")
        return

    with open(diagnostico_path, encoding="utf-8") as f:
        reporte = json.load(f)

    fotos_info = {r["archivo"]: r for r in reporte["fotos"] if "error" not in r}
    extensiones = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".bmp", ".webp"}
    fotos = [f for f in FOTOS_DIR.iterdir() if f.suffix.lower() in extensiones]

    if not fotos:
        print("No hay fotos en fotos_originales/")
        return

    print(f"Restaurando {len(fotos)} fotos...\n")
    for foto in sorted(fotos):
        diagnostico = fotos_info.get(foto.name, {})
        prioridad = diagnostico.get("prioridad_restauracion", "?")
        problemas = diagnostico.get("problemas_detectados", [])
        print(f"[{prioridad:5s}] {foto.name}")
        if problemas:
            print(f"         Aplicando correcciones: {', '.join(problemas)}")
        try:
            destino = restaurar_imagen(foto, diagnostico)
            print(f"         → Guardada: {destino.name}")
        except Exception as e:
            print(f"         ERROR: {e}")

    print(f"\nFotos restauradas en: {RESTAURADAS_DIR}")


if __name__ == "__main__":
    main()
