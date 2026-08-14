# Proyecto — Celebra Star5 (Cumpleaños y Quinquenios · Mailchimp)

> Sistema de piezas de felicitación 1-a-1 para colaboradores de **Star5**.
> Equipo: Gestión Humana / Cultura. Herramienta de envío: **Mailchimp**.
> Hermano del proyecto **Boletín Star5** — comparte marca y reglas email-safe, no comparte layout.
> Última actualización: **2026-08-14**.

---

## 1. Resumen

Dos plantillas HTML email-safe que se montan **una sola vez** en Mailchimp y después se
disparan solas por fecha. No hay trabajo mensual de armado como en el boletín.

| Variante | Archivo | Trigger | Fondo del hero |
|---|---|---|---|
| **C-BDAY** — Cumpleaños | `celebra-cumpleanos.html` | Cumpleaños del contacto (nativo Mailchimp) | Color del mes (rueda de 5) |
| **C-QUINQ** — Quinquenio | `celebra-quinquenio.html` | Aniversario de fecha de ingreso | Negro `#040000` + badge PNG |

**Decisiones de partida (aprobadas):** envío **1-a-1 al colaborador** (copy en segunda
persona) · **sin foto del colaborador** (la tipografía es el hero) · el quinquenio usa los
**badges PNG propios de Star5**, no una medalla tipográfica.

---

## 2. Por qué no es "otro boletín"

| | Boletín | Celebra |
|---|---|---|
| Intención | Lectura / informar | Golpe emocional |
| Tiempo de lectura | 2–4 min | 3–8 segundos |
| Secciones | 7 bloques + agenda | 1 hero + 1 mensaje + firma |
| Protagonista | La noticia | **El nombre de la persona** |
| Franja arcoíris | Remate (6px / 4px) | **Elemento protagónico (XL, 24px)** |
| Frecuencia | Mensual, armado a mano | Automático por fecha |

La jugada de diseño que separa las dos familias: **la franja arcoíris crece a 24px y se
convierte en el gesto de celebración**, funcionando como transición entre el header blanco
y el hero de color. Es reconociblemente Star5 sin repetir la arquitectura del boletín.

---

## 3. Bloques nuevos que entran al sistema

Nomenclatura consistente con `SISTEMA-LAYOUTS.md`. Son reutilizables en el boletín.

| Código | Qué es | Dónde vive |
|---|---|---|
| `P-NOMBRE` | Nombre a gran escala, Georgia 900 44px (34px en móvil) | Hero de ambas piezas |
| `P-BADGE` | Insignia PNG centrada, `height:auto`, nunca recortada | Hero quinquenio |
| `P-DATO` | Par etiqueta/valor en 2 columnas, apilable | Quinquenio (opcional) |
| `P-FIRMA` | Tarjeta gris con acento de color a la izquierda (4px) | Cierre de ambas |
| `L-SOLO` | Layout de pieza única centrada, sin columnas | Toda la familia |
| **Franja XL** | La franja arcoíris a 24px (18px en móvil) | Transición header → hero |

---

## 4. Arquitectura de la pieza

Ambas plantillas comparten todo menos el hero — eso es lo que las hace **sistema** y no
dos diseños distintos.

```
Franja arcoíris 6px
Header blanco  ·  logo Star5 Connect centrado
Franja arcoíris XL 24px
HERO                                    <- unico bloque que cambia entre variantes
Datos (solo quinquenio, opcional)
Mensaje  ·  blanco
Firma  ·  tarjeta gris con acento
Antesala  ·  negro, frase de marca
Footer  ·  negro, logo + redes + legal
Franja arcoíris 4px
```

**Bloques `mc:edit`:** `hero`, `mensaje`, `firma`, `cierre` (y `datos` en quinquenio).
Todo editable en modo visual de Mailchimp, sin tocar código.

### Hero — Cumpleaños
Eyebrow → línea de entrada (Georgia 22px) → **NOMBRE** (Georgia 900 44px) → regla blanca
64×3px → línea de cierre (Arial 14px).

### Hero — Quinquenio
Eyebrow → **badge PNG 240px** → **NOMBRE** (Georgia 900 44px) → línea del hito (Georgia 20px).
Fondo negro fijo: el hito es institucional, no estacional, y no debe competir con la
rotación de color del cumpleaños.

