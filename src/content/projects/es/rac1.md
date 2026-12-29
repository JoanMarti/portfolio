---
title: RAC1
headline: "Una web de radio que explica lo que suena"
summary: "Concepto de rediseño para la radio más escuchada de Cataluña: un directo que se entiende, una portada más fácil de leer y una versión propia para cada oyente."
client: "RAC1 (concepto propio, sin encargo)"
sector: "Radio y medios"
year: "2026"
role: "Product designer: investigación, estrategia, UX y UI"
team: "Concepto propio, con Claude en el análisis y el prototipo"
duration: "Diciembre de 2026"
tools: [Auditoría UX, Benchmark, Prototipo en HTML, Claude]
cover: onair
shot:
  src: /projects/rac1/result.webp
  alt: "Portada rediseñada de RAC1 en escritorio: el programa en directo con una onda de audio que recorre la parrilla, la lista de programas de hoy con su duración y las primeras noticias de lo que se habla en antena."
  note: "Concepto independiente. RAC1 y Grupo Godó no lo han encargado ni revisado. Titulares de ejemplo."
fold: [3, 4, 8]
featured: false
order: 4.8
kind: side-project
discipline: [product, visual]
tldr:
  - "RAC1 lidera la radio en Cataluña, pero su web se centra en escuchar los programas y consultar información relacionada, cuando podría ser más dinámica, más clara y propia de cada oyente."
  - "Medí la portada, comparé once radios y rediseñé la web en torno a lo que busca el oyente: reproducir el programa en directo, llegar mejor a las noticias y, si se registra, recibir información ajustada a sus necesidades. La propuesta cubre solo la web responsiva. Lo que funcione se revisaría después para las apps nativas de iOS y Android."
  - "Un prototipo navegable de cuatro páginas en dos tamaños, con siete momentos en el programa de la mañana, el origen visible en cada noticia, una página que se adapta a cada oyente y un plan para publicarlo por fases. Todavía no se ha probado con oyentes."
metrics:
  - value: "0 → 7"
    label: "momentos con nombre en el directo"
    method: "Hoy la barra del reproductor no tiene marcas. En el prototipo, El món a RAC1 se divide en siete secciones con hora y título"
  - value: "0 → 100%"
    label: "noticias de La Vanguardia con el origen en portada"
    method: "Auditoría del 29 de diciembre de 2026: 16 de 55 noticias venían del diario y ninguna lo decía en la portada. En el prototipo lo dicen todas"
  - value: "38 → 6"
    label: "enlaces en el menú principal"
    method: "Contados en rac1.cat y en el prototipo"
  - value: "4,0 → 5,2"
    label: "contraste del texto sobre el rojo"
    method: "Calculado con la fórmula de WCAG. El nivel AA pide 4,5 para texto pequeño"
links:
  - label: "Abrir el prototipo"
    href: https://campecha.com/prototypes/rac1/
  - label: "Web actual de RAC1"
    href: https://www.rac1.cat/
---

## De un vistazo

<dl class="glance">
<div><dt>Producto</dt><dd>La web responsiva de RAC1: portada, directo, noticia y página personal. Las apps nativas quedan fuera de esta propuesta.</dd></div>
<div><dt>Para quién</dt><dd>Oyentes que llegan tarde al programa, lectores con la radio puesta y personas que entran por un enlace.</dd></div>
<div><dt>Lo que no se toca</dt><dd>Un reproductor que ya funciona, la publicidad que paga la web y las noticias que llegan de La Vanguardia.</dd></div>
</dl>

## El problema

RAC1 es la radio líder en Cataluña, con 1.086.000 oyentes al día. Su web está pensada sobre todo para dos cosas: escuchar los programas en directo y consultar información relacionada con ellos.

Al analizarla a fondo vi que puede ser mucho más: una plataforma de difusión más accesible y relevante, en la que el oyente se inscribe, forma parte de RAC1 y crea su propia versión de la web con los programas y los temas que le interesan.

