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

## **1. Una ley física fascinante**

En el año 1687 se publicó una de las leyes físicas más importantes de la historia de la ciencia: la **ley de la gravitación universal**. 

<div style="background-color: #e6f7ff; padding: 12px 16px; border-radius: 4px; color: #000000;">
La <strong>ley de la gravitación universal</strong> establece que las masas se atraen entre sí con una fuerza cuyo valor se calcula como:
<div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
    color: #000000;
">
    $$ \ce{F = G \dfrac{\ce{m_1 \cdot m_2}}{\ce{r^2}}} $$
</div>
Donde $\ce{G}$ es la constante universal, $\ce{m_1}$ y $\ce{m_2}$ son las masas de los cuerpos y $\ce{r}$ es la distancia entre ellos.
</div>

### 1.1. La unificación de la mecánica terrestre y celeste {: .caja-subtitulo #no-toc}

La ley de la gravitación universal es la primera ley física con ese apellido: *universal*. Es decir, válida en todo el universo. Hasta entonces se pensaba que los sucesos de la Tierra y los movimientos planetarios eran independientes. La gravitación universal explica tanto la caída de los cuerpos como el motivo por el que los planetas se mueven tal y como lo describieron Galileo y Kepler.

![La gravedad actúa sobre una persona que salta y sobre la Luna](imagenes/tema06/gravedad.png){ style="display: block; margin: 0 auto; width: 45%; height: auto;" }

### 1.2. De Newton a Einstein {: .caja-subtitulo #no-toc}

En 1915, Albert Einstein publicó su teoría de la relatividad general, que deja de considerar la gravitación como una fuerza para entenderla como una consecuencia de la geometría del espacio-tiempo del universo. Empleando la relatividad general, nuestras naves han visitado todos los planetas del sistema solar.

![Albert Einstein](imagenes/tema06/einstein.png){ style="display: inline-block; vertical-align: middle; width: 25%; height: auto;" }
![Sistema solar](imagenes/tema06/sistema_solar.png){ style="display: inline-block; vertical-align: middle; width: 45%; height: auto;" }
{: style="text-align: center;" }

## **2. La ley de la gravitación universal**

La expresión vectorial completa de la ley es:

<div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
    color: #000000;
">
    $$ \vec{F} = -G \frac{m_1 \cdot m_2}{r^2} \vec{u}_r $$
</div>

El sentido de la fuerza y el del vector unitario son opuestos (indicado por el signo menos), lo que significa que la fuerza gravitatoria es siempre atractiva.

![Fuerza gravitatoria y vector unitario entre dos cuerpos](imagenes/tema06/ley_gravitacion.png){ style="display: block; margin: 0 auto; width: 55%; height: auto;" }

<div style="background-color: #e6f7ff; padding: 12px 16px; border-radius: 4px; color: #000000;">
<strong>Enunciado de la ley:</strong> Dos masas cualesquiera del universo ejercen mutuamente una fuerza atractiva directamente proporcional al producto de estas masas e inversamente proporcional al cuadrado de la distancia entre ellas.
<br><br>
La constante de gravitación universal en el SI es: $G = 6,67 \cdot 10^{-11} \text{ N}\cdot\text{m}^2\cdot\text{kg}^{-2}$
</div>

### 2.1. Módulo de la fuerza gravitatoria {: .caja-subtitulo #no-toc}

**Ejemplo resuelto:**

1. Calcula la fuerza gravitatoria entre la Tierra y un sofá de 20 kg, y entre este sofá y una lámpara de 3 kg separada 2 m.

    * **Solución:**

        * Tierra-sofá: $F = 6,67 \cdot 10^{-11} \frac{6 \cdot 10^{24} \cdot 20}{(6,37 \cdot 10^6)^2} = 197 \text{ N}$
        * Sofá-lámpara: $F = 6,67 \cdot 10^{-11} \frac{20 \cdot 3}{2^2} = 1 \cdot 10^{-9} \text{ N}$ (despreciable).

