# App de senderistas — Arquitectura de plataforma

Cómo unificar las 18 ideas del documento **«Ideas app»** (Google Drive) en una
sola plataforma para senderistas en Panamá, sin reescribir el núcleo a medida
que se agregan.

- **Ambición:** una sola plataforma que haga comunidad y sea el referente
- **Mercado:** Panamá
- **Recursos:** un builder + Claude Code
- **Documento visual:** [`arquitectura-plataforma.html`](./arquitectura-plataforma.html)

## La tesis

Las 18 ideas no son ocho productos: son una sola cosa vista en cuatro momentos
—antes de caminar, durante, al terminar, y lo que se acumula—. Lo que las une
es un objeto que ninguna app grande modela: **la salida en grupo**.

AllTrails modela `Sendero` + `Actividad(usuario)`. Strava modela
`Actividad(usuario)` + `Segmento`. Ambos tratan la caminata como algo que le
pasa a *una* persona, y por eso no pueden agregarle comunidad encima: no cabe
en su modelo de datos.

El ciclo: **Sendero → Salida → Registro → Progreso → Sendero**, más un arco de
retorno donde *el registro corrige la ficha*.

## Las 18 ideas, colocadas

| Entidad | Ideas |
|---|---|
| **Sendero** — el lugar curado | 2, 11, 14, 15, 16, 18 |
| **Salida** — el evento, el eje | 6, 10, 12, 13, 17 |
| **Registro** — lo que pasó | 1, 5, 8, 9 |
| **Progreso** — derivado | 3, 4, 7 |
| **Persona y grupo** | 1, 17 |

Cinco tablas absorben dieciocho ideas: la señal de que sí es un solo producto.

## Siete decisiones de base

1. **La salida es el objeto central**, no el sendero ni la actividad
2. **La ficha se versiona por campo**, con autor y fecha
3. **Todo el progreso es derivado**, nunca escrito
4. **Un API, dos clientes**, monorepo desde el primer commit
5. **Todo objeto tiene URL pública compartible**
6. **El registro se escribe offline primero**
7. **Cada capa se enciende con una bandera**

## Capas

| Capa | Contenido | Ideas |
|---|---|---|
| 0 · Núcleo | Sendero, salida, registro, persona | 2, 11, 14, 15, 16, 17, 18 |
| 1 · Social | Chat, fotos, grupos, reportes | 13, 17 |
| 2 · Progreso | Stats, badges, mascota, rankings | 1, 3, 4, 5, 7, 9 |
| 3 · Campo | GPS, reloj, offline, plan en tierra | 1, 5, 8, 12 |
| 4 · Servicios | Guías, calculadora de carga | 6, 10 |

## Secuencia

A 8–10 h/semana, unos 7–8 meses hasta las 18 ideas.

| Fase | Duración | Ideas vivas |
|---|---|---|
| 0 · El esqueleto | 2–3 sem | 0% — pero todas posibles |
| 1 · El ciclo mínimo completo | 5–6 sem | 39% (7/18) |
| 2 · Capa social | 3–4 sem | 44% (8/18) |
| 3 · Capa de progreso | 5–6 sem | 78% (14/18) |
| 4 · Capa de campo | 7–8 sem | 89% (16/18) |
| 5 · Capa de servicios | 3–4 sem | 100% (18/18) |

## Las dos ideas que cambian de forma

Ninguna se descarta; las dos entran completas al modelo con otra forma.

- **Idea 12 (SOS) → plan en tierra.** No hay señal celular en la mayoría de
  senderos panameños. Un SOS que falla en silencio es peor que ninguno. En su
  lugar, un `plan_en_tierra` colgado de la salida: ruta, hora de retorno y
  contacto; si nadie marca «volvimos», se avisa. Funciona sin cobertura.
- **Idea 9 (récords) → rankings elegibles.** El ranking de velocidad incentiva
  imprudencia en terreno técnico con rescate limitado; sigue sin recomendarse.
  Arquitectónicamente entra como derivación pura,
  `ranking(métrica, ámbito, periodo)`, y la métrica de velocidad es una fila de
  configuración que se puede encender o no.

## El foso

No son las features: es el bucle de datos vivos. Cada salida genera un
registro, cada registro corrige la ficha, y la ficha corregida mejora la
siguiente salida. La información se mantiene sola porque la mantiene quien
camina.
