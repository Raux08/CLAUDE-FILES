# Proyecto — Celebra Star5 (Cumpleaños y Aniversarios · Mailchimp)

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
| **C-ANIV** — Aniversario | `celebra-aniversario.html` + `aniversarios/` (8 hitos) | Aniversario de fecha de ingreso | Negro `#040000` + badge PNG |

```
Celebra Star5/
├── PROYECTO-CELEBRA-STAR5.md
├── celebra-cumpleanos.html
├── celebra-aniversario.html            # base (badge de 5 anios)
└── aniversarios/
    ├── celebra-aniversario-05.html     # una version lista por hito,
    ├── celebra-aniversario-10.html     # cada una con su badge ya cableado
    ├── ... 15 / 20 / 25 / 30 / 35
    └── celebra-aniversario-40.html
```

Las 10 piezas se generan del **mismo esqueleto**: lo único que cambia entre ellas es el
hero. Se entregan pre-generadas para que nadie tenga que cambiar la URL del badge a mano
en 8 campañas distintas — poner el badge de 30 en el aniversario de alguien que cumple 15
es el tipo de error que este sistema existe para evitar.

**Decisiones de partida (aprobadas):** envío **1-a-1 al colaborador** (copy en segunda
persona) · **sin foto del colaborador** (la tipografía es el hero) · el aniversario usa los
**badges PNG propios de Star5**, no una medalla tipográfica.

> **Nota editorial.** El copy de aniversario dice *"cumples un año más siendo parte de
> Star5"* — sirve para **cualquier** año, no solo quinquenios. Por eso la pieza se llama
> `aniversario` y **el badge es un bloque borrable**: se deja en los años quinquenales
> (5 a 40) y se elimina en el resto. El hero aguanta sin badge porque el protagonista es
> el nombre. Si más adelante se quiere un copy distinto para quinquenio, se deriva otra
> pieza del mismo esqueleto.

---

## 2. Por qué no es "otro boletín"

| | Boletín | Celebra |
|---|---|---|
| Intención | Lectura / informar | Celebrar a una persona |
| Secciones | 7 bloques + agenda | 1 hero + mensaje + firma |
| Protagonista | La noticia | **El nombre de la persona** |
| Franja arcoíris | Remate (6px / 4px) | **Elemento protagónico (XL, 24px)** |
| Frecuencia | Mensual, armado a mano | Automático por fecha |

La jugada de diseño que separa las dos familias: **la franja arcoíris crece a 24px y se
convierte en el gesto de celebración**, funcionando como transición entre el header blanco
y el hero. Es reconociblemente Star5 sin repetir la arquitectura del boletín.

---

## 3. Bloques nuevos que entran al sistema

Nomenclatura consistente con `SISTEMA-LAYOUTS.md`. Son reutilizables en el boletín.

| Código | Qué es | Dónde vive |
|---|---|---|
| `P-NOMBRE` | Nombre a gran escala, Georgia 900 44px (34px en móvil) | Hero de ambas piezas |
| `P-BADGE` | Insignia PNG centrada, `height:auto`, nunca recortada | Hero aniversario |
| `P-FIRMA` | Tarjeta gris con acento de color a la izquierda (4px) | Cierre de ambas |
| `L-SOLO` | Layout de pieza única centrada, sin columnas | Toda la familia |
| **Franja XL** | La franja arcoíris a 24px (18px en móvil) + respiro de 6px | Transición header → hero |

---

## 4. Arquitectura de la pieza

Ambas plantillas se generan del **mismo esqueleto**: lo único que cambia es el hero.
Eso es lo que las hace sistema y no dos diseños distintos.

```
Franja arcoíris 6px
Header blanco  ·  logo Star5 Connect centrado
Franja arcoíris XL 24px
Respiro blanco 6px
HERO                                    <- unico bloque que cambia entre variantes
Mensaje  ·  blanco  (apertura serif + 3 parrafos)
Firma  ·  tarjeta gris con acento de color
Footer  ·  negro, logo + redes + legal
Franja arcoíris 4px
```