![Fuerzas Sol-Tierra, Tierra-sofá y sofá-lámpara](imagenes/tema06/fuerzas_sofa.png){ style="display: block; margin: 0 auto; width: 80%; height: auto;" }

### 2.2. Aceleración de la gravedad y peso {: .caja-subtitulo #no-toc}

La aceleración de la gravedad ($g$) es la aceleración que adquiere un cuerpo por estar sometido a la acción de una fuerza gravitatoria. Su valor no depende de la masa del cuerpo atraído.

<div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
    color: #000000;
">
    $$ g = G \frac{M_{Tierra}}{(R_{Tierra} + h)^2} $$
</div>

A nivel del mar, $g \approx 9,8 \text{ m}\cdot\text{s}^{-2}$. A partir de este valor se define el peso.

<div style="background-color: #e6f7ff; padding: 12px 16px; border-radius: 4px; color: #000000;">
Se denomina <strong>peso</strong> de un cuerpo a la fuerza con la que la Tierra atrae a ese cuerpo. Es una fuerza de dirección vertical, sentido hacia abajo y módulo:
<div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
    color: #000000;
">
    $$ P = m \cdot g $$
</div>
</div>

![Peso de una pelota situada a una altura h](imagenes/tema06/peso.png){ style="display: block; margin: 0 auto; width: 35%; height: auto;" }

### 2.3. Dinámica de la fuerza gravitatoria {: .caja-subtitulo #no-toc}

La fuerza de la gravedad origina movimientos verticales (caída libre) y movimientos orbitales.

![Paracaidista en caída libre](imagenes/tema06/caida_libre.png){ style="display: block; margin: 0 auto; width: 45%; height: auto;" }

**Movimiento orbital:**
Se produce cuando un cuerpo posee una velocidad inicial perpendicular a la fuerza de la gravedad. Igualando la fuerza gravitatoria y la fuerza centrípeta:

![Movimiento orbital: fuerza gravitatoria, aceleración centrípeta y velocidad](imagenes/tema06/movimiento_orbital.png){ style="display: block; margin: 0 auto; width: 45%; height: auto;" }

<div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
    color: #000000;
">
    $$ G \frac{M \cdot m}{R_{orbita}^2} = m \frac{v^2}{R_{orbita}} \implies v = \sqrt{\frac{G \cdot M}{R_{orbita}}} $$
</div>

El periodo orbital ($T$) se calcula como $T = \frac{2 \pi R_{orbita}}{v}$, de donde se deduce la 3ª Ley de Kepler:

<div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
    color: #000000;
">
    $$ T^2 = \frac{4 \pi^2 R_{orbita}^3}{G \cdot M} $$
</div>

## **3. ¿Para qué sirven los satélites artificiales?**

Los satélites artificiales son uno de los mayores logros de la ciencia. Se mantienen en órbita gracias a la ley de gravitación universal.

* **Observación y cartografía:** Fotografían el planeta para estudiar tormentas, corrientes marinas, etc.
* **Comunicaciones y GPS:** Satélites geoestacionarios (periodo de 24 h) que orbitan a 35.870 km de altura.
* **Investigación:** Como la Estación Espacial Internacional (ISS), que orbita a 400 km de altura en condiciones de microgravedad.

![Los Alpes fotografiados por un satélite Landsat](imagenes/tema06/satelite_observacion.png){ style="display: inline-block; vertical-align: middle; width: 31%; height: auto;" }
![Anillo de satélites geoestacionarios](imagenes/tema06/satelites_geoestacionarios.png){ style="display: inline-block; vertical-align: middle; width: 19%; height: auto;" }
![Órbitas de los satélites GPS](imagenes/tema06/satelites_gps.png){ style="display: inline-block; vertical-align: middle; width: 25%; height: auto;" }
![Estación Espacial Internacional](imagenes/tema06/iss.png){ style="display: inline-block; vertical-align: middle; width: 16%; height: auto;" }
{: style="text-align: center;" }

## **4. Presión**

La presión es una magnitud escalar que combina los conceptos de fuerza y superficie.