---

## 5. Color del mes — tabla de swap (solo C-BDAY)

El cumpleaños toma el color del mes en que cae. Ciclo de 5 sobre 12 meses, mismo orden de
rueda que el boletín, así la pieza de cumple del mes **rima con el boletín de ese mes**.

| Mes | Color | HEX | Texto del hero |
|---|---|---|---|
| Ene · Jun · Nov | Morado | `#7C109A` | Blanco |
| Feb · Jul · Dic | Rosa | `#F04D98` | **Negro** |
| Mar · Ago | Rojo | `#E00034` | Blanco |
| Abr · Sep | Naranja | `#E98300` | **Negro** |
| May · Oct | Amarillo | `#FCD900` | **Negro** |

### Contraste medido (WCAG, texto sobre el color de fondo)

Medido, no estimado. Umbral AA = 4.5:1.

| Fondo | vs blanco | vs negro | Decisión |
|---|---|---|---|
| Morado `#7C109A` | **8.76:1** | 2.39:1 | Blanco |
| Rosa `#F04D98` | 3.38:1 ❌ | **6.19:1** | Negro |
| Rojo `#E00034` | **4.98:1** | 4.20:1 ❌ | Blanco |
| Naranja `#E98300` | 2.72:1 ❌ | **7.67:1** | Negro |
| Amarillo `#FCD900` | 1.39:1 ❌ | **14.99:1** | Negro |
| Negro `#040000` | **20.89:1** | — | Blanco |

> ⚠️ **Rosa y rojo son la trampa.** Se parecen en pantalla pero exigen texto opuesto:
> rosa pide negro, rojo pide blanco. Si se copian los valores de un mes a otro sin
> cambiar el color de texto, el rosa con blanco cae a 3.38:1 y reprueba AA.

### Cómo se hace el swap

En `celebra-cumpleanos.html`, el hero está marcado con `[C1]`. Se cambian:

1. `bgcolor` y `background-color` del `<td>` del hero → color del mes.
2. Los `color:` de los 4 textos del hero → blanco o negro según la tabla.
3. La regla de 64×3px → mismo color que el texto.
4. El acento de 4px del bloque **Firma** → mismo color del mes.

Son 4 puntos. Nada más se toca.

---

## 6. Badges de quinquenio — especificación de imagen

Los PNG los produce Star5 y se suben al CDN de Mailchimp. Para que entren limpio al slot:

| Requisito | Valor |
|---|---|
| Slot en desktop | **240px de ancho**, alto libre |
| Slot en móvil | 180px de ancho |
| Subir a | **720px de ancho** (3×, para retina) |
| Formato | PNG-24 con transparencia |
| Fondo de destino | **Negro `#040000`** — el badge debe leerse sobre negro |
| Proporción | Libre. El slot usa `height:auto` y **nunca recorta** |
| Nombres sugeridos | `badge-quinquenio-05.png`, `-10`, `-15`, `-20` |

**Regla de arte del sistema (heredada del boletín):** todo lo que lleva logo o texto va en
tamaño natural, `height:auto`. Solo las fotos se recortan con `object-fit`. Un badge es
arte, no foto — jamás se recorta.

> ⚠️ Si los badges están diseñados sobre fondo claro (tinta oscura, sin contorno), no se
> van a ver sobre el negro. En ese caso avísame y te entrego la variante de hero claro:
> fondo `#F4F4F4`, tipografía negra, acento de rueda — el resto de la pieza no cambia.

**Placeholder actual en el HTML:** `[URL-CDN-BADGE-05]`. Se reemplaza por la URL de
Mailchimp cuando estén subidos. Un archivo por hito (5 / 10 / 15 / 20) → 4 versiones de la
plantilla, o una sola plantilla donde GH cambia la imagen en el editor visual.

---

## 7. Campos de audiencia y merge tags

### Campos que deben existir en la audiencia de Mailchimp