**Bloques `mc:edit`:** `hero`, `mensaje`, `firma`. Todo editable en modo visual de
Mailchimp, sin tocar código.

> **Sin bloque de antesala.** El diseño original llevaba una banda negra con frase de marca
> antes del footer. Se quitó por dos razones: no hay frase de marca definida para esta
> familia, y en el render se fundía con el negro del footer formando un solo bloque. Si más
> adelante se define una frase, se reactiva.

### Hero — Cumpleaños
Eyebrow → "¡Feliz cumpleaños," (Georgia 22px) → **NOMBRE!** 🥳 (Georgia 900 44px) → regla
blanca 64×3px → línea de cierre (Arial 14px).

### Hero — Aniversario
Eyebrow → **badge PNG 240px** (opcional) → "¡Feliz aniversario," (Georgia 22px) →
**NOMBRE!** 🎉 (Georgia 900 44px). Fondo negro fijo: el hito es institucional, no
estacional, y no debe competir con la rotación de color del cumpleaños.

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

**La plantilla se entrega en morado.**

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

En `celebra-cumpleanos.html`, el hero lleva el comentario con los 4 puntos:

1. `bgcolor` y `background-color` del `<td>` del hero → color del mes.
2. Los `color:` de los 4 textos del hero → blanco o negro según la tabla.
3. La regla de 64×3px → mismo color que el texto.
4. El acento de 4px del bloque **Firma** → mismo color del mes.

Son 4 puntos. Nada más se toca.

---

## 6. Badges de aniversario

**8 hitos, de 5 a 40 años.** Ya están subidos al CDN de Mailchimp y cableados en las
plantillas — no queda nada que reemplazar del lado de los badges.

| Hito | Archivo generado | ID en el CDN |
|---|---|---|
| 5 años | `aniversarios/celebra-aniversario-05.html` | `cd292d01-1e52-8d1b-1d61-1cbd1d645903` |
| 10 años | `aniversarios/celebra-aniversario-10.html` | `33e0e86a-98ac-27a4-9b27-d0d2e8ea20d4` |
| 15 años | `aniversarios/celebra-aniversario-15.html` | `5c301aaa-0022-7bda-f620-f1e1f25dad40` |
| 20 años | `aniversarios/celebra-aniversario-20.html` | `7c03d922-736a-0003-d110-a2992d21ffc4` |
| 25 años | `aniversarios/celebra-aniversario-25.html` | `fc439de6-809f-3159-4830-962c036136cf` |
| 30 años | `aniversarios/celebra-aniversario-30.html` | `384783f7-21be-4215-8593-a09722207360` |
| 35 años | `aniversarios/celebra-aniversario-35.html` | `89b11721-9a36-057b-0855-3b4b41f42cfa` |
| 40 años | `aniversarios/celebra-aniversario-40.html` | `d5dc5e74-f50a-1e91-fd8c-894bbd98346a` |

Base del CDN: `https://mcusercontent.com/e598ccd5eddc011cbe96be124/images/`

Cada archivo lleva su badge y su `alt` correspondiente ("Insignia 25 años en Star5", etc.).

### Cómo está montado el slot

| Parámetro | Valor |
|---|---|
| Ancho en desktop | **240px** |
| Ancho en móvil | 180px |
| Alto | `height:auto` — **nunca se recorta** |

**Regla de arte del sistema (heredada del boletín):** todo lo que lleva logo o texto va en
tamaño natural, `height:auto`. Solo las fotos se recortan con `object-fit`. Un badge es
arte, no foto.

### ⚠️ Dos cosas que NO se pudieron verificar

El proxy de red del entorno donde se armó esto **bloquea `mcusercontent.com`**, así que los
PNG no se pudieron abrir para inspeccionarlos. Quedan dos comprobaciones para hacer en la
vista previa de Mailchimp:

1. **¿Se leen sobre negro?** El hero es `#040000`. Si los badges están diseñados sobre
   fondo claro (tinta oscura, sin contorno), se van a perder. En ese caso hay que pasar el
   hero a variante clara: fondo `#F4F4F4`, tipografía negra, acento de rueda — el resto de
   la pieza no cambia.
2. **¿240px es el ancho correcto?** Se eligió sin conocer la proporción real. Si los badges
   son apaisados van a quedar chicos; si son muy verticales, van a dominar de más. Es un
   cambio de una línea por archivo (`width` del `<img>` y el `.badge` del media query).

---

## 7. Copy cargado

### Cumpleaños

| Pieza | Texto |
|---|---|
| **Asunto** | `*\|FNAME\|*` ¡Hoy celebramos contigo! 🎉 |
| **Preview text** | ¡Que este nuevo año venga con todo lo bueno que deseas y mucho más! |
| Eyebrow | HOY CELEBRAMOS CONTIGO |
| Entrada | ¡Feliz cumpleaños, |
| Nombre | `*\|FNAME\|*`! 🥳 |
| Cierre del hero | Hoy queremos hacer una pausa para celebrar algo muy especial: tu día. |
| Apertura (serif) | Deseamos que este nuevo año de vida llegue cargado de buenos momentos… |
| Párrafo 1 | Gracias por ser parte de Star5 y por compartir con nosotros no solo tu talento… |
| Párrafo 2 | Esperamos que hoy recibas mucho cariño, buenos deseos… |
| Párrafo 3 | ¡Que este nuevo año venga con todo lo bueno que deseas y mucho más! |
| Firma | Disfruta muchísimo tu día. ¡Feliz cumpleaños! 🎉 · EQUIPO STAR5 |

### Aniversario

| Pieza | Texto |
|---|---|
| **Asunto** | `*\|FNAME\|*` ¡Hoy celebramos tu historia con Star5! 🎉 |
| **Preview text** | Gracias por ser parte de nuestra historia. |
| Eyebrow | HOY CELEBRAMOS TU HISTORIA |
| Entrada | ¡Feliz aniversario, |
| Nombre | `*\|FNAME\|*`! 🎉 |
| Apertura (serif) | Hoy tienes una razón especial para celebrar: cumples un año más… |
| Párrafo 1 | Cada año representa experiencias, aprendizajes, retos, logros… |
| Párrafo 2 | Gracias por el compromiso, la energía y todo lo que has aportado… |
| Párrafo 3 | Hoy queremos que esta felicitación sea también un gran **¡GRACIAS!**… |
| Firma | ¡Feliz aniversario! 🎉 Que sigamos creciendo… 🚀 · EQUIPO STAR5 |

### Emojis usados (entidades ASCII)

| Emoji | Entidad |
|---|---|
| 🎉 | `&#127881;` |
| 🥳 | `&#129395;` |
| 🚀 | `&#128640;` |

> Outlook de escritorio puede renderizarlos en monocromo o como caja. Ninguno de los tres
> carga significado por sí solo — la frase funciona sin el emoji, así que es aceptable.

### Fallback del nombre

`*|IF:FNAME|**|FNAME|**|ELSE:|*equipo*|END:IF|*` → si un contacto no tiene `FNAME`, sale
"¡Feliz cumpleaños, equipo!" en vez de un hueco de 44px. No debería pasar nunca en una
lista interna, pero el hueco sería muy visible.

### Nota sobre extensión

El copy son 5 párrafos por pieza — una carta cálida, no el golpe de 3 segundos que
planteaba la arquitectura. Se montó completo, sin recortar. **Dónde se podría apretar si
alguna vez se quiere:** en cumpleaños, el párrafo 2 ("Esperamos que hoy recibas…") repite
la idea del cierre del hero; en aniversario, los párrafos 2 y 3 dicen "gracias" dos veces.
Cortar uno de cada pieza la dejaría en 3 párrafos sin perder nada.

---

## 8. Campos de audiencia y merge tags

