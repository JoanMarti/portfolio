---
title: Hub de exploración de Coches.net
headline: De una visita a compradores que vuelven
summary: Un espacio personal que recuerda lo que cada comprador estaba mirando (búsquedas guardadas, favoritos y comparaciones) y le devuelve a ello.
client: Coches.net (Adevinta)
sector: Marketplace de automoción
year: "2017 a 2019"
role: "Senior UI/UX Designer, User Growth and Retention"
team: Product owner, equipo de desarrollo y analítica
duration: "2 años"
tools: [Adobe Analytics, Figma, Tests de guerrilla, Tests A/B]
cover: loop
shot:
  src: /projects/coches-net/home-v2-desktop.webp
  alt: "La home de Coches.net en escritorio con accesos grandes a cada listado ya filtrado."
fold: [2, 3]
featured: true
order: 5
tldr:
  - En Coches.net los compradores buscaban, miraban un anuncio y se iban. Comprar un coche lleva semanas de comparar, pero la plataforma les hacía empezar de cero en cada visita.
  - Diseñé un hub de exploración en la navegación principal que reúne búsquedas guardadas, favoritos, comparaciones y recomendaciones personales, y lo validé con tests de guerrilla y un test A/B por fases.
  - Los usuarios únicos crecieron un 210%, el tiempo medio de sesión pasó de 50 a 90 segundos y los leads para concesionarios subieron un 25%.
metrics:
  - value: "+210%"
    label: usuarios únicos
    method: Test A/B frente a un grupo de control en Adobe Analytics  # TODO: confirm section or platform level
  - value: "50 s → 90 s"
    label: tiempo medio de sesión (+80%)
    method: Test A/B, Adobe Analytics
  - value: "+25%"
    label: leads generados
    method: Eventos de lead enviados a concesionarios, test A/B
  - value: "+35%"
    label: uso de favoritos
    method: Seguimiento de eventos en Adobe Analytics
---

## El problema

Coches.net tenía muchos anuncios y un buscador que la gente usaba. El problema no era de usabilidad, era de **crecimiento**. Comprar un coche lleva muchas sesiones, pero cada visita empezaba de cero: buscar, abrir un anuncio, irse. Descubrir, comparar y volver no estaban pensados en ninguna parte.

### La home de la que partí

Así era la home cuando llegué. Antes de mirar ningún dato, apunté lo que creía que impedía a la gente encontrar un coche y volver. Cada punto se convirtió en una hipótesis que comprobar en los datos.

<figure class="annotated" aria-label="Home antes del rediseño, con cinco problemas marcados"><div class="ann-img"><div class="ann-box"><img src="/projects/coches-net/home-before.webp" alt="La home anterior de Coches.net: una gran foto de carretera con un buscador de marca, modelo y precio máximo, pestañas para segunda mano, Km 0 y nuevos, un enlace a mi cuenta y debajo una fila de coches baratos sugeridos." loading="lazy" /><span class="ann-n" style="left:19.9%;top:33.6%">1</span><span class="ann-n" style="left:45.9%;top:25.3%">2</span><span class="ann-n" style="left:51.0%;top:48.6%">3</span><span class="ann-n" style="left:75.5%;top:65.8%">4</span><span class="ann-n" style="left:70.6%;top:5.8%">5</span></div></div><ol class="ann-list"><li><strong>Una sola entrada, y pide un modelo</strong> La única entrada era un buscador que pedía marca y modelo. Quien todavía no sabía qué modelo quería no tenía por dónde empezar, y encaja con lo que mostraron después los datos: la mayoría solo miraba las marcas más conocidas.</li><li><strong>La intención de compra, escondida en pestañas pequeñas</strong> Segunda mano, Km 0 y nuevos estaban en pestañas oscuras encima del buscador. El tipo de coche era la primera decisión y la más fácil de pasar por alto.</li><li><strong>Una foto grande, sin contenido</strong> La mitad de la primera pantalla era una carretera. Quien llegaba desde un buscador con una intención clara aterrizaba en una página genérica y tenía que empezar de cero.</li><li><strong>Sugerencias que no sabían nada del visitante</strong> «Te puede interesar» mostraba coches baratos al azar. Nada reflejaba lo que la persona había buscado o abierto antes.</li><li><strong>Sin memoria entre visitas</strong> Las búsquedas guardadas y los favoritos estaban escondidos detrás de la cuenta. Cada visita empezaba de cero, aunque comprar un coche lleva semanas.</li></ol></figure>

De ahí salieron dos hipótesis. A la gente le cuesta encontrar un coche porque la home pide un modelo antes de ayudarle a elegir. Y no vuelve porque nada de lo que hizo le está esperando. La primera llevó a la nueva home y la segunda al hub.

## Primero los datos, después el diseño

Empecé con Adobe Analytics (duración de las sesiones, uso de funciones, dispositivos, recorridos, favoritos y puntos de abandono) para fijar una línea base de comportamiento:

- El **65%** de los usuarios solo miraba las marcas más populares.
- El **80%** interactuaba más con contenido personalizado.
- El **60%** volvía a menudo a los coches que había guardado.
- El **85%** quería comparar coches.

