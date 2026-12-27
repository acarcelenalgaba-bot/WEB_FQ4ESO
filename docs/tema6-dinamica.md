# Tema 6: Dinámica cotidiana: gravitación y presión

**Te proponemos un reto**

¿Es posible diseñar un mecanismo para que el agua salga por un agujero solo cuando nosotros decidamos? Necesitas una botella de plástico de agua mineral, una pajita y agua.

1. Con un punzón, haz un agujero en el tapón de la botella para que la pajita entre por él sin que quede ninguna holgura.
2. Haz otro agujero en el lateral de la botella, de tal modo que, al meter la pajita por el agujero del tapón, su extremo inferior quede por debajo de este agujero lateral.
3. Tapa el agujero lateral con el dedo. Llena la botella de agua, pon el tapón y mete la pajita, dejando su extremo inferior por encima del agujero lateral.
4. Quita el dedo del agujero lateral y observa lo que pasa. ¿Sale el agua por el agujero?
5. Ahora baja la pajita para que su extremo quede por debajo del agujero lateral. ¿Sale ahora el agua?
6. A continuación, súbete a una silla. Llena la botella de agua y quita la pajita. Suelta la botella y observa si sale agua mientras está cayendo.

Los puntos 4 y 5 se explican empleando la física de fluidos y, en el punto 6, la clave está en la gravitación. Estos contenidos los estudiarás en esta unidad.

---

## 1. Una ley física fascinante

En el año 1687 se publicó una de las leyes físicas más importantes de la historia de la ciencia: la ley de la gravitación universal. 

<div style="background-color: #e6f7ff; border-left: 5px solid #1890ff; padding: 12px 16px; border-radius: 4px; color: #000000;">
La <strong>ley de la gravitación universal</strong> establece que las masas se atraen entre sí con una fuerza cuyo valor se calcula como:
$$ F = G \frac{m_1 \cdot m_2}{r^2} $$
Donde $G$ es la constante universal, $m_1$ y $m_2$ son las masas de los cuerpos y $r$ es la distancia entre ellos.
</div>

### A. La unificación de la mecánica terrestre y celeste {: .caja-subtitulo #no-toc}

La ley de la gravitación universal es la primera ley física con ese apellido: *universal*. Es decir, válida en todo el universo. Hasta entonces se pensaba que los sucesos de la Tierra y los movimientos planetarios eran independientes. La gravitación universal explica tanto la caída de los cuerpos como el motivo por el que los planetas se mueven tal y como lo describieron Galileo y Kepler.

![La gravedad actúa sobre una persona que salta y sobre la Luna](imagenes/tema06/gravedad.png){ style="display: block; margin: 0 auto; width: 45%; height: auto;" }

### B. De Newton a Einstein {: .caja-subtitulo #no-toc}

En 1915, Albert Einstein publicó su teoría de la relatividad general, que deja de considerar la gravitación como una fuerza para entenderla como una consecuencia de la geometría del espacio-tiempo del universo. Empleando la relatividad general, nuestras naves han visitado todos los planetas del sistema solar.

![Albert Einstein](imagenes/tema06/einstein.png){ style="display: inline-block; vertical-align: middle; width: 25%; height: auto;" }
![Sistema solar](imagenes/tema06/sistema_solar.png){ style="display: inline-block; vertical-align: middle; width: 45%; height: auto;" }
{: style="text-align: center;" }

---

## 2. La ley de la gravitación universal

La expresión vectorial completa de la ley es:

$$ \vec{F} = -G \frac{m_1 \cdot m_2}{r^2} \vec{u}_r $$

El sentido de la fuerza y el del vector unitario son opuestos (indicado por el signo menos), lo que significa que la fuerza gravitatoria es siempre atractiva.

![Fuerza gravitatoria y vector unitario entre dos cuerpos](imagenes/tema06/ley_gravitacion.png){ style="display: block; margin: 0 auto; width: 55%; height: auto;" }

<div style="background-color: #e6f7ff; border-left: 5px solid #1890ff; padding: 12px 16px; border-radius: 4px; color: #000000;">
<strong>Enunciado de la ley:</strong> Dos masas cualesquiera del universo ejercen mutuamente una fuerza atractiva directamente proporcional al producto de estas masas e inversamente proporcional al cuadrado de la distancia entre ellas.
<br><br>
La constante de gravitación universal en el SI es: $G = 6,67 \cdot 10^{-11} \text{ N}\cdot\text{m}^2\cdot\text{kg}^{-2}$
</div>

### A. Módulo de la fuerza gravitatoria {: .caja-subtitulo #no-toc}

**Ejemplo resuelto:**

