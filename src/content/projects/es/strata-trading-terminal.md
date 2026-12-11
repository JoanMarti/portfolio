---
title: Strata Terminal
headline: "Un terminal de trading que frena los errores caros"
summary: "Un concepto de terminal profesional de trading de cripto para Suiza: un espacio de trabajo denso y en tiempo real donde cada orden dice con palabras lo que va a pasar y comprueba los errores caros antes de que lleguen al mercado."
client: Strata (concepto propio)
sector: "Trading de cripto, mercados de capitales"
year: "2026"
role: "Product designer y construcción del prototipo"
team: "Concepto propio, diseñado y construido con Claude Code"
duration: "Diciembre de 2026"
tools: [Figma, HTML, CSS, JavaScript, Claude Code]
cover: terminal
shot:
  src: /projects/strata/strata-overview.webp
  alt: "El terminal Strata en escritorio: gráfico de precio con una orden abierta como línea, libro de órdenes con barras de profundidad y el ticket de orden con una frase que describe lo que hará la orden."
  note: "Prototipo de concepto con datos de mercado simulados. Strata es un exchange ficticio."
fold: [3, 6, 7, 8, 9]
featured: true
order: 5.5
kind: side-project
discipline: [product, visual]
tldr:
  - "Las pantallas de trading profesional están hechas para ir rápido, y los errores caros vienen de serie: un cero de más en la cantidad, un precio límite que cruza el spread y se ejecuta al momento, una dirección que solo se distingue por rojo y verde."
  - "Diseñé un concepto de terminal para BTC/CHF donde la seguridad está dentro del ticket de orden y no en un diálogo: lenguaje claro, comprobaciones graduadas con arreglo en un clic y un sistema de componentes para datos densos en tiempo real."
  - "Un prototipo funcional con siete comprobaciones antes de operar, dos densidades y una paleta apta para daltonismo, más un plan de pruebas con las medidas que lo demostrarían. Todavía no se ha probado con traders."
metrics:
  - value: "7"
    label: "comprobaciones antes de operar en el ticket"
    method: "Contadas en el prototipo: saldo, distancia al mercado, cruce del spread, conflictos con post only, profundidad del libro, tamaño de la orden y reserva"
  - value: "0"
    label: "diálogos de confirmación hasta la orden"
    method: "Los avisos aparecen en el ticket mientras escribes; solo un precio a un 10% o más del mercado pide una casilla extra"
  - value: "2 × 2"
    label: "densidades y paletas de color"
    method: "Filas compactas y cómodas; verde y rojo o azul y naranja, siempre con flechas y signos"
links:
  - label: "Abrir el prototipo"
    href: https://campecha.com/prototypes/strata/
---

## De un vistazo

<dl class="glance">
<div><dt>Producto</dt><dd>Un concepto de terminal profesional de trading al contado en un exchange suizo ficticio, BTC/CHF, con un prototipo programado sobre datos simulados. Todavía no probado con traders.</dd></div>
<div><dt>Para quién</dt><dd>Traders activos que hacen varias órdenes al día y conocen el vocabulario: límite, spread, maker y taker.</dd></div>
<div><dt>Mi papel</dt><dd>Definición del problema, investigación, diseño de interacción y visual, el sistema de componentes y un prototipo funcional.</dd></div>
</dl>

## El problema

En una pantalla de trading, el camino más rápido es también el más peligroso. Un error de «fat finger» es una orden mucho mayor de lo que se quería, del instrumento equivocado o a un precio equivocado, y puede costar millones a una empresa en segundos. Los exchanges y los brokers ya se protegen en el backend: Cboe, por ejemplo, rechaza órdenes límite con un precio demasiado agresivo respecto al mejor precio de compra y venta, con límites en porcentaje y en importe que fija el cliente.

La interfaz casi nunca lleva esa protección hasta la persona que escribe. En los terminales profesionales se repiten tres patrones:

- **Mecánicas que no se ven.** Una compra límite por encima del precio actual, sin post only, cruza el spread y se ejecuta al momento como una orden a mercado, con la comisión de taker. La regla está en los centros de ayuda; el ticket no lo dice mientras escribes.
- **Seguridad añadida a posteriori.** Existen protecciones útiles, como bloquear un segundo clic durante unos segundos o vaciar la cantidad tras una orden, pero suelen estar en ajustes desactivados por defecto.
- **La dirección solo por color.** El rojo y el verde indican compra y venta, subida y bajada, y ganancia y pérdida. Entre personas de origen norteuropeo, cerca de uno de cada doce hombres tiene una deficiencia de visión del rojo y el verde, y leen la misma pantalla.

## Principios de diseño

1. **La velocidad sigue siendo lo normal.** Ningún diálogo entre el trader y una orden normal. La protección aparece solo cuando la orden es inusual.
2. **Decir con palabras lo que va a pasar.** Cada orden se repite como una frase antes de enviarla: «Comprar 0,15 BTC a un máximo de 60.125 CHF. Espera en el libro hasta que se ejecute.»
3. **Graduar el riesgo.** Información, aviso y bloqueo se ven distintos y piden un esfuerzo distinto. Solo un bloqueo desactiva el botón.
4. **Arreglar, no solo señalar.** Cada aviso ofrece el arreglo al lado: hacerla post only, usar el máximo, mover el precio.
5. **Nunca solo color.** Cada dirección lleva una flecha y un signo, y la paleta puede cambiar a azul y naranja.

## Decisiones y trade-offs

**1. Comprobaciones dentro del ticket, no un diálogo de confirmación.**
*Lo que cedo:* El ticket crece cuando algo va mal y el diseño se mueve. *Lo que gano:* El trader ve el problema mientras escribe, en el sitio donde puede arreglarlo, y una orden normal no necesita ningún clic extra.