Coches.net era una empresa data driven: producto, marketing e ingeniería decidían con números, y diseño tenía que ganarse su sitio de la misma forma. Trabajaba en Adobe Analytics cada semana, montando mis propias vistas de recorridos, puntos de entrada y segmentos por dispositivo para encontrar los patrones que merecía la pena diseñar, y acordaba la métrica de éxito con producto antes de que existiera una sola pantalla.

![Workspace de Adobe Analytics con páginas principales, visitas y visitantes únicos](/projects/coches-net/adobe-analytics.webp "Un workspace típico de Adobe Analytics: páginas principales, visitas y visitantes únicos, segmentados por dispositivo. Vista ilustrativa con datos de ejemplo.")

Después hice entrevistas, tests de usabilidad, encuestas y un análisis de la competencia para entender el porqué. El patrón estaba claro. Los compradores querían continuidad entre sesiones. Necesitaban comparar y volver a mirar para sentirse seguros, y valoraban las plataformas que se acordaban de ellos.

Eso cambió el planteamiento:

> La retención no era un problema de búsqueda. Era un problema de memoria.

## Primer paso: una home que reparte

Antes del hub, la home tenía que llevar mejor a cada persona a su sitio. La mayoría de las visitas llegaban desde buscadores y aterrizaban en una página genérica que mandaba a todos al mismo formulario de búsqueda.

Junto al equipo de SEO rediseñé la primera versión de la home como una parrilla de accesos grandes, uno por cada forma de comprar: segunda mano, coches nuevos, Km 0, garantía superior, motos, vehículos industriales y pruebas. Cada acceso respondía a una intención de búsqueda que la gente ya tenía, así el tráfico de buscadores llegaba a los anuncios en menos pasos y cada usuario entraba directamente en la sección que le encajaba, en lugar de empezar con una búsqueda vacía.

Además daba una señal más clara a la analítica: la sección que elegía cada visitante se convertía en el primer contexto sobre el que el hub podría construir después.

![La primera versión de la nueva home de Coches.net en un portátil, con accesos grandes por intención de compra](/projects/coches-net/home-v1.webp "La primera versión de la nueva home: un acceso grande por cada intención de compra, diseñada con SEO para que el tráfico de buscadores llegara a los anuncios y cada usuario entrara directamente en su sección.")

La segunda versión convirtió los accesos en el centro de la navegación: cada bloque abre un listado ya filtrado, como segunda mano, Km 0, seminuevos o industriales, así el visitante llega a resultados en lugar de a un buscador vacío. Añadió además una entrada clara para quien vende su coche. En móvil, los mismos accesos ocupan una cuadrícula compacta arriba del todo, antes que cualquier otro contenido.

<figure class="devices"><div class="dev-d"><p class="dev-l">Escritorio</p><img src="/projects/coches-net/home-v2-desktop.webp" alt="Home de escritorio con accesos a coches de segunda mano, Km 0, vender tu coche, mejores ofertas, seminuevos, pruebas y novedades, industriales y todo sobre Coches.net." loading="lazy" /></div><div class="dev-m"><p class="dev-l">Móvil</p><img src="/projects/coches-net/home-v2-mobile.webp" alt="Home móvil con los mismos accesos en una cuadrícula compacta." loading="lazy" /></div><figcaption>Versión 2 de la home: navegación por intención de compra, con un acceso grande a cada listado ya filtrado.</figcaption></figure>

## La solución

Un nuevo hub de exploración, integrado en la navegación principal, que reúne:

- búsquedas guardadas,
- favoritos,
- recomendaciones personales,
- herramientas de comparación,
- contenido relevante y accesos directos al perfil.

En lugar de obligar a los compradores a empezar de nuevo en cada visita, la plataforma retoma donde lo dejaron. El comportamiento buscado pasó de **buscar e irse** a **buscar, explorar, comparar, volver y contactar con el concesionario**.

## Decisiones clave

**Un hub, no otra funcionalidad más.** Los favoritos y las búsquedas guardadas ya existían, pero estaban dispersos. Al reunirlos, los compradores tuvieron un lugar al que volver y el producto ganó un espacio para las recomendaciones.

**Modular y dentro de la plataforma existente.** El hub tenía que encajar en la arquitectura y el sistema de interfaz que ya existían, pensado primero para móvil y sin perjudicar el rendimiento ni el SEO. Lo diseñé como módulos que podían publicarse y medirse por separado.

**Probar en pequeño y luego escalar.** Tests de guerrilla con cinco a ocho usuarios por ronda para validar los flujos, y después un test A/B diseñado con el product owner: objetivos, tamaño de la muestra, métricas de éxito y fases de despliegue. Una muestra del 5% no bastaba para tener confianza estadística, así que la fuimos ampliando poco a poco.

## Resultados

- **+210%** de usuarios únicos
- Tiempo medio de sesión de **50 segundos a 1 minuto y 30** (+80%)
- **+25%** de leads para concesionarios
- **+35%** de uso de favoritos, con más visitas recurrentes y más interacción con el contenido

## Por qué funcionó

La gente no vuelve a las plataformas. Vuelve a su progreso. Guardar intenciones, preferencias y comparaciones mantuvo el impulso de los compradores, y ese impulso es lo que convierte una visita en un lead.