1. Calcula la fuerza gravitatoria entre la Tierra y un sofá de 20 kg, y entre este sofá y una lámpara de 3 kg separada 2 m.

    * **Solución:**

        * Tierra-sofá: $F = 6,67 \cdot 10^{-11} \frac{6 \cdot 10^{24} \cdot 20}{(6,37 \cdot 10^6)^2} = 197 \text{ N}$
        * Sofá-lámpara: $F = 6,67 \cdot 10^{-11} \frac{20 \cdot 3}{2^2} = 1 \cdot 10^{-9} \text{ N}$ (despreciable).

![Fuerzas Sol-Tierra, Tierra-sofá y sofá-lámpara](imagenes/tema06/fuerzas_sofa.png){ style="display: block; margin: 0 auto; width: 80%; height: auto;" }

### B. Aceleración de la gravedad y peso {: .caja-subtitulo #no-toc}

La aceleración de la gravedad ($g$) es la aceleración que adquiere un cuerpo por estar sometido a la acción de una fuerza gravitatoria. Su valor no depende de la masa del cuerpo atraído.

$$ g = G \frac{M_{Tierra}}{(R_{Tierra} + h)^2} $$

A nivel del mar, $g \approx 9,8 \text{ m}\cdot\text{s}^{-2}$. A partir de este valor se define el peso.

<div style="background-color: #e6f7ff; border-left: 5px solid #1890ff; padding: 12px 16px; border-radius: 4px; color: #000000;">
Se denomina <strong>peso</strong> de un cuerpo a la fuerza con la que la Tierra atrae a ese cuerpo. Es una fuerza de dirección vertical, sentido hacia abajo y módulo:
$$ P = m \cdot g $$
</div>

![Peso de una pelota situada a una altura h](imagenes/tema06/peso.png){ style="display: block; margin: 0 auto; width: 35%; height: auto;" }

### C. Dinámica de la fuerza gravitatoria {: .caja-subtitulo #no-toc}

La fuerza de la gravedad origina movimientos verticales (caída libre) y movimientos orbitales.

![Paracaidista en caída libre](imagenes/tema06/caida_libre.png){ style="display: block; margin: 0 auto; width: 45%; height: auto;" }

**Movimiento orbital:**
Se produce cuando un cuerpo posee una velocidad inicial perpendicular a la fuerza de la gravedad. Igualando la fuerza gravitatoria y la fuerza centrípeta:

![Movimiento orbital: fuerza gravitatoria, aceleración centrípeta y velocidad](imagenes/tema06/movimiento_orbital.png){ style="display: block; margin: 0 auto; width: 45%; height: auto;" }

$$ G \frac{M \cdot m}{R_{orbita}^2} = m \frac{v^2}{R_{orbita}} \implies v = \sqrt{\frac{G \cdot M}{R_{orbita}}} $$

El periodo orbital ($T$) se calcula como $T = \frac{2 \pi R_{orbita}}{v}$, de donde se deduce la 3ª Ley de Kepler: $T^2 = \frac{4 \pi^2 R_{orbita}^3}{G \cdot M}$.

---

## 3. ¿Para qué sirven los satélites artificiales?

Los satélites artificiales son uno de los mayores logros de la ciencia. Se mantienen en órbita gracias a la ley de gravitación universal.

* **Observación y cartografía:** Fotografían el planeta para estudiar tormentas, corrientes marinas, etc.
* **Comunicaciones y GPS:** Satélites geoestacionarios (periodo de 24 h) que orbitan a 35.870 km de altura.
* **Investigación:** Como la Estación Espacial Internacional (ISS), que orbita a 400 km de altura en condiciones de microgravedad.

![Los Alpes fotografiados por un satélite Landsat](imagenes/tema06/satelite_observacion.png){ style="display: inline-block; vertical-align: middle; width: 31%; height: auto;" }
![Anillo de satélites geoestacionarios](imagenes/tema06/satelites_geoestacionarios.png){ style="display: inline-block; vertical-align: middle; width: 19%; height: auto;" }
![Órbitas de los satélites GPS](imagenes/tema06/satelites_gps.png){ style="display: inline-block; vertical-align: middle; width: 25%; height: auto;" }
![Estación Espacial Internacional](imagenes/tema06/iss.png){ style="display: inline-block; vertical-align: middle; width: 16%; height: auto;" }
{: style="text-align: center;" }

---

## 4. Presión

La presión es una magnitud escalar que combina los conceptos de fuerza y superficie.

<div style="background-color: #e6f7ff; border-left: 5px solid #1890ff; padding: 12px 16px; border-radius: 4px; color: #000000;">
La <strong>presión</strong> se define como el cociente entre la fuerza aplicada y la superficie sobre la que se aplica:
$$ P = \frac{F}{S} $$
Su unidad en el SI es el <strong>Pascal (Pa)</strong>: $1 \text{ Pa} = 1 \text{ N/m}^2$.
</div>

**Ejemplo resuelto:**

10\. ¿Por qué los esquíes te permiten deslizarte por la nieve sin hundirte?