| Campo | Tipo | Tag | Para qué |
|---|---|---|---|
| Nombre | Texto | `*|FNAME|*` | El hero. **Solo primer nombre** |
| Apellido | Texto | `*|LNAME|*` | Segmentación |
| Cumpleaños | Birthday (MM/DD) | `*|BIRTHDAY|*` | Trigger nativo de cumpleaños |
| Fecha de ingreso | Date (MM/DD/YYYY) | `*|HIREDATE|*` | Trigger de aniversario |
| Área | Texto | `*|AREA|*` | Bloque de datos (opcional) |

### Merge tags usados en las plantillas

`*|IF:FNAME|**|FNAME|**|ELSE:|*[Nombre]*|END:IF|*` · `*|CURRENT_YEAR|*` ·
`*|HTML:LIST_ADDRESS_HTML|*` · `*|UNSUB|*`

El `IF/ELSE` del nombre no es adorno: si un contacto no tiene `FNAME`, sin fallback el
hero queda **vacío** y la pieza se envía con un hueco de 44px. Con fallback, al menos sale
una palabra.

---

## 8. Automatización en Mailchimp

### Cumpleaños — 100% automático

1. **Customer Journeys → Create → trigger "Birthday"**.
2. Configurar: enviar **el mismo día**, a las **8:00 a.m.** hora Panamá.
3. Audiencia: todos los colaboradores activos.
4. Adjuntar la plantilla `C-BDAY`.

Se configura una vez y no se vuelve a tocar. Mailchimp lo dispara solo cada año.

> **Sobre el color del mes:** un solo Journey no puede cambiar de color según el mes.
> Dos opciones: (a) **una pieza fija** en un color de marca todo el año — más simple y
> perfectamente válido; (b) **5 Journeys** filtrados por mes de cumpleaños, cada uno con
> su color. Recomiendo arrancar con (a) y evaluar (b) después del primer trimestre.

### Quinquenios — automático con un ajuste anual

1. **Customer Journeys → trigger "Date based" → aniversario de `HIREDATE`**, mismo día.
2. Regla de segmento: **año de ingreso = año actual − N** (5, 10, 15 o 20).
3. Un Journey por hito → 4 Journeys, cada uno con su badge.

> ⚠️ **Limitación real:** Mailchimp no calcula "años cumplidos" por sí solo. El segmento
> por año de ingreso hay que **actualizarlo una vez al año** (5 minutos en enero: mover
> 2021→2022 en el journey de 5 años, y así). Es el único mantenimiento del sistema.
> La alternativa es un campo `ANIOS_HITO` que GH actualiza en la importación anual —
> mismo esfuerzo, distinto lugar.

---

## 9. Reglas de copy

| Elemento | Largo | Nota |
|---|---|---|
| Asunto | 30–45 caracteres | Que el nombre entre antes del corte en móvil |
| Preview text | 60–90 caracteres | No repetir el asunto |
| Eyebrow | 12–28 caracteres | Va en mayúsculas con `letter-spacing` |
| Línea de entrada | 15–30 caracteres | Ej. "Feliz cumpleaños," |
| Nombre | — | **Solo primer nombre.** A 44px entran ~11 caracteres antes de saltar a 2 líneas; la pieza aguanta el salto, pero un nombre corto se ve mucho mejor |
| Línea de cierre del hero | máx. 60 caracteres | Una sola frase |
| Apertura del mensaje | 90–120 caracteres | Georgia, la que da el tono |
| Párrafos | 200–280 caracteres c/u | Máximo 2. Si sobra, se recorta |
| Firma | 30–50 caracteres | + área que firma en mayúsculas |
| Frase de cierre | 60–100 caracteres | La quote de marca |

**Tono:** segunda persona, cálido pero no meloso. El cumpleaños celebra a la persona; el
quinquenio celebra lo que construyó. No mezclar los dos registros.

---

## 10. Reglas email-safe (heredadas, no romper)

1. XHTML 1.0 Transitional, layout 100% con `<table>`, CSS inline.
2. **100% ASCII** — acentos como entidades (`ó`=`&#243;`, `ñ`=`&#241;`, `¡`=`&#161;`, `—`=`&#8212;`).
3. **Sin rutas locales** — solo URLs de `mcusercontent.com`.
4. Ancho fijo 640px, responsive a ≤620px (`.px` baja a 24px, `.stack` apila).
5. Dark mode con clases `dm-*`. **El hero nunca se invierte** — su fondo es color de marca
   por diseño, igual que la regla de Finde y las tarjetas de Vida en el boletín.
