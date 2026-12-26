# 🏭 Fabricación del libro físico

> Guía sobre cómo un archivo digital se convierte en un objeto impreso: papel, tintas, sistemas de impresión, encuadernación, acabados e imposición.
> Está pensada para quien especifica, cotiza o supervisa una impresión (editor, productor, diseñador, autor que se autoedita) y necesita decidir con criterio técnico.

## 🧭 Por qué importa

Un libro puede estar bien escrito y bien diseñado, y aun así fallar en la imprenta: color que no coincide, lomo mal calculado, papel que transparenta, cuadernillos que no abren. La fabricación concentra el mayor costo variable del libro y es la etapa donde un error ya no se corrige con una actualización. Entender el proceso permite pedir cotizaciones comparables, anticipar defectos y negociar sin depender de la intuición del proveedor.

## 🧩 Conceptos clave

| Término | Definición | Error común |
|---|---|---|
| Gramaje | Peso del papel por metro cuadrado (g/m²). | Confundirlo con grosor: dos papeles del mismo gramaje pueden tener volúmenes distintos. |
| Volumen (mano) | Relación entre grosor y gramaje; determina cuánto abulta el bloque. | Calcular el lomo con el gramaje y no con el grosor real de la hoja. |
| CMYK | Síntesis sustractiva con cian, magenta, amarillo y negro para impresión por cuatricromía. | Entregar archivos en RGB esperando el mismo color en papel. |
| Tinta directa (Pantone y similares) | Tinta mezclada previamente, no compuesta por tramas. | Usarla en un libro de una sola tirada corta sin evaluar el costo de la plancha adicional. |
| Offset | Impresión indirecta con planchas; costo fijo de preparación alto y costo unitario bajo en tiradas altas. | Elegirlo para tirajes muy pequeños por «mejor calidad» sin comparar con digital. |
| Digital / tóner / inyección | Impresión sin plancha; costo unitario estable, admite tirada corta y datos variables. | Asumir que toda impresión digital es de calidad inferior. |
| Risografía | Impresión por esténcil con tintas planas; estética propia y tiradas pequeñas. | Pedir fidelidad fotográfica a un proceso pensado para colores planos. |
| Cuadernillo (signatura) | Pliego plegado que forma un grupo de páginas, normalmente en múltiplos de 4. | Cerrar un original con un número de páginas que desperdicia hojas o deja páginas en blanco imprevistas. |
| Imposición | Ordenar las páginas en el pliego para que, al plegar, queden en secuencia. | Hacerla a mano sin consultar la máquina y el tipo de plegado. |
| Sangrado (sangre) | Margen extra de imagen o color más allá del corte. | Dejar el fondo sin sangrado y obtener filetes blancos al guillotinar. |
| Tapa dura / rústica | Encuadernación con cubierta rígida o flexible. | Creer que la tapa dura siempre implica cosido. |
| Guardas | Hojas que unen el bloque con la tapa en libros de tapa dura. | Olvidarlas en la ficha técnica y descubrir su costo en la cotización final. |

## 🔧 Cómo se hace

1. **Definir el producto**: formato (alto × ancho), extensión estimada, interior en blanco y negro o color, tipo de encuadernación, tirada o rango de tirada.
2. **Elegir sistema de impresión**: comparar offset, digital y bajo demanda con una misma ficha técnica y tres escenarios de tirada (baja, media, alta).
3. **Elegir papel**: según uso (texto continuo, ilustrado, infantil), opacidad, volumen, color (blanco, marfil) y disponibilidad en el país del impresor.
4. **Calcular lomo y estructura**: número de páginas, grosor del papel real informado por el proveedor y tipo de encuadernación; pedir al impresor la plantilla de cubierta.
5. **Preparar archivos**: PDF según el perfil que pida la imprenta (habitualmente alguna variante de PDF/X; verificar la norma ISO vigente), fuentes incrustadas, perfiles de color, sangrado y marcas de corte.
6. **Preflight**: revisar resolución de imágenes, tintas sobrantes, sobreimpresión, texto en negro puro, márgenes de seguridad y páginas múltiplo del cuadernillo.
7. **Prueba**: solicitar prueba de color o plotter (para color) y pruebas de máquina o ejemplar blanco (para formato, papel y encuadernación).
8. **Producción y control**: revisar primeros ejemplares, comparar con la prueba aprobada y registrar tolerancias aceptadas.
9. **Recepción y devolución de defectos**: contar, muestrear y documentar con fotos antes de distribuir; aplicar la cláusula de reposición pactada.

## ⚖️ Decisiones y criterios