* **Solución:** Un esquiador de 60 kg (588 N) con botas ($0,02 \text{ m}^2$) ejerce $29.400 \text{ Pa}$. Con esquíes ($1 \text{ m}^2$) ejerce $588 \text{ Pa}$. Los esquíes reparten el peso, generando una presión mucho menor.

![Esquiador sobre la nieve](imagenes/tema06/esquiador.png){ style="display: block; margin: 0 auto; width: 35%; height: auto;" }

---

## 5. El principio fundamental de la hidrostática

Relaciona la presión en un punto de un fluido con la profundidad a la que se encuentra.

<div style="background-color: #e6f7ff; border-left: 5px solid #1890ff; padding: 12px 16px; border-radius: 4px; color: #000000;">
La presión en un punto del interior de un fluido se calcula como el producto de la densidad del fluido por la profundidad y por la gravedad:
$$ P = d_{fluido} \cdot h \cdot g $$
</div>

![Columna de agua de altura h](imagenes/tema06/columna_agua.png){ style="display: inline-block; vertical-align: middle; width: 25%; height: auto;" }
![Presión del agua y espesor de una presa](imagenes/tema06/presa.png){ style="display: inline-block; vertical-align: middle; width: 50%; height: auto;" }
{: style="text-align: center;" }

### A. Vasos comunicantes y el sifón {: .caja-subtitulo #no-toc}

* **Vasos comunicantes:** Un líquido en reposo en recipientes comunicados alcanza el mismo nivel en todos ellos, independientemente de su forma (paradoja hidrostática).
* **El sifón:** Dispositivo para trasvasar líquidos usando un tubo en forma de U invertida, aprovechando la diferencia de alturas y la presión atmosférica.

![Abastecimiento de agua mediante vasos comunicantes](imagenes/tema06/vasos_comunicantes.png){ style="display: block; margin: 0 auto; width: 50%; height: auto;" }

![Funcionamiento del sifón](imagenes/tema06/sifon.png){ style="display: block; margin: 0 auto; width: 90%; height: auto;" }

---

## 6. El principio de Arquímedes

Cuantifica las consecuencias de la fuerza que las moléculas de un fluido ejercen sobre un cuerpo sumergido.

<div style="background-color: #e6f7ff; border-left: 5px solid #1890ff; padding: 12px 16px; border-radius: 4px; color: #000000;">
<strong>Principio de Arquímedes:</strong> Todo cuerpo sumergido en un fluido experimenta una fuerza vertical y hacia arriba denominada <strong>empuje (E)</strong>, cuyo módulo corresponde al peso del fluido desalojado:
$$ E = d_{fluido} \cdot V_{sumergido} \cdot g $$
</div>

![Origen del empuje: presiones sobre un cuerpo sumergido](imagenes/tema06/arquimedes.png){ style="display: block; margin: 0 auto; width: 90%; height: auto;" }

### A. Flotabilidad {: .caja-subtitulo #no-toc}

* Si $P > E$ (o $d_{cuerpo} > d_{fluido}$): El cuerpo se **hunde**.
* Si $P = E$ (o $d_{cuerpo} = d_{fluido}$): El cuerpo queda en **equilibrio** sumergido.
* Si $P < E$ (o $d_{cuerpo} < d_{fluido}$): El cuerpo **flota**, emergiendo hasta que $P = E$.

![El cuerpo se hunde: el peso es mayor que el empuje](imagenes/tema06/se_hunde.png){ style="display: inline-block; vertical-align: middle; width: 21%; height: auto;" }
![El cuerpo queda en equilibrio: peso igual al empuje](imagenes/tema06/en_equilibrio.png){ style="display: inline-block; vertical-align: middle; width: 25%; height: auto;" }
![El cuerpo flota](imagenes/tema06/flota.png){ style="display: inline-block; vertical-align: middle; width: 25%; height: auto;" }
{: style="text-align: center;" }

---

## 7. El principio de Pascal

Explica cómo responde un líquido cuando se ejerce presión sobre él.

<div style="background-color: #e6f7ff; border-left: 5px solid #1890ff; padding: 12px 16px; border-radius: 4px; color: #000000;">
<strong>Principio de Pascal:</strong> La presión ejercida sobre un fluido incompresible situado en un recipiente cerrado se transmite con igual intensidad en todas las direcciones y puntos del fluido.
<br><br>
Aplicación en la <strong>prensa hidráulica</strong>:
$$ \frac{F_1}{A_1} = \frac{F_2}{A_2} \implies F_2 = F_1 \frac{A_2}{A_1} $$
</div>

![Prensa hidráulica](imagenes/tema06/prensa_hidraulica.png){ style="display: block; margin: 0 auto; width: 55%; height: auto;" }

Esto permite obtener grandes fuerzas aplicando fuerzas moderadas (ej. frenos de coches, elevadores hidráulicos).