6. Logos en par `logo-light` / `logo-dark`, el oscuro dentro de `<!--[if !mso]><!-->`.
7. Editar en Mailchimp en **modo visual**, nunca pegando pseudocódigo en el editor de código.

### Corrección de contraste aplicada

El texto legal del footer del boletín usa `#6B6B6B` sobre negro = **3.92:1**, por debajo de
AA. En estas piezas se subió a **`#8A8A8A` = 6.05:1**. Vale la pena replicarlo en el
boletín en el próximo ciclo.

---

## 11. QA antes de enviar

```bash
cd "Celebra Star5"

# 1. Cero caracteres no-ASCII (debe dar 0 en ambos):
LC_ALL=C grep -c '[^[:print:][:space:]]' celebra-cumpleanos.html
LC_ALL=C grep -c '[^[:print:][:space:]]' celebra-quinquenio.html

# 2. Cero rutas locales (debe dar 0):
grep -c 'email-assets' celebra-cumpleanos.html celebra-quinquenio.html

# 3. Cero placeholders de URL sin resolver (debe dar 0 antes de enviar):
grep -c '\[URL-CDN' celebra-cumpleanos.html celebra-quinquenio.html

# 4. Cero placeholders de copy sin resolver:
grep -o '\[[A-ZÁÉÍÓÚÑ][^]]*\]' celebra-cumpleanos.html

# 5. Bloques editables presentes:
grep -o 'mc:edit="[^"]*"' celebra-cumpleanos.html
```

- [ ] ASCII = 0 · rutas locales = 0 · `[URL-CDN...]` = 0 · placeholders de copy = 0
- [ ] Badges subidos al CDN en 720px, PNG-24, legibles sobre negro
- [ ] URLs de logos pegadas desde el proyecto del boletín (claro / oscuro / footer)
- [ ] Prueba de envío a una cuenta con `FNAME` corto y otra con `FNAME` largo
- [ ] Revisado en móvil y en modo oscuro
- [ ] Contraste del hero verificado contra la tabla §5

---

## 12. Placeholders a reemplazar

| Placeholder | Qué va | De dónde sale |
|---|---|---|
| `[URL-CDN-LOGO-CLARO]` | Logo Star5 Connect claro 173×49 | Boletín, imagen `b9105f27-…` |
| `[URL-CDN-LOGO-OSCURO]` | Logo oscuro 173×49 | Boletín, imagen `7f0cb00e-…` |
| `[URL-CDN-LOGO-FOOTER]` | Logo footer 134×38 | Boletín, imagen `7f0cb00e-…` |
| `[URL-CDN-BADGE-05]` | Badge del quinquenio 720px | Por subir (Raúl) |
| `[EYEBROW …]` y demás `[…]` | Copy | Por definir (Raúl) |

> Las URLs completas de los logos están en el repo del boletín — el doc maestro solo lista
> los IDs truncados (`b9105f27-…`), así que hay que copiarlas del HTML de junio.

---

## 13. Estado

| Pieza | Estado |
|---|---|
| Arquitectura y sistema de bloques | ✅ Definido |
| `celebra-cumpleanos.html` | 🟡 Plantilla lista, con placeholders |
| `celebra-quinquenio.html` | 🟡 Plantilla lista, con placeholders |
| Badges PNG | ⬜ Por subir al CDN |
| Copy | ⬜ Por definir |
| Journeys en Mailchimp | ⬜ Por montar |

### Pendientes

- [ ] Recibir textos: asunto, preview, eyebrow, entrada, cierre de hero, mensaje, firma, frase de cierre — para las dos variantes.
- [ ] Recibir URLs CDN de los badges (5 / 10 / 15 / 20).
- [ ] Pegar URLs de logos desde el proyecto del boletín.
- [ ] Decidir: cumpleaños en color fijo (1 Journey) o rotación por mes (5 Journeys).
- [ ] Confirmar si los badges se leen sobre negro o hay que entregar el hero en variante clara.
- [ ] Montar plantillas en Mailchimp y enviar prueba en desktop / móvil / dark mode.