<div style="background-color: #e6f7ff; padding: 12px 16px; border-radius: 4px; color: #000000;">
La <strong>presión</strong> se define como el cociente entre la fuerza aplicada y la superficie sobre la que se aplica:
<div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
    color: #000000;
">
    $$ P = \frac{F}{S} $$
</div>
Su unidad en el SI es el <strong>Pascal (Pa)</strong>: $1 \text{ Pa} = 1 \text{ N/m}^2$.
</div>

**Ejemplo resuelto:**

10\. ¿Por qué los esquíes te permiten deslizarte por la nieve sin hundirte?

* **Solución:** Un esquiador de 60 kg (588 N) con botas ($0,02 \text{ m}^2$) ejerce $29.400 \text{ Pa}$. Con esquíes ($1 \text{ m}^2$) ejerce $588 \text{ Pa}$. Los esquíes reparten el peso, generando una presión mucho menor.

![Esquiador sobre la nieve](imagenes/tema06/esquiador.png){ style="display: block; margin: 0 auto; width: 35%; height: auto;" }

## **5. El principio fundamental de la hidrostática**

Relaciona la presión en un punto de un fluido con la profundidad a la que se encuentra.

<div style="background-color: #e6f7ff; padding: 12px 16px; border-radius: 4px; color: #000000;">
La presión en un punto del interior de un fluido se calcula como el producto de la densidad del fluido por la profundidad y por la gravedad:
<div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
    color: #000000;
">
    $$ P = d_{fluido} \cdot h \cdot g $$
</div>
</div>

![Columna de agua de altura h](imagenes/tema06/columna_agua.png){ style="display: inline-block; vertical-align: middle; width: 25%; height: auto;" }
![Presión del agua y espesor de una presa](imagenes/tema06/presa.png){ style="display: inline-block; vertical-align: middle; width: 50%; height: auto;" }
{: style="text-align: center;" }

### 5.1. Vasos comunicantes y el sifón {: .caja-subtitulo #no-toc}

* **Vasos comunicantes:** Un líquido en reposo en recipientes comunicados alcanza el mismo nivel en todos ellos, independientemente de su forma (paradoja hidrostática).
* **El sifón:** Dispositivo para trasvasar líquidos usando un tubo en forma de U invertida, aprovechando la diferencia de alturas y la presión atmosférica.

![Abastecimiento de agua mediante vasos comunicantes](imagenes/tema06/vasos_comunicantes.png){ style="display: block; margin: 0 auto; width: 50%; height: auto;" }

![Funcionamiento del sifón](imagenes/tema06/sifon.png){ style="display: block; margin: 0 auto; width: 90%; height: auto;" }

## **6. El principio de Arquímedes**

Cuantifica las consecuencias de la fuerza que las moléculas de un fluido ejercen sobre un cuerpo sumergido.

<div style="background-color: #e6f7ff; padding: 12px 16px; border-radius: 4px; color: #000000;">
<strong>Principio de Arquímedes:</strong> Todo cuerpo sumergido en un fluido experimenta una fuerza vertical y hacia arriba denominada <strong>empuje (E)</strong>, cuyo módulo corresponde al peso del fluido desalojado:
<div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
    color: #000000;
">
    $$ E = d_{fluido} \cdot V_{sumergido} \cdot g $$
</div>
</div>

![Origen del empuje: presiones sobre un cuerpo sumergido](imagenes/tema06/arquimedes.png){ style="display: block; margin: 0 auto; width: 90%; height: auto;" }

### 6.1. Flotabilidad {: .caja-subtitulo #no-toc}

* Si $P > E$ (o $d_{cuerpo} > d_{fluido}$): El cuerpo se **hunde**.
* Si $P = E$ (o $d_{cuerpo} = d_{fluido}$): El cuerpo queda en **equilibrio** sumergido.
* Si $P < E$ (o $d_{cuerpo} < d_{fluido}$): El cuerpo **flota**, emergiendo hasta que $P = E$.

