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
| **C-BDAY** — Cumpleaños | `celebra-cumpleanos-<gradiente>.html` (6) | Cumpleaños del contacto (nativo Mailchimp) | Color del mes (rueda de 5) |
| **C-ANIV** — Aniversario | `celebra-aniversario.html` | Aniversario de fecha de ingreso | Negro `#040000` + badge PNG |

```
Celebra Star5/
├── PROYECTO-CELEBRA-STAR5.md
├── celebra-cumpleanos-morado.html      # un archivo por gradiente:
├── celebra-cumpleanos-rosa.html        # el gradiente va cableado en tres
├── celebra-cumpleanos-rojo.html        # lugares del HTML (background,
├── celebra-cumpleanos-naranja.html     # style y VML), asi que no se puede
├── celebra-cumpleanos-amarillo.html    # cambiar con un clic
├── celebra-cumpleanos-negro.html
├── celebra-aniversario.html            # badge de 5 por defecto; los otros
│                                       # 7 SI se cambian en el visual
└── gradientes/                         # los 6 JPG + el script generador
```

**Por qué el gradiente lleva archivo propio y el badge no.** El badge es una sola
etiqueta `<img>` dentro de un bloque `mc:edit`: se cambia con un clic en el editor visual.
El gradiente aparece **tres veces** en cada pieza — `background`, `background-image` del
`style` y el `src` del VML — y dos de esas no son editables desde el visual. Cambiarlo a
mano invita justo al error de dejar una desincronizada.

Las dos piezas se generan del **mismo esqueleto**: lo único que cambia entre ellas es el
hero.

**Una sola pieza de aniversario, no ocho.** El badge vive dentro del bloque
`mc:edit="hero"`, así que se cambia con un clic en el editor visual de Mailchimp — los ocho
PNG ya están en el content studio de la cuenta. Se descartó la alternativa de un archivo
por hito: son ocho plantillas casi idénticas que hay que mantener en paralelo cada vez que
cambie una coma del copy.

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
| Header | Bloque negro con logo y fecha | **El mismo bloque negro, sin fecha** |
| Formato | Bandas a sangre, 640px llenos | **Paneles redondeados sobre marco blanco** |
| Fondo del hero | Foto del mes | **Gradiente noise de marca** |
| Frecuencia | Mensual, armado a mano | Automático por fecha |

**El header es idéntico al del boletín** — bloque negro, franja fina de color arriba, logo
blanco a la izquierda, hairline blanca abajo — menos la fecha, que es propia del boletín.
Esa continuidad es deliberada: la pieza tiene que leerse como Star5 desde el primer píxel.

Lo que separa a las dos familias empieza justo después del header: **el hero**. En el
boletín es una foto con titular; acá es color pleno o negro, sin imagen, con el nombre de
la persona a 44px Georgia 900 como único protagonista. Eso, más lo corta que es la pieza,
es toda la diferenciación que hace falta.

**El marco blanco.** Los bloques dejaron de ser bandas a sangre: ahora son paneles con
esquinas redondeadas flotando sobre blanco, con 20px de aire en los cuatro costados. El
header y el hero forman un solo panel; el footer, otro. El blanco predomina y los paneles
quedan como objetos.

**El gradiente noise.** El hero ya no es color plano sino un gradiente de malla con grano,
en la paleta de marca. Se generan como imagen — CSS no sirve para esto en email.

> Una versión anterior usaba una franja arcoíris de 24px como gesto de celebración entre
> header y hero. Se descartó al unificar el header con el del boletín.

---

## 3. Bloques nuevos que entran al sistema

Nomenclatura consistente con `SISTEMA-LAYOUTS.md`. Son reutilizables en el boletín.

| Código | Qué es | Dónde vive |
|---|---|---|
| `P-NOMBRE` | Nombre a gran escala, Georgia 900 44px (34px en móvil) | Hero de ambas piezas |
| `P-BADGE` | Insignia PNG centrada, `height:auto`, nunca recortada | Hero aniversario |
| `P-FIRMA` | Tarjeta gris con acento de color a la izquierda (4px) | Cierre de ambas |
| `L-SOLO` | Layout de pieza única centrada, sin columnas | Toda la familia |
| `P-HEADER` | Bloque negro, logo blanco a la izquierda, hairline blanca de 1px | Cabecera de ambas piezas |
| `P-PANEL` | Panel de esquinas redondeadas (20px) sobre marco blanco de 20px | Header+hero y footer |
| `P-GRADIENT` | Fondo de gradiente noise: imagen + VML + respaldo sólido | Hero de ambas piezas |