Hay margen y hay base. En pódcast, RAC1 [es la tercera](https://www.cac.cat/sites/default/files/2026-09/BIAC34_CA.pdf). Su app ya tiene un área personal, [«El meu RAC1»](https://apps.apple.com/us/app/id413261937), para las descargas y los pódcasts guardados. Y 3Cat, el grupo de Catalunya Ràdio, ya [permite registrarse](https://www.3cat.cat/avis-legal/privacitat/registre/) para tener una experiencia personalizada.

### El reto

> Convertir una web para escuchar la radio en una RAC1 propia para cada oyente.

- **Más dinámica.** El contenido cambia con lo que suena, con la hora y con lo que sigue cada persona.
- **Más clara.** Una estructura con niveles que dice qué importa, quién lo cuenta y si se lee o se escucha.
- **Más propia.** Inscribirse tiene sentido porque permite retomar, guardar y elegir.

### La portada de la que parto

Primero miré la web como un oyente que llega tarde. El reproductor es bueno: sigue sonando al cambiar de página, deja retroceder una hora y vuelve al directo con un botón. Las barreras están en todo lo que lo rodea.

<figure class="annotated" aria-label="Portada actual de RAC1, con cinco problemas marcados"><div class="ann-img"><div class="ann-box"><img src="/projects/rac1/before.webp" alt="Recreación esquemática de la portada actual de RAC1: cabecera roja con el reproductor, menú negro, un anuncio de 970 por 250 y una cuadrícula de noticias con titulares del mismo tamaño." loading="lazy" /><span class="ann-n" style="left:52%;top:14.5%">1</span><span class="ann-n" style="left:62%;top:9.2%">2</span><span class="ann-n" style="left:86%;top:38%">3</span><span class="ann-n" style="left:33.5%;top:69.5%">4</span><span class="ann-n" style="left:64.5%;top:94%">5</span></div></div><ol class="ann-list"><li><strong>Una barra sin marcas</strong> Se puede retroceder una hora, pero nada dice dónde empieza la entrevista. Hay que buscar a ciegas.</li><li><strong>Texto que no llega al contraste mínimo</strong> El programa siguiente va en negro sobre rojo, a 13 píxeles. Da 4,0 a 1, y WCAG AA pide 4,5.</li><li><strong>Un anuncio antes que las noticias</strong> 250 píxeles de publicidad separan el directo del primer titular.</li><li><strong>Todo pesa lo mismo</strong> 44 de 55 titulares miden 21 píxeles. La noticia del día y una curiosidad se ven igual.</li><li><strong>La Vanguardia no aparece</strong> 16 noticias vienen del diario. En la portada nada lo indica, y en 11 de ellas el crédito está al final del texto.</li></ol></figure>

*Recreación a escala hecha a partir de mis mediciones, sin las fotos ni los titulares reales.*

## Lo que medí antes de diseñar

No tengo acceso a la analítica de RAC1, así que empecé por lo que se puede medir desde fuera. El 29 de diciembre de 2026 recorrí la portada entera, clasifiqué sus 55 noticias y anoté el tamaño, el origen y si llevaban audio.

<figure class="chart"><p class="chart-title">La portada actual, del principio al final</p><div class="chart-scroll" tabindex="0"><svg class="chart-svg" viewBox="0 0 1000 232" role="img" aria-label="Mapa a escala de la portada actual, de arriba abajo en horizontal: 16 puntos marcan las noticias de La Vanguardia, casi todas en la mitad final, y 8 las que llevan audio o vídeo." style="min-width:680px"><rect x="0.0" y="30" width="16.9" height="54" rx="2" fill="#DA0813"/><rect x="18.4" y="30" width="7.9" height="54" rx="2" fill="#5a6570"/><rect x="27.8" y="30" width="20.6" height="54" rx="2" fill="#8f9aa5"/><rect x="51.2" y="30" width="274.7" height="54" rx="2" fill="#3a4652"/><rect x="334.0" y="30" width="70.4" height="54" rx="2" fill="#2b353f"/><rect x="407.6" y="30" width="34.4" height="54" rx="2" fill="#2b353f"/><rect x="443.5" y="30" width="65.3" height="54" rx="2" fill="#3a4652"/><rect x="510.3" y="30" width="65.3" height="54" rx="2" fill="#3a4652"/><rect x="577.2" y="30" width="36.2" height="54" rx="2" fill="#3a4652"/><rect x="614.9" y="30" width="94.5" height="54" rx="2" fill="#3a4652"/><rect x="710.9" y="30" width="94.5" height="54" rx="2" fill="#3a4652"/><rect x="806.9" y="30" width="94.5" height="54" rx="2" fill="#3a4652"/><rect x="902.9" y="30" width="36.2" height="54" rx="2" fill="#3a4652"/><rect x="940.6" y="30" width="34.4" height="54" rx="2" fill="#3a4652"/><text x="0" y="20" class="ax" text-anchor="start">Directo</text><path d="M38 90v8" stroke="#8f9aa5"/><text x="28" y="110" class="ax" text-anchor="start">Anuncio de 250 px</text><path d="M51.2 26v-5H327.4v5" fill="none" stroke="#8f9aa5"/><text x="189.30150309460655" y="16" class="ax" text-anchor="middle">Bloque principal: 20 noticias, un solo tamaño</text><path d="M614.9 26v-5H902.9v5" fill="none" stroke="#8f9aa5"/><text x="758.8859416445624" y="16" class="ax" text-anchor="middle">Estilo de vida</text><line x1="0" x2="1000" y1="160" y2="160" class="grid"/><line x1="0" x2="1000" y1="222" y2="222" class="grid"/><text x="0" y="138" class="val">Noticias de La Vanguardia: 16 de 55</text><circle cx="203.1" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="559.8" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="627.8" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="664.3" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="664.3" cy="142" r="4.200" fill="#7fb0ee"/><circle cx="693.5" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="695.7" cy="142" r="4.200" fill="#7fb0ee"/><circle cx="760.3" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="760.3" cy="142" r="4.200" fill="#7fb0ee"/><circle cx="789.5" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="789.5" cy="142" r="4.200" fill="#7fb0ee"/><circle cx="818.2" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="856.3" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="858.5" cy="142" r="4.200" fill="#7fb0ee"/><circle cx="887.7" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="887.7" cy="142" r="4.200" fill="#7fb0ee"/><text x="0" y="192" class="val">Noticias con audio o vídeo: 8 de 55</text><circle cx="51.2" cy="214" r="4.200" fill="var(--accent)"/><circle cx="66.4" cy="214" r="4.200" fill="var(--accent)"/><circle cx="530.6" cy="214" r="4.200" fill="var(--accent)"/><circle cx="858.5" cy="214" r="4.200" fill="var(--accent)"/><circle cx="885.5" cy="214" r="4.200" fill="var(--accent)"/><circle cx="912.7" cy="214" r="4.200" fill="var(--accent)"/><circle cx="912.7" cy="204" r="4.200" fill="var(--accent)"/><circle cx="950.4" cy="214" r="4.200" fill="var(--accent)"/></svg></div><figcaption>Cada punto es una noticia, colocada a la altura en la que aparece. Medición propia en rac1.cat a 1024 × 768 px, 29 de diciembre de 2026.</figcaption></figure>

- La portada ocupa **14,7 pantallas** en escritorio y **29,6** en móvil.
- En las tres secciones de estilo de vida, **14 de 18** noticias vienen de La Vanguardia.
- Solo **8 de 55** noticias llevan un icono de audio o vídeo, y es la web de una radio.
- En móvil, el directo **desaparece** en cuanto se baja por la página.

### Once radios y un hueco

Comparé cómo tratan el directo once emisoras. Visité siete webs y documenté otras cuatro con fuentes publicadas. Me quedé con cuatro patrones, y ninguna de las que visité los reúne todos.

| Patrón | Quién lo hace | Qué me llevo |
| --- | --- | --- |
| Directo siempre visible | COPE, LBC, NPR | Una barra fija, en el mismo sitio en toda la web |
| Momentos en el directo | Audacy | Capítulos con título en lugar de una barra sin marcas |
| Audio junto al titular | NPR, WNYC | Escuchar sin salir de la portada |
| Origen y formato a la vista | WNYC con Gothamist | Quién lo cuenta y si se lee o se escucha |

WNYC y Gothamist son la referencia más cercana: una radio y un diario digital del mismo grupo que comparten portada, cada uno con su nombre.

## Para quién y qué hay que demostrar

Sin entrevistas todavía, trabajé con protopersonas. Son supuestos razonados que hay que contrastar, no perfiles de investigación.

<div class="patterns" role="group" aria-label="Tres protopersonas"><div><p class="pt-h">Marta, 43</p><ul><li>Empieza en el coche y sigue en la oficina, con auriculares.</li><li>Quiere retomar la entrevista donde la dejó.</li><li>Le frena retroceder sin saber qué va a encontrar.</li></ul></div><div><p class="pt-h">Ramon, 61</p><ul><li>Lee en la tableta con la radio puesta.</li><li>Quiere saber qué es importante y quién lo firma.</li><li>Le frenan los titulares iguales y una página muy larga.</li></ul></div><div><p class="pt-h">Laia, 24</p><ul><li>Llega desde Google o redes, lee una noticia y se va.</li><li>Quiere entenderlo rápido, leyendo o escuchando.</li><li>No ve que detrás de la noticia hay una radio.</li></ul></div></div>

### El momento que lo decide

<ol class="jd"><li><strong>8.15</strong><span>Marta oye en el coche que a las nueve hay una entrevista.</span></li><li><strong>8.40</strong><span>Llega al trabajo y abre la web.</span></li><li><strong>9.40</strong><span>Quiere oír la entrevista. Retrocede a ciegas y se rinde.</span></li><li class="opt"><strong>10.00</strong><span>Lee sobre el tema y no sabe si es de RAC1 o del diario.</span></li><li class="opt"><strong>10.30</strong><span>Quiere enviar un trozo a su hermana.</span></li><li class="opt"><strong>Mañana</strong><span>Vuelve, y la web no recuerda nada.</span></li></ol>

A las 9.40 la entrevista existe, la función para retroceder también, y aun así Marta no la encuentra. Ese es el fallo que el rediseño tiene que resolver primero.

### Cinco hipótesis

- **El directo tiene momentos con nombre.** Mediría el tiempo y el acierto al buscar una entrevista concreta.
- **El reproductor no desaparece nunca.** Mediría las páginas vistas en sesiones con audio en marcha.
- **El origen se ve antes de entrar.** Mediría los aciertos en un test de cinco segundos sobre quién firma.
- **La portada tiene tres niveles.** Mediría el primer clic y la profundidad de scroll.
- **Cada oyente elige sus temas y programas.** Mediría las visitas que se repiten y los perfiles completados.

## Dos direcciones, una decisión

Antes de entrar en el detalle comparé dos apuestas con las mismas piezas.

<div class="compare compare--wide">
  <figure>
    <span class="tag">Dirección A: el directo primero</span>
    <img src="/projects/rac1/wireframe-a.webp" alt="Wireframe de la dirección A: el programa en directo ocupa la cabecera con la lista de sus momentos y, debajo, noticias del tema del que se habla en antena." loading="lazy" />
    <figcaption class="compare-note">La portada empieza por lo que suena ahora.</figcaption>
  </figure>
  <figure>
    <span class="tag">Dirección B: una portada que se escucha</span>
    <img src="/projects/rac1/wireframe-b.webp" alt="Wireframe de la dirección B: una barra roja con el directo y una portada de noticias donde cada tema tiene un audio de RAC1 y una lectura de La Vanguardia." loading="lazy" />
    <figcaption class="compare-note">La portada empieza por las noticias, y cada una se puede oír.</figcaption>
  </figure>
</div>

| Opción | A: el directo primero | B: una portada que se escucha |
| --- | --- | --- |
| Apuesta | Que el oyente del directo se quede más tiempo | Que quien viene a leer empiece a escuchar |
| Quién gana más | Marta | Laia y Ramon |
| Trabajo de redacción | Poner nombre a los momentos | Emparejar audio y lectura en cada tema |
| Riesgo | Las noticias empiezan más abajo | El directo pierde protagonismo |

Elegí la A. El directo es lo que solo RAC1 puede ofrecer, y los momentos resuelven el peor punto del recorrido de Marta. De la B me quedé con dos ideas: el audio justo debajo del titular y la lectura de La Vanguardia dentro de cada noticia.

### Un cambio de opinión

En la primera versión, la portada listaba los momentos del programa en antena. Al revisarla los cambié por los programas del día con su duración. En la portada se decide **qué** escuchar. Por **dónde** empezar se decide dentro del directo.

<div class="compare compare--wide">
  <figure>
    <span class="tag">Wireframe, después de revisar</span>
    <img src="/projects/rac1/iteration-wireframe.webp" alt="Wireframe revisado de la portada: el programa en directo con una lista de los ocho bloques de la parrilla y su duración total." loading="lazy" />
    <figcaption class="compare-note">Los programas de hoy sustituyen a los momentos.</figcaption>
  </figure>
  <figure>
    <span class="tag tag--new">Diseño final</span>
    <img src="/projects/rac1/iteration-final.webp" alt="Diseño final de la misma zona: el nombre del programa en grande, la lista de programas y una onda de audio que recorre la parrilla del día." loading="lazy" />
    <figcaption class="compare-note">La barra se convierte en una onda que recorre la parrilla.</figcaption>
  </figure>
</div>

## El rediseño

<figure class="devices"><div class="dev-d"><p class="dev-l">Escritorio</p><img src="/projects/rac1/home-desktop.webp" alt="Portada rediseñada en escritorio: directo, carrusel de lo que se habla en antena, noticia principal, dos secundarias, minuto a minuto y más noticias, con columnas de publicidad a los lados." loading="lazy" /></div><div class="dev-m"><p class="dev-l">Móvil</p><img src="/projects/rac1/home-mobile.webp" alt="La misma portada en móvil, con el directo, la lista de programas, el carrusel y las noticias en una columna." loading="lazy" /></div><figcaption>El mismo orden en los dos tamaños: qué suena, de qué se habla y qué ha pasado. En móvil, el reproductor se queda fijo abajo.</figcaption></figure>

Puedes probarlo en el [prototipo navegable](https://campecha.com/prototypes/rac1/): las cuatro páginas en los dos tamaños, con el reproductor, los momentos, los carruseles y el perfil funcionando. Además indica qué programa está en antena ahora mismo, según la parrilla real.

### La portada: primero qué suena, después qué pasa

- **Una onda en lugar de una barra.** Recorre la parrilla del día. La parte blanca es lo que ya ha sonado y cada tramo lleva a su programa.
- **Del aire a la lectura.** Un carrusel de doce tarjetas reúne lo que se comenta en antena, con el fragmento de audio o la lectura de cada tema.
- **Tres niveles de noticia.** Una principal, dos secundarias y dieciocho titulares pequeños, de seis en seis. El tamaño vuelve a decir qué importa.
- **Minut a minut, con identidad propia.** Es contenido que solo tiene una radio, así que lleva su cabecera roja y el icono de antena en todas las páginas.

### El directo: momentos, transcripción y voces

<figure class="annotated" aria-label="La página del directo, con cinco decisiones marcadas"><div class="ann-img"><div class="ann-box"><img src="/projects/rac1/live.webp" alt="Página del directo con la tertulia sobre el precio del alquiler: controles de audio, una onda dividida en siete momentos con hora y título, y la transcripción abierta con la frase que suena resaltada." loading="lazy" /><span class="ann-n" style="left:56.7%;top:51.5%">1</span><span class="ann-n" style="left:31.8%;top:37.6%">2</span><span class="ann-n" style="left:31.8%;top:46.2%">3</span><span class="ann-n" style="left:64.5%;top:46.2%">4</span><span class="ann-n" style="left:94%;top:94.5%">5</span></div></div><ol class="ann-list"><li><strong>Momentos con nombre</strong> El programa se divide en secciones con hora y título. Marta va a «L’entrevista del dia» con un clic.</li><li><strong>Anterior y siguiente</strong> Saltan de momento en momento. Los 15 segundos siguen estando para el ajuste fino.</li><li><strong>Siempre se sabe dónde estás</strong> El botón dice «Ets al directe» o «Torna al directe», y el estado se repite en el reproductor fijo.</li><li><strong>Transcripción a la vista</strong> Con el icono de subtítulos, junto a los controles y no escondida en un menú.</li><li><strong>La frase que suena, marcada</strong> El texto avanza con el audio y dice quién habla. Sirve a quien no oye y a quien no puede ponerse el sonido.</li></ol></figure>

![Sección de tertulianos: seis personas con su especialidad y la tertulia en la que participan, y a la derecha la ficha de una de ellas con sus dos intervenciones de hoy.](/projects/rac1/voices.webp "Quién habla y qué ha dicho. Cada tertuliano tiene una ficha con sus días en antena y sus intervenciones, listas para escuchar. Nombres inventados.")

### Una tarjeta que responde a cuatro preguntas

<figure class="anatomy"><div class="anatomy-screen"><img src="/projects/rac1/cards.webp" alt="Tres tarjetas de noticia: una entrevista de RAC1, un repaso de los diarios de RAC1 y una crónica de La Vanguardia, con origen, tema, titular y acción." loading="lazy" /><span class="pin" style="left:14.5%;top:56.2%">1</span><span class="pin" style="left:25%;top:56.2%">2</span><span class="pin" style="left:52.6%;top:13.6%">3</span><span class="pin" style="left:58.5%;top:86.9%">4</span></div><ol class="anatomy-legend"><li><strong>¿Quién lo cuenta?</strong> Rojo para RAC1, azul para La Vanguardia, siempre con el nombre escrito.</li><li><strong>¿De qué va?</strong> Una etiqueta por tema, con su color, en el mismo sitio en toda la web.</li><li><strong>¿Lo guardo?</strong> Favoritos y más opciones van sobre la imagen, translúcidos hasta que se usan.</li><li><strong>¿Se oye o se lee?</strong> El audio es un botón que se llena de rojo. La lectura dice los minutos y no parece un botón.</li></ol></figure>

### La Vanguardia, con nombre y en su sitio

![Bloque azul de La Vanguardia en la portada: un reportaje destacado y seis titulares con su sección y su tema, y un botón para ir a la web del diario.](/projects/rac1/vanguardia.webp "Un bloque propio en la portada. Los reportajes que hoy se reparten entre tres secciones se juntan, se firman y enlazan con el diario.")

![Noticia de RAC1 sobre una nevada: titular, reproductor con el fragmento de la previsión, texto y, en medio, una lectura recomendada de La Vanguardia en un recuadro azul.](/projects/rac1/story.webp "En la noticia, el audio va justo debajo del titular y la lectura de La Vanguardia aparece donde el lector ya tiene interés. Texto de ejemplo.")

### Una página que cambia con cada oyente

La página personal recuerda dónde se quedó cada persona, los temas que sigue y sus programas. También cambia con la hora: por la mañana pone primero lo que se escucha y por la noche, lo que se lee.

<div class="compare compare--wide">
  <figure>
    <span class="tag">Por la mañana</span>
    <img src="/projects/rac1/profile-morning.webp" alt="Página personal de Marta por la mañana: las tres primeras tarjetas son audios de RAC1." loading="lazy" />
    <figcaption class="compare-note">Primero audio, para escuchar en movimiento.</figcaption>
  </figure>
  <figure>
    <span class="tag tag--new">Por la noche</span>
    <img src="/projects/rac1/profile-night.webp" alt="La misma página por la noche: las tres primeras tarjetas son lecturas de La Vanguardia." loading="lazy" />
    <figcaption class="compare-note">Primero lectura, con los mismos temas.</figcaption>
  </figure>
</div>

## Decisiones y lo que costaron

**1. Programas en la portada, momentos en el directo.** Cada página responde a una sola pregunta.

*Lo que cedí:* Llegar a una entrevista con un solo clic desde la portada. *Lo que gané:* Una portada que también sirve a quien no escucha ese programa.

**2. Mantener las columnas de publicidad.** Los anuncios laterales siguen en todas las páginas y el formato grande baja hasta después del primer bloque de noticias.

*Lo que cedí:* 360 píxeles de ancho en pantallas grandes. *Lo que gané:* La primera noticia deja de tener un anuncio encima sin quitar ningún formato.

**3. La Vanguardia en un bloque propio y dentro de la noticia.** No se mezcla en la parte alta de la portada.

*Lo que cedí:* Presencia del diario en la parte alta. *Lo que gané:* El lector siempre sabe quién firma, y RAC1 mantiene su voz.

**4. Un color para el origen y otro para el tema.** El rojo y el azul quedan reservados. Los siete temas usan tonos claros con texto oscuro.

*Lo que cedí:* Una portada más sobria, y la regla necesita cuidado. *Lo que gané:* Dos preguntas resueltas antes de abrir la noticia.

**5. Solo dos datos obligatorios en el perfil.** El nombre y el correo. Un círculo muestra cuánto falta, sin bloquear nada.

*Lo que cedí:* Datos para recomendar desde el primer día. *Lo que gané:* Menos fricción y menos información personal que proteger.

## Un sistema detrás de las pantallas

Dos voces tipográficas ordenan la web. **Archivo**, ancha y pesada, es la voz de lo que se escucha: programas, secciones y controles. **Source Serif 4** es la voz de lo que se lee. Antes de leer una palabra ya se sabe en qué lado se está.

| Color | Qué significa | Contraste |
| --- | --- | --- |
| Rojo RAC1 `#DA0813` | En antena, con texto blanco encima | 5,2 a 1 |
| Rojo texto `#B0060F` | Origen RAC1 y acciones de audio | 7,3 a 1 |
| Azul `#1B4F8C` | Origen La Vanguardia | 8,3 a 1 |
| Siete tonos de tema | Vivienda, tiempo, movilidad, salud, deportes, gente y actualidad | De 7,2 a 8,9 a 1 |

![Cuadrícula de dieciocho ilustraciones planas agrupadas por tema: vivienda en violeta, tiempo en verde azulado, movilidad en naranja, salud en verde y deportes en verde lima.](/projects/rac1/illustrations.webp "Un lenguaje de ilustración por tema. En producción irían las fotos de la redacción, y la ilustración quedaría para las noticias que llegan sin imagen.")

![Cinco versiones del reproductor fijo: en directo, en diferido, en pausa, sin conexión y con el fragmento de una noticia.](/projects/rac1/player-states.webp "Los cinco estados del reproductor. Si se corta la conexión, guarda el punto y lo dice.")

La accesibilidad forma parte del sistema: transcripción junto a los controles, botones de 44 píxeles como mínimo, origen y estado siempre con texto y nunca solo con color, y sin animaciones para quien las tiene desactivadas.

## Por dónde empezaría

Buena parte de los datos ya existe. No hay que crear contenido nuevo, sino etiquetar y conectar el que RAC1 produce cada día.

| Fase | Qué se publica | Qué hay ya | Qué falta resolver |
| --- | --- | --- | --- |
| 1. Origen | Etiqueta en la portada y bajo el titular | La dirección de cada noticia ya distingue las del diario | Acordar la etiqueta y el enlace con La Vanguardia |
| 2. Momentos | Secciones con nombre en el reproductor actual, solo en El món a RAC1 | «Minut a minut» publica cortes con hora y tema | Quién pone los nombres durante la emisión |
| 3. Portada | Tres niveles y publicidad recolocada | Las noticias ya tienen sección | Una prueba con parte del tráfico |
| 4. Voces | Transcripción y fichas de tertulianos | Los cortes ya son archivos de audio | Calidad en catalán, revisión y permiso de cada persona |
| 5. Perfil | Página personal en la web | La app ya tiene «El meu RAC1» | Una sola cuenta y un consentimiento claro |

Empiezo por el origen porque cuesta poco y afecta a la confianza. Sigo con los momentos porque ponen a prueba la hipótesis principal dentro del reproductor actual, sin esperar al rediseño entero. El perfil llega al final aunque sea la meta: para que cada oyente tenga su versión, antes cada contenido necesita origen, tema y momento.

Las apps vendrían después. Con lo aprendido en la web, revisaría qué mejoras tienen sentido en iOS y en Android, donde el contexto de uso es otro.

**Cómo sabría si funciona.** La métrica principal serían las visitas en las que se escucha algo. La acompañaría con el tiempo que se tarda en encontrar una sección y los clics hacia el original, y vigilaría dos límites: los ingresos por publicidad de cada visita y la velocidad de carga. No fijo objetivos numéricos porque sin los datos de partida de RAC1 serían inventados.

## Lo que todavía no sé

- **Si la gente se inscribiría.** Es la apuesta del reto y no tengo datos. Probaría primero si guardar y retomar son motivo suficiente.
- **Si la gente busca momentos.** Puede que a muchos oyentes les baste con volver al directo. Se comprueba con una tarea sencilla: encontrar la entrevista de las nueve en la web actual y en el prototipo.
- **Si la redacción puede ponerles nombre en directo.** Es trabajo nuevo a la hora con más prisas. Si no es sostenible, habría que partir de la transcripción.
- **Si el día que medí era normal.** La auditoría es de una sola jornada, entre Navidad y Fin de Año.

La próxima vez hablaría con cinco oyentes antes de dibujar. Las protopersonas me sirvieron para decidir rápido, pero la primera portada falló justo en lo que una conversación habría aclarado: qué va a buscar la gente ahí.

*Fuentes: EGM, tercera ola de 2026, [vía comunicació21](https://comunicacio21.cat/noticies/rac1-es-mante-per-sobre-del-milio-doients-i-el-mon-a-rac1-bat-el-seu-record/), y Consell de l’Audiovisual de Catalunya, BIAC 34, para la audiencia. Parrilla de rac1.cat del 29 de diciembre de 2026. El resto de cifras son mediciones propias de ese día.*