![El cuerpo se hunde: el peso es mayor que el empuje](imagenes/tema06/se_hunde.png){ style="display: inline-block; vertical-align: middle; width: 21%; height: auto;" }
![El cuerpo queda en equilibrio: peso igual al empuje](imagenes/tema06/en_equilibrio.png){ style="display: inline-block; vertical-align: middle; width: 25%; height: auto;" }
![El cuerpo flota](imagenes/tema06/flota.png){ style="display: inline-block; vertical-align: middle; width: 25%; height: auto;" }
{: style="text-align: center;" }

## **7. El principio de Pascal**

Explica cómo responde un líquido cuando se ejerce presión sobre él.

<div style="background-color: #e6f7ff; padding: 12px 16px; border-radius: 4px; color: #000000;">
<strong>Principio de Pascal:</strong> La presión ejercida sobre un fluido incompresible situado en un recipiente cerrado se transmite con igual intensidad en todas las direcciones y puntos del fluido.
<br><br>
Aplicación en la <strong>prensa hidráulica</strong>:
<div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
    color: #000000;
">
    $$ \frac{F_1}{A_1} = \frac{F_2}{A_2} \implies F_2 = F_1 \frac{A_2}{A_1} $$
</div>
</div>

![Prensa hidráulica](imagenes/tema06/prensa_hidraulica.png){ style="display: block; margin: 0 auto; width: 55%; height: auto;" }

Esto permite obtener grandes fuerzas aplicando fuerzas moderadas (ej. frenos de coches, elevadores hidráulicos).

![Elevador hidráulico de coches](imagenes/tema06/elevador_hidraulico.png){ style="display: inline-block; vertical-align: middle; width: 22%; height: auto;" }
![Freno de disco hidráulico de una bicicleta](imagenes/tema06/freno_disco.png){ style="display: inline-block; vertical-align: middle; width: 35%; height: auto;" }
{: style="text-align: center;" }

## 8. La presión atmosférica

Corresponde a la presión ejercida por el peso de la columna de aire situada sobre una superficie. 
$1 \text{ atm} = 101.325 \text{ Pa} = 760 \text{ mmHg}$.

### 8.1. Manómetros y barómetros {: .caja-subtitulo #no-toc}

* **Barómetro:** Mide la presión atmosférica (ej. barómetro de mercurio o aneroide).
* **Manómetro:** Mide la presión de fluidos en recipientes cerrados (ej. manómetro en U o de Bourdon).

![Barómetro de mercurio](imagenes/tema06/barometro_mercurio.png){ style="display: inline-block; vertical-align: middle; width: 40%; height: auto;" }
![Barómetro aneroide](imagenes/tema06/barometro_aneroide.png){ style="display: inline-block; vertical-align: middle; width: 50%; height: auto;" }
{: style="text-align: center;" }

![Manómetro en U](imagenes/tema06/manometro_u.png){ style="display: inline-block; vertical-align: middle; width: 33%; height: auto;" }
![Manómetro de Bourdon](imagenes/tema06/manometro_bourdon.png){ style="display: inline-block; vertical-align: middle; width: 42%; height: auto;" }
{: style="text-align: center;" }

### 8.2. Presión y meteorología {: .caja-subtitulo #no-toc}

Los mapas de isobaras (líneas de igual presión) son fundamentales para la predicción del tiempo:

* **Anticiclones (A):** Zonas de altas presiones. Tiempo estable y despejado.
* **Borrascas (B):** Zonas de bajas presiones. Atraen vientos y frentes, causando tiempo inestable y precipitaciones.

![Mapa de isobaras con borrascas, frentes y un anticiclón](imagenes/tema06/isobaras_borrasca.png){ style="display: inline-block; vertical-align: middle; width: 36%; height: auto;" }
![Mapa de isobaras con un anticiclón sobre las islas británicas](imagenes/tema06/isobaras_anticiclon.png){ style="display: inline-block; vertical-align: middle; width: 54%; height: auto;" }
{: style="text-align: center;" }