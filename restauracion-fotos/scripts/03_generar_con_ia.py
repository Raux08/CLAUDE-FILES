"""
Paso 3: Generacion / mejora de fotos con GPT Images 2.0 (gpt-image-1).
Usa las fotos restauradas como referencia para generar versiones mejoradas.
Requiere: OPENAI_API_KEY en variable de entorno.
"""
import os
import base64
from pathlib import Path
from openai import OpenAI

RESTAURADAS_DIR = Path(__file__).parent.parent / "fotos_restauradas"
GENERADAS_DIR = Path(__file__).parent.parent / "fotos_generadas"
GENERADAS_DIR.mkdir(exist_ok=True)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")


def imagen_a_base64(ruta: Path) -> str:
    with open(ruta, "rb") as f:
        return base64.b64encode(f.read()).decode()


def editar_con_gpt_images(foto: Path, nombre_salida: str) -> Path | None:
    """Usa gpt-image-1 con la foto como referencia para restaurar/mejorar."""
    client = OpenAI(api_key=OPENAI_API_KEY)

    prompt = (
        "Restore and enhance this family photograph: fix exposure, improve contrast, "
        "sharpen facial details, correct color balance, remove scratches, fading and noise. "
        "Preserve the original composition and people exactly. "
        "Output: high-quality, natural, timeless portrait."
    )

    print(f"  Enviando a GPT Images 2.0 (gpt-image-1)...")
    with open(foto, "rb") as img_file:
        response = client.images.edit(
            model="gpt-image-1",
            image=img_file,
            prompt=prompt,
            size="1024x1024",
            quality="high",
        )

    # Decodificar imagen resultado (base64)
    imagen_b64 = response.data[0].b64_json
    imagen_bytes = base64.b64decode(imagen_b64)

    destino = GENERADAS_DIR / f"{nombre_salida}_gpt.png"
    with open(destino, "wb") as f:
        f.write(imagen_bytes)

    print(f"  Guardada: {destino.name}")
    return destino


def generar_con_gpt_images(prompt_extra: str, nombre_salida: str) -> Path | None:
    """Genera imagen nueva con gpt-image-1 sin referencia."""
    client = OpenAI(api_key=OPENAI_API_KEY)

    prompt = (
        "High quality restored family photograph, natural skin tones, "
        "sharp details, professional portrait photography, warm lighting, "
        f"clear faces, timeless style. {prompt_extra}"
    )

    print(f"  Generando con GPT Images 2.0...")
    response = client.images.generate(
        model="gpt-image-1",
        prompt=prompt,
        size="1024x1024",
        quality="high",
        n=1,
    )

    imagen_b64 = response.data[0].b64_json
    imagen_bytes = base64.b64decode(imagen_b64)

    destino = GENERADAS_DIR / f"{nombre_salida}_gpt_gen.png"
    with open(destino, "wb") as f:
        f.write(imagen_bytes)

    print(f"  Guardada: {destino.name}")
    return destino


def main():
    if not OPENAI_API_KEY:
        print("ERROR: Configura OPENAI_API_KEY=tu_clave en variables de entorno")
        print("Obtén tu clave en: https://platform.openai.com/api-keys")
        return

    fotos = sorted(RESTAURADAS_DIR.glob("*_restaurada.jpg"))

    if not fotos:
        print("No hay fotos en fotos_restauradas/. Ejecuta primero el script 02.")
        return

    print(f"Mejorando {len(fotos)} fotos con GPT Images 2.0 (gpt-image-1)...\n")

    for foto in fotos:
        nombre = foto.stem.replace("_restaurada", "")
        print(f"\n→ {foto.name}")
        try:
            editar_con_gpt_images(foto, nombre)
        except Exception as e:
            print(f"  Error con edicion, intentando generacion: {e}")
            try:
                generar_con_gpt_images("vintage family portrait", nombre)
            except Exception as e2:
                print(f"  Error generacion: {e2}")

    print(f"\nFotos generadas en: {GENERADAS_DIR}")


if __name__ == "__main__":
    main()
