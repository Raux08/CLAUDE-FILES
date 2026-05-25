"""
Paso 5: Genera reporte HTML visual con antes/después de cada foto.
"""
import json
from pathlib import Path
from datetime import datetime
import base64

BASE_DIR = Path(__file__).parent.parent
REPORTS_DIR = BASE_DIR / "reports"
REPORTS_DIR.mkdir(exist_ok=True)


def imagen_a_data_url(ruta: Path) -> str:
    if not ruta.exists():
        return ""
    with open(ruta, "rb") as f:
        datos = base64.b64encode(f.read()).decode()
    ext = ruta.suffix.lower().strip(".")
    mime = "jpeg" if ext in ("jpg", "jpeg") else ext
    return f"data:image/{mime};base64,{datos}"


def main():
    fotos_orig = sorted((BASE_DIR / "fotos_originales").glob("*"))
    fotos_orig = [f for f in fotos_orig if f.suffix.lower() in {".jpg",".jpeg",".png",".tif",".tiff",".bmp"}]

    filas = []
    for orig in fotos_orig:
        restaurada = BASE_DIR / "fotos_restauradas" / f"{orig.stem}_restaurada.jpg"
        generada = BASE_DIR / "fotos_generadas" / f"{orig.stem}_ia.jpg"
        colorizada = BASE_DIR / "fotos_generadas" / f"{orig.stem}_colorizada.jpg"

        fila = f"""
        <tr>
            <td><b>{orig.name}</b></td>
            <td>{"<img src='" + imagen_a_data_url(orig) + "' style='max-width:250px'>" if imagen_a_data_url(orig) else "—"}</td>
            <td>{"<img src='" + imagen_a_data_url(restaurada) + "' style='max-width:250px'>" if imagen_a_data_url(restaurada) else "Pendiente"}</td>
            <td>{"<img src='" + imagen_a_data_url(generada or colorizada) + "' style='max-width:250px'>" if imagen_a_data_url(generada) or imagen_a_data_url(colorizada) else "Pendiente"}</td>
        </tr>"""
        filas.append(fila)

    html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Restauración Fotos Familiares</title>
<style>
  body {{ font-family: Arial, sans-serif; background: #1a1a2e; color: #eee; padding: 20px; }}
  h1 {{ color: #e94560; }}
  table {{ border-collapse: collapse; width: 100%; }}
  th {{ background: #16213e; color: #e94560; padding: 10px; }}
  td {{ border: 1px solid #333; padding: 10px; vertical-align: top; text-align: center; }}
  tr:hover td {{ background: #16213e; }}
  img {{ border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.5); }}
</style>
</head>
<body>
<h1>Restauracion Fotos Familiares</h1>
<p>Generado: {datetime.now().strftime("%Y-%m-%d %H:%M")}</p>
<table>
  <tr><th>Archivo</th><th>Original</th><th>Restaurada</th><th>IA Generada</th></tr>
  {"".join(filas) if filas else "<tr><td colspan='4'>Sube fotos a fotos_originales/ y ejecuta los scripts</td></tr>"}
</table>
</body>
</html>"""

    salida = REPORTS_DIR / "reporte_visual.html"
    with open(salida, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Reporte HTML generado: {salida}")
    print("Abre el archivo en tu navegador para ver el resultado.")


if __name__ == "__main__":
    main()
