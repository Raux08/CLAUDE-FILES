# App de senderistas — Plan de exploración

Plan de 4 semanas para decidir si vale la pena construir una app de senderismo
para la comunidad en Panamá, partiendo del documento **«Ideas app»** (18 ideas)
en Google Drive.

- **Alcance:** proyecto personal / de comunidad
- **Mercado:** Panamá
- **Recursos:** un builder + Claude Code
- **Documento visual:** [`plan-exploracion.html`](./plan-exploracion.html)

## Diagnóstico

Las 18 ideas del documento no son features de una app: son ocho productos
distintos. El trabajo es elegir uno.

| Grupo | Ideas | Veredicto |
|---|---|---|
| Ficha y descubrimiento de senderos | 2, 11, 14, 15, 16, 18 | **Ahora** |
| Coordinación de quedadas | 13, 17 | **Ahora** |
| Preparación y carga | 6 | Después |
| Tracking y wearables | 1, 5, 8 | Después |
| Gamificación y mascota | 3, 4, 7 | Después |
| Directorio de guías | 10 | Después |
| Récords de velocidad | 9 | No |
| Botón de SOS | 12 | No así |

## La apuesta

La competencia no es AllTrails, es el grupo de WhatsApp. La rebanada v1 son
15–20 senderos con ficha impecable más la forma más fácil de armar una salida
sobre uno de ellos, compartible como link que abre sin instalar nada.

## Las cinco preguntas a responder

1. ¿La gente ya resuelve esto suficientemente bien en WhatsApp?
2. ¿Qué tan malo es de verdad el dato de senderos panameños hoy?
3. ¿Alguien que no sea el autor va a crear una quedada?
4. ¿La ficha se lee antes de salir?
5. ¿Quién actualiza el dato cuando el mundo cambia?

## Las cuatro semanas

| | Fase | Sale con |
|---|---|---|
| S0 | Recortar | Una frase, 15 senderos, lista de exclusiones |
| S1 | Realidad de campo (sin código) | Número de cobertura de datos, 8 conversaciones, fricciones |
| S2 | La rebanada delgada | Algo desplegado en una URL real |
| S3 | En manos reales | 3 quedadas ejecutadas |
| S4 | Decidir | Una decisión escrita y fechada |

## Stack propuesto

Next.js + TypeScript en Vercel · Supabase (Postgres + PostGIS + Storage) ·
MapLibre GL con tiles de OpenFreeMap o Protomaps · OpenStreetMap vía Overpass
(ODbL, requiere atribución) · Expo más adelante, solo si hace falta tracking
en segundo plano.

## Advertencias de seguridad

Tres ideas del documento pueden causar daño real y están desaconsejadas tal
como están escritas: el botón de SOS (no hay cobertura celular en la mayoría
de senderos; un SOS que falla en silencio es peor que ninguno), el ranking de
tiempos más rápidos (incentiva imprudencia en terreno técnico) y el directorio
de guías (listar a alguien es avalarlo). El documento visual propone una
alternativa concreta para cada una.
