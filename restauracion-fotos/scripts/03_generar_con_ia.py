"""
Paso 3: Generación / mejora de fotos con IA (FLUX via API BFL).
Usa las fotos restauradas como referencia para generar versiones mejoradas o colorizar.
Requiere: BFL_API_KEY en variable de entorno.
"""
import os
import sys
import json
import time
import base64
import requests
from pathlib import Path

RESTAURADAS_DIR = Path(__file__).parent.parent / "fotos_restauradas"
GENERADAS_DIR = Path(__file__).parent.parent / "fotos_generadas"
GENERADAS_DIR.mkdir(exist_ok=True)

BFL_API_KEY = os.getenv("BFL_API_KEY", "")
BFL_API_URL = "https://api.bfl.ml/v1"


def imagen_a_base64(ruta: Path) -> str:
    with open(ruta, "rb") as f:
        return base64.b64encode(f.read()).decode()


def generar_con_flux(prompt: str, imagen_referencia: Path = None, nombre_salida: str = "generada") -> Path | None:
    if not BFL_API_KEY:
        print("ERROR: Configura BFL_API_KEY=tu_clave en variables de entorno")
        print("Obtén tu clave en: https://api.bfl.ml")
        return None

    headers = {"x-key": BFL_API_KEY, "Content-Type": "application/json"}
    payload = {
        "prompt": prompt,
        "width": 1024,
        "height": 1024,
        "num_inference_steps": 28,
        "guidance": 3.5,
    }

    if imagen_referencia and imagen_referencia.exists():
        payload["image_prompt"] = imagen_a_base64(imagen_referencia)
        payload["image_prompt_strength"] = 0.3
        endpoint = f"{BFL_API_URL}/flux-pro-1.1"
    else:
        endpoint = f"{BFL_API_URL}/flux-pro-1.1"

    print(f"  Enviando a FLUX: {prompt[:60]}...")
    response = requests.post(endpoint, json=payload, headers=headers)

    if response.status_code != 200:
        print(f"  Error API: {response.status_code} - {response.text}")
        return None

    data = response.json()
    request_id = data.get("id")
    if not request_id:
        print(f"  Sin ID de tarea: {data}")
        return None

    # Esperar resultado
    for _ in range(30):
        time.sleep(3)
        poll = requests.get(f"{BFL_API_URL}/get_result?id={request_id}", headers=headers)
        result = poll.json()
        status = result.get("status", "")
        if status == "Ready":
            image_url = result["result"]["sample"]
            img_data = requests.get(image_url).content
            destino = GENERADAS_DIR / f"{nombre_salida}.jpg"
            with open(destino, "wb") as f:
                f.write(img_data)
            print(f"  Guardada: {destino}")
            return destino
        elif status in ("Error", "Content Moderated"):
            print(f"  Fallo: {status}")
            return None

    print("  Timeout esperando resultado")
    return None


def main():
    fotos = sorted(RESTAURADAS_DIR.glob("*_restaurada.jpg"))

    if not fotos:
        print("No hay fotos en fotos_restauradas/. Ejecuta primero el script 02.")
        return

    print(f"Generando versiones mejoradas con IA para {len(fotos)} fotos...\n")

    for foto in fotos:
        nombre = foto.stem.replace("_restaurada", "")
        print(f"\n→ {foto.name}")

        # Prompt para mejorar foto familiar vintage
        prompt = (
            "High quality family photograph, restored and enhanced, "
            "natural skin tones, sharp details, professional photography, "
            "warm lighting, clear faces, timeless portrait style"
        )

        generar_con_flux(prompt, foto, f"{nombre}_ia")

    print(f"\nFotos generadas en: {GENERADAS_DIR}")


if __name__ == "__main__":
    main()