**2. Un bloqueo solo a partir del 10% del mercado.**
*Lo que cedo:* Una orden entre un 3% y un 10% de distancia puede pasar solo con un aviso. *Lo que gano:* Los avisos son lo bastante raros como para leerse. Entre el 3% y el 10% el ticket explica el coste en francos; a partir del 10% el trader marca «Lo entiendo» antes de que se active el botón.

**3. Hacer clic en el libro rellena el precio, nunca envía una orden.**
*Lo que cedo:* Un paso más que las escaleras de un clic que prefieren algunas mesas. *Lo que gano:* El libro se puede explorar sin riesgo. Las órdenes propias se marcan en el libro y se dibujan en el gráfico, para que nunca se pierdan entre otros niveles.

**4. Un sistema de componentes con dos densidades.**
*Lo que cedo:* Cada componente se diseña y se prueba dos veces, con filas de 22 y 28 píxeles. *Lo que gano:* El mismo terminal sirve a un trader con cuatro pantallas y a alguien en un portátil que necesita objetivos más grandes, sin un producto aparte.

## El ticket de orden

<div class="compare">
  <figure>
    <img src="/projects/strata/strata-risk.webp" alt="El ticket de orden con una compra límite un 12% por encima del mejor precio de venta: un bloqueo en rojo, un aviso en amarillo de que la orden cruza el spread y una casilla de confirmación antes del botón." loading="lazy" decoding="async" />
    <figcaption class="compare-note">Un precio un 12% por encima del mercado. El ticket dice lo que costaría en francos y pide una confirmación explícita.</figcaption>
  </figure>
  <figure>
    <img src="/projects/strata/strata-cross.webp" alt="El ticket de orden con una compra límite justo por encima del mejor precio de venta: un aviso en amarillo de que se ejecuta al momento con la comisión de taker, con un botón para hacerla post only." loading="lazy" decoding="async" />
    <figcaption class="compare-note">Un precio límite que cruza el spread. Un clic la convierte en post only, y espera en el libro con la comisión de maker.</figcaption>
  </figure>
</div>

El ticket mantiene el orden habitual: lado, tipo, precio, cantidad y opciones. Debajo de los campos se añaden tres cosas.

- **Una frase.** La orden en palabras claras, con el total y la comisión estimada. Las comisiones de maker y taker cambian según la situación, así que la frase dice cuál se aplica.
- **Comprobaciones.** Saldo, distancia al mejor precio, cruce del spread, conflictos con post only, profundidad del libro en órdenes a mercado, tamaño inusual y una reserva opcional. Cada comprobación es una línea, con el arreglo cuando lo hay.
- **Después del clic.** El botón se bloquea 1,5 segundos y la cantidad se vacía, para que la misma orden no salga dos veces por accidente. Un aviso confirma la orden con la opción de cancelarla al lado.

## El libro y el gráfico

El libro de órdenes muestra la profundidad como barras detrás de cada nivel, agrupa los precios de 1 a 50 francos e indica el spread en francos y en porcentaje. Hacer clic en un nivel rellena el precio límite y lleva el foco a la cantidad, que es la siguiente decisión. Las órdenes abiertas aparecen como un punto en el libro y como una línea discontinua con etiqueta en el gráfico.

## Un sistema para datos densos

![El terminal en densidad cómoda con la paleta azul y naranja y una orden de compra abierta en el gráfico.](/projects/strata/strata-safe.webp "El mismo terminal en densidad cómoda y con la paleta apta para daltonismo. La dirección se sigue leyendo por las flechas y los signos.")

- **Números tabulares** en cada precio y cantidad, para que las columnas se alineen y los cambios no muevan el diseño.
- **Tokens de dirección** para subida y bajada, con fondos para las barras de profundidad. Cambiar la paleta cambia cuatro tokens, no cada componente.
- **Tokens de fila** de 22 y 28 píxeles que controlan a la vez el libro, las tablas y los márgenes.
- **Tokens de estado** para información, aviso y bloqueo, separados de la dirección, para que un aviso nunca se confunda con una venta.

## En el móvil

<div class="compare">
  <figure>
    <img src="/projects/strata/strata-mobile.webp" alt="El terminal en el móvil: pestañas de gráfico, operar y órdenes, con el ticket de orden primero." loading="lazy" decoding="async" />
    <figcaption class="compare-note">En el móvil el ticket va primero y después el libro. El gráfico pasa a su propia pestaña, porque en una pantalla pequeña es contexto, no la tarea.</figcaption>
  </figure>
</div>

## Cómo lo probaría

El concepto todavía no se ha probado con traders. Este es el plan que seguiría antes de hablar de resultados:

- **Sesiones moderadas** con seis a ocho traders de cripto activos, cada uno con una serie de órdenes que incluye un cero de más preparado y un precio límite que cruza el spread.
- **Qué medir:** errores que llegan al mercado, tiempo para hacer una orden normal frente a un terminal de referencia y cuántas veces se ignora cada aviso.
- **En producción:** órdenes canceladas en los diez segundos siguientes, como señal de error, y la tasa de avisos ignorados por comprobación, para quitar las que solo hacen ruido.

## Lo que aprendí

Lo más difícil no fueron los avisos, sino cuántos poner. Un terminal que avisa de todo enseña a los traders a ignorarlo, así que la mayor parte del trabajo fue decidir qué se queda en silencio. Escribir la orden como una frase también resultó ser una herramienta de diseño: cuando la frase sonaba rara, la lógica de la orden casi siempre lo era también.