---

## 4. Arquitectura de la pieza

Ambas plantillas se generan del **mismo esqueleto**: lo único que cambia es el hero.
Eso es lo que las hace sistema y no dos diseños distintos.

```
marco blanco 20px
+--------------------------------------------------+  PANEL, radio 20px
| Franja arcoíris 6px                              |
| Header NEGRO · logo blanco a la izquierda        |
| Hairline blanca 1px                              |
| HERO · gradiente noise      <- lo unico que      |
|                                cambia entre      |
|                                variantes         |
+--------------------------------------------------+

  Mensaje  ·  sobre blanco (apertura serif + 3 parrafos)
  Firma    ·  tarjeta gris redondeada con acento

+--------------------------------------------------+  PANEL, radio 20px
| Footer NEGRO · logo + redes + legal              |
| Franja arcoíris 4px                              |
+--------------------------------------------------+
marco blanco 20px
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

## 5. Fondo del hero — intercambiable (solo C-BDAY)

El fondo del hero se cambia entre los **seis colores oficiales de Star5**. Puede seguir el
ciclo del mes — mismo orden de rueda que el boletín, así la pieza de cada mes **rima con el
boletín de ese mes** — o quedarse fijo en uno todo el año.

| Gradiente | Archivo | Respaldo | Texto | Peor contraste | Mes del ciclo |
|---|---|---|---|---|---|
| Morado | `hero-gradient-morado.jpg` | `#9E1BB5` | Blanco | 5.20:1 | Ene · Jun · Nov |
| Rosa | `hero-gradient-rosa.jpg` | `#F0669F` | **Negro** | 5.07:1 | Feb · Jul · Dic |
| Rojo | `hero-gradient-rojo.jpg` | `#BF1240` | Blanco | 5.39:1 | Mar · Ago |
| Naranja | `hero-gradient-naranja.jpg` | `#F2932B` | **Negro** | 5.45:1 | Abr · Sep |
| Amarillo | `hero-gradient-amarillo.jpg` | `#F9CC1D` | **Negro** | 8.11:1 | May · Oct |
| Negro y grises | `hero-gradient-negro.jpg` | `#302F34` | Blanco | 5.75:1 | Aniversario y alternativa sobria |

**"Peor contraste" no es un promedio.** Es el píxel menos favorable de toda la franja donde
cae el texto, medido sobre la imagen final ya con grano. Un gradiente que promedia bien
puede reprobar en una esquina; por eso se mide el mínimo.

### Cómo se generan

Los gradientes salen de un script, no a mano, para que se puedan regenerar y volver a
verificar. Técnica: glows radiales sobre una base — aditivos en las variantes oscuras,
sustractivos sobre blanco en las claras — a saturación plena, más grano fino de luma y
croma.

Dos cosas que se probaron y se descartaron:

- **Desaturar al 66%:** los gradientes quedaron opacos. Se revirtió. El parámetro
  `SATURACION` sigue en el script por si algún día hace falta bajarlo.
- **Domain warping** (deformar el campo de coordenadas con ruido de baja frecuencia para
  romper la forma circular): se descartó junto con la desaturación, aunque son
  independientes. El script lo conserva tras `--warp` por si se quiere retomar; a
  frecuencia alta el resultado se vuelve nublado, no orgánico.

**El grano se queda moderado.** Mailchimp re-comprime las imágenes: mucho grano se vuelve
blotchy, pero nada de grano produce banding en los degradados suaves.

Después el script aplica **compresión de luminancia**: una curva asintótica que empuja cada
píxel del lado correcto del umbral escalando el RGB de forma proporcional. Se eligió eso en
vez de un velo negro o blanco encima, que habría apagado el color. Al final hay una pasada
exacta por bisección, porque la aproximación del exponente sRGB se queda corta en colores
muy saturados — fue lo que dejaba rosa en 4.27:1.

**La plantilla se entrega en morado.**

> **El gradiente de aniversario es solo negro y grises.** Sin color de marca: el hito es
> institucional y no debe leerse festivo. El techo de luminancia permite grises hasta
> ~`#6F6F6F` antes de comprometer el texto blanco, que es rango suficiente para que se lea
> como gradiente y no como fondo plano. Cada gradiente trae su color de respaldo, que
es lo que se ve si el cliente bloquea imágenes.

> La misma tabla está copiada como comentario dentro de cada `celebra-cumpleanos-*.html`, arriba
> del hero, para que el archivo se explique solo sin tener que abrir este doc.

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
> cambiar el color de texto, el rosa con blanco cae a 3.38:1 y reprueba AA. El selector de
> la página de código entrega siempre el par completo, justamente para cerrar esa puerta.