| Situación | Opción | Cuándo conviene | Riesgo |
|---|---|---|---|
| Tirada corta o incierta | Digital o bajo demanda | Lanzamiento de autor o microeditorial con demanda no probada | Costo unitario mayor y menos opciones de papel y acabado |
| Tirada media o alta, interior de texto | Offset | Cuando el costo unitario baja lo bastante para compensar la preparación | Capital inmovilizado en stock |
| Libro muy ilustrado en color | Offset con prueba de color | Cuando el color es parte del valor del libro | Costo y plazos mayores |
| Edición artesanal o de colección | Risografía o tintas directas | Cuando la estética es el atractivo | Poca fidelidad fotográfica, tiradas limitadas |
| Libro que se abrirá mucho (cocina, manual) | Cosido o encuadernación con apertura plana | Uso intensivo | Mayor costo de encuadernación |
| Libro de lectura ocasional | Rústica pegada (hot-melt o PUR, según la imprenta) | Mayoría de la narrativa y ensayo | Deshoje en uso intensivo o con papeles muy pesados |
| Cubierta con valor de objeto | Foil, relieve, troquel, laminado | Cuando el acabado justifica el precio de venta | Costo, plazos y fallos de registro |

## ⚠️ Errores frecuentes

- **Síntoma**: el color de cubierta sale apagado. **Causa**: archivo en RGB o perfil de color no coincide con el papel. **Corrección**: convertir con el perfil indicado por la imprenta y pedir prueba de color antes de aprobar.
- **Síntoma**: el texto cercano al lomo se pierde. **Causa**: margen interior insuficiente para la encuadernación. **Corrección**: ampliar margen de lomo en función del número de páginas y el tipo de encuadernación.
- **Síntoma**: la cubierta no calza con el lomo. **Causa**: se calculó el lomo antes de fijar el papel definitivo. **Corrección**: recalcular con el papel real y la plantilla del proveedor.
- **Síntoma**: filetes blancos en los bordes. **Causa**: sin sangrado. **Corrección**: extender fondos al menos el sangrado exigido por la imprenta.
- **Síntoma**: el papel transparenta. **Causa**: baja opacidad para una tinta densa. **Corrección**: probar un ejemplar blanco antes de elegir papel.
- **Síntoma**: cotizaciones imposibles de comparar. **Causa**: fichas técnicas distintas. **Corrección**: enviar la misma especificación y exigir desglose.

## ✅ Lista de verificación

- [ ] Ficha técnica completa (formato, extensión, papel, tintas, encuadernación, acabados, tirada).
- [ ] Al menos tres escenarios de tirada cotizados con la misma ficha.
- [ ] Páginas ajustadas a la estructura de cuadernillos del proveedor.
- [ ] Lomo calculado con el papel real.
- [ ] PDF con fuentes incrustadas, perfil de color y sangrado correctos.
- [ ] Preflight sin errores críticos.
- [ ] Prueba de color o ejemplar blanco aprobados por escrito.
- [ ] Tolerancias de color, corte y cantidad pactadas.
- [ ] Plazos de impresión, encuadernación y despacho confirmados.
- [ ] Protocolo de recepción y reclamo definido.
- [ ] Copia de archivos finales y de la prueba aprobada archivada.

## 🎓 Dónde se aprende en el programa

- [Parte 25 · Tipografía, diseño y producción física](../partes/25-tipografia-diseno-y-produccion-fisica.md): clases 25.09 a 25.21 sobre color, papel, encuadernación, acabados y preprensa.
- [Parte 20 · Construcción integral de un libro](../partes/20-construccion-integral-de-un-libro.md).
- Clases recomendadas:
  - [25.11 · Papel: tipos, gramaje y volumen](../classes/25/11/README.md)
  - [25.13 · Encuadernación: rústica, tapa dura, cosido, hot-melt](../classes/25/13/README.md)
  - [25.14 · Acabados: laminado, barniz, estampado](../classes/25/14/README.md)
  - [25.15 · Offset, digital y tirada corta](../classes/25/15/README.md)
  - [25.17 · Preprensa: sangrado, trazado y troquel](../classes/25/17/README.md)
  - [25.18 · Pruebas de color y pruebas de máquina](../classes/25/18/README.md)
  - [25.20 · Cotización y trato con imprentas](../classes/25/20/README.md)
  - [25.24 · Proyecto: especificación técnica para imprenta](../classes/25/24/README.md)

## 👥 Roles relacionados

[Gerente de producción editorial](../roles/gerente-produccion-editorial.md) · [Especialista en preprensa](../roles/especialista-preprensa.md) · [Diseñador editorial y maquetador](../roles/disenador-editorial-maquetador.md) · [Diseñador de cubiertas](../roles/disenador-cubiertas.md) · [Publisher y microeditor](../roles/publisher-microeditor.md)

## 📚 Referencias de partida

Todas deben contrastarse con su edición vigente antes de citarlas.

- Normas ISO para PDF de intercambio gráfico (familia PDF/X) y para impresión offset (familia ISO 12647): verificar edición vigente.
- Manuales y fichas técnicas del propio impresor y del fabricante de papel: son la fuente primaria para gramajes, volúmenes y tolerancias.
- Bringhurst, R., *The Elements of Typographic Style*: capítulos sobre forma de página y materialidad (verificar edición).
- Perfiles ICC publicados por organismos de la industria gráfica: verificar versión.

---
[← Documentación](README.md) · [🏠 Programa](../README.md)
