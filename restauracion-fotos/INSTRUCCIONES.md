# Restauracion Fotos Familiares

Repositorio para restauracion y mejora de fotos familiares con GPT Images 2.0.

## Estructura

```
restauracion-fotos/
├── fotos_originales/     ← PON TUS FOTOS AQUI
├── fotos_restauradas/    ← Resultado del pipeline basico
├── fotos_generadas/      ← Resultado con GPT Images 2.0
├── reports/              ← Diagnostico y reporte visual HTML
├── scripts/
│   ├── 01_analizar_fotos.py      Diagnostica problemas
│   ├── 02_restaurar_fotos.py     Corrige brillo, contraste, nitidez
│   ├── 03_generar_con_ia.py      Mejora con GPT Images 2.0
│   ├── 04_colorizar.py           Coloriza fotos BW
│   └── 05_reporte_final.py       Genera HTML con antes/despues
└── restaurar.sh          Ejecuta todo el pipeline
```

## Uso rapido

### Desde cualquier computadora:

```bash
# 1. Clonar el repositorio
git clone https://github.com/Raux08/CLAUDE-FILES.git
cd CLAUDE-FILES/restauracion-fotos

# 2. Copiar tus fotos desde el escritorio
cp ~/Desktop/FOTOS\ FAMILIARES/* fotos_originales/

# 3. Configurar clave OpenAI (para GPT Images 2.0)
export OPENAI_API_KEY=tu_clave_aqui

# 4. Ejecutar pipeline completo
bash restaurar.sh
```

### Pasos individuales:

```bash
source venv/bin/activate
python scripts/01_analizar_fotos.py   # Ver diagnostico
python scripts/02_restaurar_fotos.py  # Restaurar basico
python scripts/04_colorizar.py        # Colorizar BW
python scripts/03_generar_con_ia.py   # Mejorar con GPT Images 2.0
python scripts/05_reporte_final.py    # Ver reporte HTML
```

### Clave de OpenAI:

```bash
export OPENAI_API_KEY=tu_clave_aqui
python scripts/03_generar_con_ia.py
```

Obtén tu clave en: https://platform.openai.com/api-keys

## Guardar progreso en cualquier computadora

```bash
git add fotos_restauradas/ fotos_generadas/ reports/
git commit -m "Fotos restauradas - sesion $(date +%Y-%m-%d)"
git push
```

## Modelos de IA usados

- **GPT Images 2.0 (`gpt-image-1`)**: Edicion y mejora de imagenes con IA de OpenAI
- **OpenCV + Pillow**: Restauracion clasica (contraste, nitidez, color)
- **scikit-image**: Analisis y diagnostico de problemas fotograficos