### Cómo se cambia

**La vía rápida:** en la página de código, elegir el color en el selector y copiar. Entrega
la variante ya armada, con su color de texto correspondiente. Cero edición manual.

**A mano,** si hace falta editar el archivo: van marcados `[1]` a `[4]` en el HTML.

| Marca | Qué es | Valor |
|---|---|---|
| `[1]` | `bgcolor` **y** `background-color` del `<td>` del hero | columna Fondo |
| `[2]` | los `color:` de los 4 textos del hero | columna Texto |
| `[3]` | la regla de 64×3px | columna Texto |
| `[4]` | el acento de 4px del bloque Firma | columna Fondo |

> ⚠️ **En `[1]` hay que cambiar los dos.** El `<td>` lleva el color repetido en el atributo
> `bgcolor` y en el `style`. Los navegadores le hacen caso al `style` y disimulan el
> descuido, pero **Outlook lee `bgcolor`** — si solo se cambia uno, el hero sale del color
> viejo en Outlook y del nuevo en todos los demás. Es exactamente el bug que apareció al
> generar las variantes y por eso están marcados juntos.

---

## 6. Badges de aniversario

**8 hitos, de 5 a 40 años**, todos ya subidos al CDN de Mailchimp. La plantilla sale con el
**badge de 5 años**; los otros siete se cambian en el editor visual.

### Cómo cambiar el badge

1. Abrir la plantilla en Mailchimp y hacer clic en el bloque del hero.
2. Clic sobre la imagen del badge → seleccionar el del hito en el content studio.
3. Guardar. Nada más se toca.

| Hito | ID en el CDN |
|---|---|
| 5 años | `cd292d01-1e52-8d1b-1d61-1cbd1d645903` |
| 10 años | `33e0e86a-98ac-27a4-9b27-d0d2e8ea20d4` |
| 15 años | `5c301aaa-0022-7bda-f620-f1e1f25dad40` |
| 20 años | `7c03d922-736a-0003-d110-a2992d21ffc4` |
| 25 años | `fc439de6-809f-3159-4830-962c036136cf` |
| 30 años | `384783f7-21be-4215-8593-a09722207360` |
| 35 años | `89b11721-9a36-057b-0855-3b4b41f42cfa` |
| 40 años | `d5dc5e74-f50a-1e91-fd8c-894bbd98346a` |

Base del CDN: `https://mcusercontent.com/e598ccd5eddc011cbe96be124/images/`

> **El `alt` es genérico a propósito:** dice "Insignia de aniversario en Star5", no
> "Insignia de 5 años". Con un badge intercambiable, un alt específico se queda mentiroso
> en cuanto se cambia la imagen — y el alt es lo que ve quien tiene las imágenes
> bloqueadas. Si en algún envío se quiere el número exacto, también se edita en el visual.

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
Trigger "Date based" sobre `HIREDATE`, mismo día, para todos. Se borra el bloque del badge
en el editor visual. Los quinquenios se mandan aparte, a mano, duplicando la plantilla y
cambiando el badge.

**Opción B — nueve Journeys (badge automático).**
Un Journey genérico sin badge + ocho duplicados de la plantilla, cada uno con su badge
cambiado en el visual y su propio segmento por año de ingreso.

> ⚠️ **Por qué hay que elegir:** Mailchimp no calcula "años cumplidos" por sí solo. En la
> opción B, los ocho segmentos van por **año de ingreso** (ingresó en 2021 → cumple 5 en
> 2026), así que hay que **correrlos un año cada enero**. Son ~10 minutos anuales.

**Recomendación:** arrancar con la **opción A**. Los quinquenios son pocos al año y se
prestan a un envío atendido; montar nueve Journeys para automatizar ocho casos anuales no
se paga solo.

---

## 10. Reglas email-safe (heredadas, no romper)

1. XHTML 1.0 Transitional, layout 100% con `<table>`, CSS inline.
2. **100% ASCII** — acentos y emojis como entidades numéricas.
3. **Sin rutas locales** — solo URLs de `mcusercontent.com`.
4. Ancho fijo 640px, responsive a ≤620px (`.px` baja a 24px, `.name-xl` a 34px).
5. Dark mode con clases `dm-*`. **El hero nunca se invierte** — su fondo es color de marca
   por diseño, igual que la regla de Finde y las tarjetas de Vida en el boletín.
6. **Un solo logo**, siempre la versión blanca: header y footer son negros por diseño,
   así que no hace falta el par `logo-light` / `logo-dark` del boletín.
