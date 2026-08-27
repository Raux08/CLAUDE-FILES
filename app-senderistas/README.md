# App de senderistas — Panamá

Plataforma de senderismo que unifica las 18 ideas del documento **«Ideas app»**
(Google Drive) en un solo producto, con la **salida en grupo** como objeto
central.

| Documento | Qué es |
|---|---|
| [`prd.html`](./prd.html) | **PRD v1.0** — investigación, decisión de mapas, fases y criterios de aceptación |
| [`arquitectura-plataforma.html`](./arquitectura-plataforma.html) | La tesis de arquitectura y por qué la salida va al centro |
| [`esquema/001_esquema_inicial.sql`](./esquema/001_esquema_inicial.sql) | Esquema completo de fase 0 — Postgres + PostGIS |

- **Ambición:** una sola plataforma que haga comunidad y sea el referente
- **Mercado:** Panamá · **Recursos:** un builder + Claude Code
- **Plazo:** 6 fases, ~7–8 meses a 8–10 h/semana

## La tesis

AllTrails modela `Sendero` + `Actividad(usuario)`. Strava modela
`Actividad(usuario)` + `Segmento`. Ambos tratan la caminata como algo que le
pasa a *una* persona, y por eso no pueden agregarle comunidad encima.

Aquí el ciclo es **Sendero → Salida → Registro → Progreso → Sendero**, con un
arco de retorno donde *el registro corrige la ficha*. Cinco entidades absorben
las 18 ideas.

## Hallazgos de la investigación

1. **Google Maps no puede ser la base del catálogo.** Sus términos permiten
   cachear lat/lng por máximo 30 días; sólo `place_id` está exento. Además los
   SDK no permiten uso offline y la cartografía no trae curvas de nivel ni
   clasificación de terreno.
2. **Resolución DM-0173-2026** (G.O. 4-may-2026): descargo de responsabilidad
   obligatorio antes de iniciar actividad en áreas protegidas; prohibidos
   plásticos de un solo uso, alcohol, drones sin licencia y **mascotas** salvo
   animales de apoyo certificados.
3. **MiAmbiente cobra y reserva en línea.** B/. 5.00 nacionales y residentes
   mayores de 12; B/. 2.00 jubilados y tercera edad.
4. **Dos competidores locales** que no estaban en el análisis: Pateperro y
   Caminando Panamá. Ninguno coordina salidas en grupo.

## La decisión de mapas: dos capas

| | Capa A — Llegar | Capa B — Caminar |
|---|---|---|
| Tecnología | Enlaces profundos a Google Maps y Waze | MapLibre GL + OpenFreeMap / Protomaps |
| Datos | Coordenada propia + `place_id` | OSM vía Overpass (ODbL) + GPX propios |
| Costo | Cero — no consume API | Cero — sin medidor |
| Offline | No hace falta, hay señal | Sí, es la condición del sendero |

Lo único que cruza de A hacia B es el `place_id`, exento del límite de 30 días.
No se mezclan en una misma vista: los términos de Google prohíben mostrar su
contenido sobre un mapa que no sea de Google.

## Fases

| Fase | Duración | Ideas vivas |
|---|---|---|
| 0 · El esqueleto | 2–3 sem | 0% — pero todas posibles |
| 1 · El ciclo mínimo completo | 5–6 sem | 39% (7/18) |
| 2 · Capa social | 3–4 sem | 44% (8/18) |
| 3 · Capa de progreso | 5–6 sem | 78% (14/18) |
| 4 · Capa de campo | 7–8 sem | 89% (16/18) |
| 5 · Capa de servicios | 3–4 sem | 100% (18/18) |

## Decisiones de arquitectura

1. La salida es el objeto central, no el sendero ni la actividad
2. La ficha se versiona por campo, con autor y fecha
3. Todo el progreso es derivado, nunca escrito
4. Un API, dos clientes, monorepo desde el primer commit
5. Todo objeto tiene URL pública compartible
6. El registro se escribe offline primero
7. Cada capa se enciende con una bandera

El esquema hace cumplir la número 1 y la restricción de Google a nivel de base
de datos: el tipo `origen_geo` no incluye Google, y `sendero_geometria` exige
atribución cuando el origen es OpenStreetMap.

## Estado de los datos de senderos

El PRD lista 15 senderos semilla. Sólo Cerro Ancón y Camino de Cruces tienen
cifras de fuente publicada; el resto está marcado **por verificar** y requiere
trabajo de campo antes de publicarse. Para el Sendero Los Quetzales la
investigación encontró tres distancias distintas según la fuente — que es
precisamente la evidencia de que el dato panameño está fragmentado.