| Campo | Tipo | Tag | Para qué |
|---|---|---|---|
| Nombre | Texto | `*\|FNAME\|*` | El hero. **Solo primer nombre** |
| Apellido | Texto | `*\|LNAME\|*` | Segmentación |
| Cumpleaños | Birthday (MM/DD) | `*\|BIRTHDAY\|*` | Trigger nativo de cumpleaños |
| Fecha de ingreso | Date (MM/DD/YYYY) | `*\|HIREDATE\|*` | Trigger de aniversario |

Otros tags en uso: `*|CURRENT_YEAR|*` · `*|HTML:LIST_ADDRESS_HTML|*` · `*|UNSUB|*`

---

## 9. Automatización en Mailchimp

### Cumpleaños — 100% automático

1. **Customer Journeys → Create → trigger "Birthday"**.
2. Enviar **el mismo día**, a las **8:00 a.m.** hora Panamá.
3. Audiencia: todos los colaboradores activos.
4. Adjuntar la plantilla `C-BDAY`.

Se configura una vez y no se vuelve a tocar.

> **Sobre el color del mes:** un solo Journey no puede cambiar de color según el mes.
> Dos opciones: (a) **una pieza fija** en un color de marca todo el año — más simple y
> perfectamente válido; (b) **5 Journeys** filtrados por mes de cumpleaños, cada uno con
> su color. Recomendación: arrancar con (a) y evaluar (b) después del primer trimestre.

### Aniversario — el badge es lo que define el montaje

El copy sirve para cualquier año; el **badge** es lo único que distingue un quinquenio.
Eso deja dos montajes posibles, y hay que elegir uno:

**Opción A — un solo Journey, sin badge (cero mantenimiento).**
Trigger "Date based" sobre `HIREDATE`, mismo día, para todos. Se usa el hero **sin** el
bloque del badge. Los quinquenios se mandan aparte, a mano, con el archivo del hito.

**Opción B — nueve Journeys (badge automático).**
Un Journey genérico sin badge + ocho Journeys segmentados por año de ingreso, cada uno con
su archivo de `aniversarios/`. Cada persona recibe su badge sin intervención.

> ⚠️ **Por qué hay que elegir:** Mailchimp no calcula "años cumplidos" por sí solo. En la
> opción B, los ocho segmentos van por **año de ingreso** (ingresó en 2021 → cumple 5 en
> 2026), así que hay que **correrlos un año cada enero**. Son ~10 minutos anuales para ocho
> segmentos. Es una decisión de esfuerzo operativo, no de diseño.

**Recomendación:** arrancar con la **opción A**. Los quinquenios son pocos al año y se
prestan a un envío atendido; montar nueve Journeys para automatizar ocho casos anuales no
se paga solo. Si el volumen crece, la opción B ya está lista — los ocho archivos existen.

---

## 10. Reglas email-safe (heredadas, no romper)

1. XHTML 1.0 Transitional, layout 100% con `<table>`, CSS inline.
2. **100% ASCII** — acentos y emojis como entidades numéricas.
3. **Sin rutas locales** — solo URLs de `mcusercontent.com`.
4. Ancho fijo 640px, responsive a ≤620px (`.px` baja a 24px, `.name-xl` a 34px).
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
ARCHIVOS="celebra-cumpleanos.html celebra-aniversario.html aniversarios/*.html"

# 1. Cero caracteres no-ASCII (debe dar 0 en todos):
for f in $ARCHIVOS; do LC_ALL=C grep -c '[^[:print:][:space:]]' "$f"; done

# 2. Cero rutas locales (debe dar 0):
grep -c 'email-assets' $ARCHIVOS

# 3. Cero placeholders de URL sin resolver (debe dar 0 antes de enviar):
grep -c '\[URL-CDN' $ARCHIVOS

# 4. Bloques editables presentes (3 en cada una):
grep -o 'mc:edit="[^"]*"' celebra-cumpleanos.html