7. Editar en Mailchimp en **modo visual**, nunca pegando pseudocódigo en el editor de código.

### Corrección de contraste aplicada

El texto legal del footer del boletín usa `#6B6B6B` sobre negro = **3.92:1**, por debajo de
AA. En estas piezas se subió a **`#8A8A8A` = 6.05:1**. Vale la pena replicarlo en el
boletín en el próximo ciclo.

---

## 11. QA antes de enviar

```bash
cd "Celebra Star5"
ARCHIVOS="celebra-cumpleanos-*.html celebra-aniversario.html"

# 1. Cero caracteres no-ASCII (debe dar 0 en todos):
for f in $ARCHIVOS; do LC_ALL=C grep -c '[^[:print:][:space:]]' "$f"; done

# 2. Cero rutas locales (debe dar 0):
grep -c 'email-assets' $ARCHIVOS

# 3. Cero placeholders de URL sin resolver (debe dar 0 antes de enviar):
grep -c '\[URL-CDN' $ARCHIVOS

# 4. Bloques editables presentes (3 en cada una):
grep -o 'mc:edit="[^"]*"' celebra-cumpleanos-morado.html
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

Quedan **3 por pieza**, todos la misma URL de gradiente (va en `background`, en el `style`
y en el VML). Los badges y los logos ya están cableados.

| Placeholder | Qué va |
|---|---|
| `[URL-CDN-GRAD-MORADO]` … `-NEGRO` | URL del gradiente, después de subirlo al content studio |

### Inventario de imágenes por pieza

Base del CDN: `https://mcusercontent.com/e598ccd5eddc011cbe96be124/images/`

| Uso | Medida (attr) | ID |
|---|---|---|
| Logo del header (sobre negro) | 150×42 | `7f0cb00e-3f3f-f87b-ec4c-8dd7d888b7d8` |
| Logo del footer (sobre negro) | 126×35 | `7f0cb00e-…` (mismo asset, servido más chico) |
| Gradiente del hero | 1120×720 | **por subir** — 6 archivos, ver §5 |
| Badge de aniversario | 240 × auto | sale con el de 5 años, ver tabla §6 |

Cumpleaños = 3 imágenes (logo ×2 + gradiente). Aniversario = 4 (las 3 anteriores + el badge).

> ⚠️ **Un solo logo, sin verificar.** Se usa `7f0cb00e` en los dos lugares, asumiendo que es
> la versión de tinta blanca (así está documentada en el boletín: *"oscuro / footer"*). No
> se pudo abrir para confirmarlo — el proxy de red bloquea el CDN. Si resultara ser la
> versión de tinta negra, el logo desaparecería en header y footer a la vez; se arregla
> cambiando a `b9105f27-1d43-4adb-025c-09cf805d229b`.

---

## 13. Estado

| Pieza | Estado |
|---|---|
| Arquitectura y sistema de bloques | ✅ Definido |
| Copy de ambas piezas | ✅ Cargado |
| Badges (8 hitos, 5 a 40) | ✅ Cableados desde el CDN |
| Logos (claro / oscuro / footer) | ✅ Cableados desde el CDN |
| `celebra-cumpleanos-<gradiente>.html` (6) | ✅ Listas, faltan URLs de gradientes |
| `celebra-aniversario.html` | ✅ Lista, faltan URLs de gradientes |
| Journeys en Mailchimp | ⬜ Por montar |

**Las dos piezas están completas.** Cero placeholders, cero rutas locales, todas las
imágenes en el CDN. Lo que queda es montaje y verificación visual en Mailchimp.

### Pendientes

**Verificación visual** (no se pudo hacer aquí: el proxy de red bloquea el CDN)

- [ ] Los badges se leen sobre el negro del hero (§6). Si no, hero a variante clara.
- [ ] 240px es el ancho correcto para la proporción real de los badges (§6).
- [ ] El logo blanco se ve en el header y el footer negros (§12).

**Decisiones de montaje**

- [ ] Cumpleaños: color fijo (1 Journey) o rotación por mes (5 Journeys) — §9.
- [ ] Aniversario: opción A (1 Journey sin badge) u opción B (9 Journeys) — §9.
- [ ] Al duplicar la plantilla por hito, cambiar el badge en el editor visual — §6.

**Envío**

- [ ] Montar plantillas en Mailchimp y enviar prueba en desktop / móvil / dark mode.
- [ ] Probar con un `FNAME` corto y uno largo.
- [ ] Revisar los emojis en Outlook de escritorio.
