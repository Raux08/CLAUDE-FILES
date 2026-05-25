"""
Paso 1: Analizar el estado de las fotos originales.
Genera un reporte con diagnóstico de cada imagen.
"""
import os
import json
from pathlib import Path
from PIL import Image, ImageStat
import numpy as np

FOTOS_DIR = Path(__file__).parent.parent / "fotos_originales"
REPORTS_DIR = Path(__file__).parent.parent / "reports"
REPORTS_DIR.mkdir(exist_ok=True)


def analizar_imagen(ruta: Path) -> dict:
    try:
        img = Image.open(ruta)
        img_array = np.array(img.convert("RGB"))
        stat = ImageStat.Stat(img.convert("RGB"))

        # Detectar problemas
        brillo_medio = np.mean(img_array)
        contraste = np.std(img_array)
        nitidez = calcular_nitidez(img_array)

        problemas = []
        if brillo_medio < 60:
            problemas.append("subexpuesta (muy oscura)")
        elif brillo_medio > 200:
            problemas.append("sobreexpuesta (muy clara)")
        if contraste < 30:
            problemas.append("bajo contraste")
        if nitidez < 50:
            problemas.append("desenfocada o baja nitidez")
        if img.mode == "L":
            problemas.append("blanco y negro (puede colorizar)")

        return {
            "archivo": ruta.name,
            "modo": img.mode,
            "dimensiones": f"{img.width}x{img.height}",
            "formato": img.format or ruta.suffix.upper(),
            "brillo_medio": round(float(brillo_medio), 2),
            "contraste": round(float(contraste), 2),
            "nitidez_score": round(float(nitidez), 2),
            "problemas_detectados": problemas,
            "prioridad_restauracion": "ALTA" if len(problemas) >= 2 else ("MEDIA" if problemas else "BAJA"),
        }
    except Exception as e:
        return {"archivo": ruta.name, "error": str(e)}


def calcular_nitidez(img_array: np.ndarray) -> float:
    gray = np.mean(img_array, axis=2)
    laplacian = np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0]])
    from scipy.ndimage import convolve
    resultado = convolve(gray, laplacian)
    return float(np.var(resultado))


def main():
    extensiones = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".bmp", ".webp"}
    fotos = [f for f in FOTOS_DIR.iterdir() if f.suffix.lower() in extensiones]

    if not fotos:
        print(f"No se encontraron fotos en: {FOTOS_DIR}")
        print("Sube tus fotos a la carpeta 'fotos_originales/' y vuelve a ejecutar.")
        return

    print(f"Analizando {len(fotos)} fotos...\n")
    resultados = []

    for foto in sorted(fotos):
        r = analizar_imagen(foto)
        resultados.append(r)
        estado = " | ".join(r.get("problemas_detectados", ["OK"])) if "error" not in r else f"ERROR: {r['error']}"
        prioridad = r.get("prioridad_restauracion", "?")
        print(f"[{prioridad:5s}] {foto.name:40s} → {estado}")

    reporte = {
        "total_fotos": len(resultados),
        "alta_prioridad": sum(1 for r in resultados if r.get("prioridad_restauracion") == "ALTA"),
        "media_prioridad": sum(1 for r in resultados if r.get("prioridad_restauracion") == "MEDIA"),
        "baja_prioridad": sum(1 for r in resultados if r.get("prioridad_restauracion") == "BAJA"),
        "con_errores": sum(1 for r in resultados if "error" in r),
        "fotos": resultados,
    }

    reporte_path = REPORTS_DIR / "diagnostico.json"
    with open(reporte_path, "w", encoding="utf-8") as f:
        json.dump(reporte, f, ensure_ascii=False, indent=2)

    print(f"\nReporte guardado en: {reporte_path}")
    print(f"\nResumen: {reporte['alta_prioridad']} alta | {reporte['media_prioridad']} media | {reporte['baja_prioridad']} baja prioridad")


if __name__ == "__main__":
    main()
