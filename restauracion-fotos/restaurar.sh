#!/bin/bash
# Script principal: ejecuta todo el pipeline de restauración
set -e

echo "=================================="
echo "  RESTAURACION FOTOS FAMILIARES"
echo "=================================="
echo ""

# Verificar entorno virtual
if [ ! -d "venv" ]; then
    echo "[1/5] Creando entorno virtual..."
    python3 -m venv venv
fi

source venv/bin/activate

echo "[2/5] Instalando dependencias..."
pip install -q -r requirements.txt

echo ""
echo "[3/5] Analizando fotos originales..."
python scripts/01_analizar_fotos.py

echo ""
echo "[4/5] Restaurando fotos..."
python scripts/02_restaurar_fotos.py

echo ""
echo "[5/5] Generando reporte visual..."
python scripts/05_reporte_final.py

echo ""
echo "COMPLETADO. Abre reports/reporte_visual.html para ver resultados."
echo ""

if [ -n "$OPENAI_API_KEY" ]; then
    echo "OPENAI_API_KEY detectada. Ejecutando mejora con GPT Images 2.0..."
    python scripts/03_generar_con_ia.py
else
    echo "Para mejora con IA: export OPENAI_API_KEY=tu_clave && bash restaurar.sh"
fi