![Elevador hidráulico de coches](imagenes/tema06/elevador_hidraulico.png){ style="display: inline-block; vertical-align: middle; width: 22%; height: auto;" }
![Freno de disco hidráulico de una bicicleta](imagenes/tema06/freno_disco.png){ style="display: inline-block; vertical-align: middle; width: 35%; height: auto;" }
{: style="text-align: center;" }

---

## 8. La presión atmosférica

Corresponde a la presión ejercida por el peso de la columna de aire situada sobre una superficie. 
$1 \text{ atm} = 101.325 \text{ Pa} = 760 \text{ mmHg}$.

### A. Manómetros y barómetros {: .caja-subtitulo #no-toc}

* **Barómetro:** Mide la presión atmosférica (ej. barómetro de mercurio o aneroide).
* **Manómetro:** Mide la presión de fluidos en recipientes cerrados (ej. manómetro en U o de Bourdon).

![Barómetro de mercurio](imagenes/tema06/barometro_mercurio.png){ style="display: inline-block; vertical-align: middle; width: 40%; height: auto;" }
![Barómetro aneroide](imagenes/tema06/barometro_aneroide.png){ style="display: inline-block; vertical-align: middle; width: 50%; height: auto;" }
{: style="text-align: center;" }

![Manómetro en U](imagenes/tema06/manometro_u.png){ style="display: inline-block; vertical-align: middle; width: 33%; height: auto;" }
![Manómetro de Bourdon](imagenes/tema06/manometro_bourdon.png){ style="display: inline-block; vertical-align: middle; width: 42%; height: auto;" }
{: style="text-align: center;" }

### B. Presión y meteorología {: .caja-subtitulo #no-toc}

Los mapas de isobaras (líneas de igual presión) son fundamentales para la predicción del tiempo:

* **Anticiclones (A):** Zonas de altas presiones. Tiempo estable y despejado.
* **Borrascas (B):** Zonas de bajas presiones. Atraen vientos y frentes, causando tiempo inestable y precipitaciones.

![Mapa de isobaras con borrascas, frentes y un anticiclón](imagenes/tema06/isobaras_borrasca.png){ style="display: inline-block; vertical-align: middle; width: 36%; height: auto;" }
![Mapa de isobaras con un anticiclón sobre las islas británicas](imagenes/tema06/isobaras_anticiclon.png){ style="display: inline-block; vertical-align: middle; width: 54%; height: auto;" }
{: style="text-align: center;" }

---

## Actividades y Proyectos

### Situación de aprendizaje: Consigue un sistema solar a escala {: .caja-subtitulo #no-toc}

Construiréis una gran maqueta a escala de nuestro sistema solar para comprender sus enormes dimensiones. 

![Planetas del sistema solar](imagenes/tema06/planetas_alineados.png){ style="display: block; margin: 0 auto; width: 80%; height: auto;" }

* **Escala de distancias:** $1:10^{11}$ (1 cm = 1 millón de km).
* **Escala de tamaños:** $1:5 \cdot 10^8$ (1 cm = 5.000 km).
* **Tarea:** Incluir fichas con la gravedad, peso de un objeto, velocidad orbital y presión atmosférica de cada planeta.

### Laboratorio: Ecuación fundamental de la hidrostática {: .caja-subtitulo #no-toc}

**Objetivo:** Comprobar cuantitativamente la ecuación $P = d \cdot h \cdot g$.

**Procedimiento:** Se utiliza un tubo de vidrio con un tapón de goma EVA. Se sumerge en agua y se añade etanol coloreado en su interior hasta que el tapón se desprende, comparando las alturas teóricas y experimentales.

![Tubo con etanol coloreado sumergido en una probeta](imagenes/tema06/practica_hidrostatica.png){ style="display: block; margin: 0 auto; width: 28%; height: auto;" }

---

### **Actividades de repaso rápido** {: .caja-subtitulo #no-toc}

<table>
 <tr>
 <td>1. Calcula la fuerza gravitatoria entre dos camiones de 6000 kg separados 20 cm.</td>
 <td>2. ¿Cuál sería tu peso en la superficie de Júpiter? ($M = 1,9 \cdot 10^{27}$ kg, $R = 71500$ km)</td>
 </tr>
 <tr>
 <td>3. Calcula la presión que ejerce un envase de leche apoyado sobre cada una de sus caras.</td>
 <td>4. ¿A qué profundidad del mar soportaría un bidón una presión de $5 \cdot 10^5$ Pa?</td>
 </tr>
 <tr>
 <td>5. Calcula el volumen sumergido de un cubito de hielo de 5 cm de lado en agua.</td>
 <td>6. ¿Qué fuerza hay que aplicar en una prensa hidráulica para levantar 600 kg?</td>
 </tr>
</table>