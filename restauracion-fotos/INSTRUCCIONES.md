# Restauracion Fotos Familiares

Repositorio para restauracion y mejora de fotos familiares con IA.

## Estructura

```
restauracion-fotos/
├── fotos_originales/     ← PON TUS FOTOS AQUI
├── fotos_restauradas/    ← Resultado del pipeline basico
├── fotos_generadas/      ← Resultado con IA (FLUX)
├── reports/              ← Diagnostico y reporte visual HTML
├── scripts/
│   ├── 01_analizar_fotos.py      Diagnostica problemas
│   ├── 02_restaurar_fotos.py     Corrige brillo, contraste, nitidez
│   ├── 03_generar_con_ia.py      Mejora con FLUX AI
│   ├── 04_colorizar.py           Coloriza fotos BW
│   └── 05_reporte_final.py       Genera HTML con antes/despues
└── restaurar.sh          Ejecuta todo el pipeline
```

## Uso rapido

### Desde cualquier computadora:

```bash
# 1. Clonar el repositorio
git clone https://github.com/raux08/claude-files.git
cd claude-files/restauracion-fotos

# 2. Copiar tus fotos
cp ~/Desktop/FOTOS\ FAMILIARES/* fotos_originales/

# 3. Ejecutar pipeline completo
bash restaurar.sh
```

### Pasos individuales:

```bash
source venv/bin/activate
python scripts/01_analizar_fotos.py   # Ver diagnostico
python scripts/02_restaurar_fotos.py  # Restaurar
python scripts/04_colorizar.py        # Colorizar BW
python scripts/05_reporte_final.py    # Ver reporte HTML
```

### Con mejora por IA (requiere clave BFL):

```bash
export BFL_API_KEY=tu_clave_aqui
python scripts/03_generar_con_ia.py
```

## Guardar progreso

```bash
git add fotos_restauradas/ fotos_generadas/ reports/
git commit -m "Fotos restauradas - sesion $(date +%Y-%m-%d)"
git push
```

## Nota sobre GPT-2

GPT-2 es un modelo de texto, no de imagenes. Para restauracion y generacion
de fotos este proyecto usa:
- **FLUX (BFL)**: Generacion y mejora de imagenes de alta calidad
- **OpenCV + Pillow**: Restauracion clasica (contraste, nitidez, color)
- **scikit-image**: Analisis y procesamiento avanzado

Si necesitas generacion de texto para metadata o descripciones de las fotos,
se puede integrar la API de Claude o GPT.