# 5. Cada archivo de hito apunta a SU badge (revisar la tabla de la seccion 6):
for f in aniversarios/*.html; do
  echo "$f -> $(grep -o 'images/[a-f0-9-]*\.png' "$f" | head -1)"
done
```

- [ ] ASCII = 0 · rutas locales = 0 · `[URL-CDN...]` = 0
- [ ] **Badges legibles sobre negro** — sin verificar, ver §6
- [ ] **Ancho de 240px correcto para la proporción real del badge** — sin verificar, ver §6
- [ ] URLs de logos pegadas desde el proyecto del boletín (claro / oscuro / footer)
- [ ] Prueba de envío a una cuenta con `FNAME` corto y otra con `FNAME` largo
- [ ] Revisado en móvil y en modo oscuro
- [ ] Emojis revisados en Outlook de escritorio
- [ ] Contraste del hero verificado contra la tabla §5

---

## 12. Placeholders a reemplazar

**No queda ninguno.** Los diez archivos están completos: `grep -c '\[URL-CDN'` da 0 en todos
y todas las imágenes apuntan a `mcusercontent.com`.

### Inventario de imágenes por pieza

Base del CDN: `https://mcusercontent.com/e598ccd5eddc011cbe96be124/images/`

| Uso | Medida (attr) | ID |
|---|---|---|
| Logo header, modo claro (`logo-light`) | 173×49 | `b9105f27-1d43-4adb-025c-09cf805d229b` |
| Logo header, dark mode (`logo-dark`) | 173×49 | `7f0cb00e-3f3f-f87b-ec4c-8dd7d888b7d8` |
| Logo footer (sobre negro) | 134×38 | `7f0cb00e-…` (mismo asset, servido más chico) |
| Badge de aniversario | 240 × auto | ver tabla §6 |

Cumpleaños = 3 imágenes. Aniversario = 4 (las 3 anteriores + su badge).

> ⚠️ **Mapeo de logos sin verificar.** Se asignaron según el uso documentado en el boletín
> (`b9105f27` = header, `7f0cb00e` = oscuro / footer), no abriendo los archivos — el proxy
> de red bloquea el CDN. Si están al revés, el síntoma es inmediato y obvio: logo invisible
> en el header blanco y en el footer negro a la vez. Se arregla intercambiando los dos
> valores en el generador.

---

## 13. Estado

| Pieza | Estado |
|---|---|
| Arquitectura y sistema de bloques | ✅ Definido |
| Copy de ambas piezas | ✅ Cargado |
| Badges (8 hitos, 5 a 40) | ✅ Cableados desde el CDN |
| Logos (claro / oscuro / footer) | ✅ Cableados desde el CDN |
| `celebra-cumpleanos.html` | ✅ Listo para pegar en Mailchimp |
| `celebra-aniversario.html` + `aniversarios/` (8) | ✅ Listos para pegar en Mailchimp |
| Journeys en Mailchimp | ⬜ Por montar |

**Los diez archivos están completos.** Cero placeholders, cero rutas locales, todas las
imágenes en el CDN. Lo que queda es montaje y verificación visual en Mailchimp.

### Pendientes

**Verificación visual** (no se pudo hacer aquí: el proxy de red bloquea el CDN)

- [ ] Los badges se leen sobre el negro del hero (§6). Si no, hero a variante clara.
- [ ] 240px es el ancho correcto para la proporción real de los badges (§6).
- [ ] Los dos logos están en el rol correcto — claro en header, oscuro en footer (§12).

**Decisiones de montaje**

- [ ] Cumpleaños: color fijo (1 Journey) o rotación por mes (5 Journeys) — §9.
- [ ] Aniversario: opción A (1 Journey sin badge) u opción B (9 Journeys) — §9.

**Envío**

- [ ] Montar plantillas en Mailchimp y enviar prueba en desktop / móvil / dark mode.
- [ ] Probar con un `FNAME` corto y uno largo.
- [ ] Revisar los emojis en Outlook de escritorio.
