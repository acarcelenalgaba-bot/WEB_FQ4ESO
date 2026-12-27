# Tema 5: El movimiento. Cinemática y dinámica

## **1. Introducción**

En esta unidad vamos a introducirnos en el mundo de la **física**, concretamente estudiaremos el movimiento y sus causas. Veremos qué implica el movimiento y las magnitudes que lo describen (**cinemática**) para, posteriormente, establecer las magnitudes que originan ese movimiento (**dinámica**).

## **2. Las magnitudes vectoriales**

Cuando decimos que 1 L de agua tiene una masa de 1 kg, hemos definido perfectamente cuál es la masa y cuál es el volumen de esta cantidad de agua. En cambio, si nos dicen que tenemos que ir a un lugar que está situado a 2 km de nuestra posición, sin más, tendremos muchas dificultades para localizar el lugar indicado.

<div style="background-color: #e6f7ff; padding: 12px 16px; border-radius: 4px; color: #000000;">
Hay magnitudes que quedan perfectamente definidas por su valor numérico y por la unidad empleada. Estas son las <strong>magnitudes escalares</strong>. Por el contrario, existen otras magnitudes que necesitan, además, una dirección, un sentido y un punto de aplicación. Estas son las <strong>magnitudes vectoriales</strong>, y se representan mediante <strong>vectores</strong>.
</div>

### **A. Dimensiones y componentes de un vector** {: .caja-subtitulo #no-toc}

Cuando trabajamos con vectores, podemos hacerlo en una, dos o tres dimensiones. Las **componentes** de un vector en un sistema de referencia cartesiano son las proyecciones del vector sobre los ejes de coordenadas.

![...](imagenes/tema05/vector.png){ style="display: block; margin: 0 auto; width: 95%; height: auto;" }

### **B. Operaciones con vectores** {: .caja-subtitulo #no-toc}

Vamos ahora a recordar cómo se realizan algunas operaciones con vectores.

**Método numérico:** 

| Suma de vectores | Resta de vectores | Producto de un número por un vector |
| : | : | : |
| Se suman las componentes de los vectores: $\vec{a}+\vec{b}=(a_x+b_x, a_y+b_y)$ | Se restan las componentes de los vectores: $\vec{a}-\vec{b}=(a_x-b_x, a_y-b_y)$ | Sus componentes se calculan multiplicándolas por el escalar: $n\cdot\vec{a}=(n\cdot a_x, n\cdot a_y)$ |

**Método gráfico**

| Suma de vectores | Resta de vectores | Producto de un número por un vector |
| : | : | : |
| Se traslada el vector $\vec{b}$ al extremo final del vector $\vec{a}$. La suma corresponde al vector que une el origen de $\vec{a}$ con el extremo de $\vec{b}$. | Se dibuja el opuesto del segundo vector $-\vec{b}$ y se suma al primero: $\vec{a}+(-\vec{b})$ | Multiplicar un vector por un escalar equivale a multiplicar su módulo (longitud) por ese número. |

![...](imagenes/tema05/operaciones.png){ style="display: block; margin: 0 auto; width: 95%; height: auto;" }

### **Ejemplo resuelto:** {: .caja-subtitulo2}

Dos coches tiran de un avión por una pista según el dibujo. Determina el vector resultante de forma gráfica y numérica.
   
![...](imagenes/tema05/avion1.png){ style="display: block; margin: 0 auto; width: 60%; height: auto;" }

**Solución:**

En la resolución gráfica es fácil colocar el vector $\vec{b}$ a continuación del $\vec{a}$ y unir el origen del primero con el extremo del segundo. Otra alternativa es construir el paralelogramo y marcar la diagonal principal. 

![...](imagenes/tema05/avion2.png){ style="display: block; margin: 0 auto; width: 60%; height: auto;" }

Para la resolución numérica hay que combinar las coordenadas:

$$
\left.
\begin{array}{l}
\vec{a} = (4, 3)\,\text{N} \\
\vec{b} = (4, -3)\,\text{N}
\end{array}
\right\} \quad \vec{a} + \vec{b} = (4+4, 3-3) = (8, 0)\,\text{N}
$$

## **3. Las magnitudes del movimiento**

El estudio de la física se inicia con el estudio del movimiento. El movimiento está presente en todos los actos de nuestra vida, pero ¿qué es el movimiento?

<div style="background-color: #e6f7ff;  padding: 12px 16px; border-radius: 4px; color: #000000;">
El <strong>movimiento</strong> es la variación de la <strong>posición</strong> respecto a un punto que consideramos <strong>fijo</strong>.
</div>

### **3.1. El sistema de referencia y la posición** {: .caja-subtitulo #no-toc}

<div style="background-color: #e6f7ff;  padding: 12px 16px; border-radius: 4px; color: #000000;">
El <strong>sistema de referencia (SR)</strong> es el conjunto formado por un punto fijo denominado <strong>origen de coordenadas</strong> y unas direcciones adecuadas conocidas como <strong>ejes</strong> que permiten definir la posición de un objeto mediante las coordenadas que ocupa respecto del origen.
<br>Por tanto, la <strong>posición</strong> es un vector y su unidad en el SI es el metro (m).
</div>

De entre todos los sistemas de referencia posibles, nosotros vamos a trabajar con el sistema de referencia cartesiano, formado por uno, dos o tres ejes perpendiculares entre sí, a los que se denomina eje $X$, eje $Y$ y eje $Z$.

La posición de un objeto móvil se expresa mediante las coordenadas que ocupa en este sistema. Por ejemplo, para el caso bidimensional (2D) tenemos:

![...](imagenes/tema05/sistema_referencia_cartesiano.png){ style="display: block; margin: 0 auto; width: 80%; height: auto;" }

### **3.2. Trayectoria, espacio recorrido y desplazamiento** {: .caja-subtitulo #no-toc}

Vamos a estudiar estas magnitudes con ayuda de una avión de papel:

* **La trayectoria** es la línea imaginaria que resulta de unir todos los puntos por los que ha pasado el móvil (avión, en nuestro caso).
  
* **El espacio recorrido** es la distancia que recorre el móvil sobre su trayectoria.

* **El vector desplazamiento** ($\Delta\vec{r}$) es la diferencia entre las dos posiciones (final e inicial). Su longitud nos indica la distancia en línea recta entre los puntos.

![...](imagenes/tema05/desplazamiento.png){ style="display: block; margin: 0 auto; width: 80%; height: auto;" }

El **tipo de trayectoria** nos permite distinguir entre movimientos **rectilíneos** (cuando la trayectoria es una línea recta) y **curvilíneos** (cuando la trayectoria es curva).

![Avión que deja una estela curva: trayectoria curvilínea](imagenes/tema05/trayectoria_curva.png){ style="display: block; margin: 0 auto; width: 30%; height: auto;" }

Tanto el **desplazamiento** como el **espacio recorrido** son longitudes y se miden en unidades de longitud, en el SI en metros (m).

### **3.3. La velocidad** {: .caja-subtitulo #no-toc}

<div style="background-color: #e6f7ff;  padding: 12px 16px; border-radius: 4px; color: #000000;">
La <strong>velocidad</strong> es una magnitud vectorial que cuantifica el ritmo y la dirección a la cual se produce un movimiento. En el SI, se mide en metros por segundo ($\text{m}\cdot\text{s}^{-1}$).
</div>

Si para trasladarnos de una ciudad a otra que dista 100 km hemos tardado una hora, podemos pensar que nos hemos movido a una velocidad de $\ce{100 km * h^{-1}}$. Pero en el trayecto no habremos mantenido siempre este valor. Es necesario, entonces, distinguir entre velocidad media y velocidad instantánea.

* **Velocidad media:** Es el cociente entre el desplazamiento del móvil ($\Delta\vec{r}$) y el tiempo invertido ($\Delta t$).

<div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
">
    $$ \vec{v}_m = \frac{\Delta\vec{r}}{\Delta t} = \frac{\vec{r}_{final} - \vec{r}_{inicial}}{t_{final} - t_{inicial}}  $$
</div>

* **Velocidad instantánea:** Es la velocidad del móvil en un instante. Es un vector cuyo módulo podríamos observar en un velocímetro (celeridad).

![Velocidad media e instantánea de un coche](imagenes/tema05/velocidad.png){ style="display: block; margin: 0 auto; width: 45%; height: auto;" }

### **3.4. La aceleración** {: .caja-subtitulo #no-toc}

Siempre que iniciamos un movimiento, aumentamos o disminuimos la celeridad (modulo de la velocidad) o cambiamos de dirección, estamos variando la velocidad. Cuando variamos la velocidad, necesitamos una nueva magnitud que mida esta variación. Esta magnitud es la **aceleración**.

<div style="background-color: #e6f7ff;  padding: 12px 16px; border-radius: 4px; color: #000000;">
La <strong>aceleración</strong> es una magnitud vectorial que cuantifica el ritmo y dirección a la cual se produce la variación de velocidad. Su unidad en el SI es el metro partido por segundo al cuadrado ($\text{m}\cdot\text{s}^{-2}$).
</div>

**a)** **Aceleración instantánea y aceleración media** 

Al igual que en el caso de la velocidad, podemos distinguir entre aceleración instantánea y aceleración media. 

La **aceleración media** la calculamos como el cociente entre la variación de la velocidad ($\ce{\Delta \vec{v}}$) y el tiempo empleado en producirla ($\ce{\Delta t}$): 

<div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
">
    $$ \vec{a}_{media} = \frac{\Delta\vec{v}}{\Delta t} = \frac{\vec{v}_{final} - \vec{v}_{inicial}}{t_{final} - t_{inicial}}  $$
</div>

La **aceleración instantánea** es la aceleración que lleva un móvil en un instante. Podríamos calcularla midiendo la variación de velocidades en intervalos de tiempo cada vez más pequeños hasta hacerlo en un tiempo casi igual a cero. 

![...](imagenes/tema05/aceleracion_instantanea.png){ style="display: block; margin: 0 auto; width: 35%; height: auto;" }

**b)** **Componentes de la aceleración (intrínsecas):**

Si consideramos que la velocidad tiene dos partes, **celeridad** (módulo) y **dirección**, podemos descomponer el vector aceleración en dos: una que se encargue de medir la variación de la celeridad y otra que se encargue de la variación de la dirección. 

Son las componentes intrínsecas de la aceleración. 

1. **Aceleración tangencial ($a_t$):** Mide la variación de la celeridad (módulo de la velocidad).

    $$ \ce{a_t = \frac{\Delta v}{\Delta t} } $$

2. **Aceleración normal o centrípeta ($a_n$):** Mide la variación de la dirección. Es perpendicular a la trayectoria.

    $$ \ce{a_n = \frac{v^2}{R} } $$

![Lanzador de disco: aceleración tangencial y normal](imagenes/tema05/aceleracion_intrinsecas.png){ style="display: block; margin: 0 auto; width: 65%; height: auto;" }

## **4. Los principales tipos de movimiento**

Combinando las distintas trayectorias y las características de la velocidad, podemos distinguir distintos tipos de movimientos.

### **4.1. Movimiento rectilíneo uniforme (MRU)** {: .caja-subtitulo #no-toc}

En el movimiento rectilínea uniforme (**MRU**) el vector velocidad no varía. Esto quiere decir que la **celeridad** es **constante** y que la **trayectoria** es **rectilínea**.

### **Ecuación del movimiento:** {: .caja-subtitulo2}

A partir de la definición de velocidad media se deduce la ecuación del MRU.

Al ser la velocidad constante la velocidad media coincide con la velocidad instantanea.

$$ \ce{\textrm{v} = \dfrac{\ce{\Delta x}}{\ce{\Delta t}} = \dfrac{\ce{x - x_0}}{\ce{t - t_0}} } $$

$$ \ce{x - x_0 = \textrm{v} * (t - t_0) } $$

<div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
">
    $$ \ce{x = x_0 + v\cdot(t - t_0)} $$
</div>

Si $\ce{t_0 = 0}$, entonces $\ce{x = x_0 + v\cdot t}$

### **Gráficas en MRU:** {: .caja-subtitulo2}

* **Posición-tiempo ($x$-$t$):** Línea recta. La pendiente es la velocidad.
* **Velocidad-tiempo ($v$-$t$):** Línea horizontal ($v = \text{cte}$).

![Gráfica posición-tiempo del MRU](imagenes/tema05/mru_xt.png){ style="display: inline-block; vertical-align: middle; width: 40%; height: auto;" }
![Gráfica velocidad-tiempo del MRU](imagenes/tema05/mru_vt.png){ style="display: inline-block; vertical-align: middle; width: 40%; height: auto;" }
{: style="text-align: center;" }

### **4.2. Movimiento rectilíneo uniformemente acelerado (MRUA)** {: .caja-subtitulo #no-toc}

En el MRUA, la celeridad aumenta de forma uniforme, la dirección se mantiene, la aceleración tangencial es constante y la normal vale cero.

### **Ecuaciones del movimiento:** {: .caja-subtitulo2}

En este movimiento necesitamos dos ecuaciones: una para la **posición** y otra para la **velocidad**.

La **ecuación de velocidad** del MRUA se obtiene de la ecuación de la aceleración tangencial :

$$ \ce{a = \dfrac{\ce{\Delta v}}{\ce{\Delta t}} = \dfrac{\ce{\textrm{v} - v_0}}{\ce{t - t_0}} } $$

$$ \ce{\textrm{v} - v_0 = a  * (t - t_0) \quad \rightarrow \quad \boxed{\ce{\textrm{v} = v_0 + a  * (t - t_0)}}} $$

La **ecuación de la posición** del MRUA se obtiene de las dos maneras de definir la velocidad media:

$$
\left.
\begin{array}{l}
\ce{v_{media} = \dfrac {\ce{\textrm{v} + v_0}}{\ce{2}}} \\
\ce{v_{media} = \dfrac {\ce{\Delta x}}{\ce{\Delta t}}}
\end{array}
\right\} \quad \ce{\dfrac {\ce{\textrm{v} + v_0}}{\ce{2}} = \dfrac {\ce{x - x_0}}{\ce{t - t_0}} }
$$

Sustituyendo la velocidad $\textrm{v}$ por la ecuacion de la velocidad anterior: 

$$\ce{\dfrac {\ce{v_0 + a  * (t - t_0) + v_0}}{\ce{2}} = \dfrac {\ce{x - x_0}}{\ce{t - t_0}} }$$

Reordenando llegamos a:

$$\ce{ 2 * v_0 (t - t_0 ) + a  * (t - t_0)^2 = 2 * (x - x_0) }$$

$$\boxed{\ce{x = x_0 + v_0\cdot(t - t_0) + \dfrac{1}{2}\cdot a\cdot(t - t_0)^2}}$$

Si ponemos el tiempo en marcha cuando se inicia el MRUA ($\ce{t_0 = 0}$) se simplifican las ecuaciones como:

<div style="
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 100px;
    margin: 20px auto;
    width: fit-content;
">
    <!-- Primera caja: Posición -->
    <div class="arithmatex-box" style="
        background-color: #f0f7ff; 
        border: 1px solid #0056b3;
        padding: 0px 15px; 
        border-radius: 6px; 
        box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
    ">
        $$\ce{x = x_0 + v_0 \cdot t + \dfrac{1}{2}\cdot a \cdot t^2}$$
    </div>

    <!-- Segunda caja: Velocidad -->
    <div class="arithmatex-box" style="
        background-color: #f0f7ff; 
        border: 1px solid #0056b3;
        padding: 0px 15px; 
        border-radius: 6px; 
        box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
    ">
        $$\ce{\textrm{v} = v_0 + a \cdot t}$$
    </div>
</div>

### **Gráficas en MRUA:** {: .caja-subtitulo2}

* **Posición-tiempo:** Parábola.
* **Velocidad-tiempo:** Recta con pendiente (la pendiente es la aceleración).
* **Aceleración-tiempo:** Recta horizontal ($\ce{a = cte}$).

![Gráfica posición-tiempo del MRUA](imagenes/tema05/mrua_xt.png){ style="display: inline-block; vertical-align: middle; width: 31%; height: auto;" }
![Gráfica velocidad-tiempo del MRUA](imagenes/tema05/mrua_vt.png){ style="display: inline-block; vertical-align: middle; width: 31%; height: auto;" }
![Gráfica aceleración-tiempo del MRUA](imagenes/tema05/mrua_at.png){ style="display: inline-block; vertical-align: middle; width: 31%; height: auto;" }
{: style="text-align: center;" }

La función que corresponde a la ecuación de **posición** en el MRUA depende de $\ce{t^2}$, luego es una parábola. $\ce{\quad x = x_0 + v_0 * t + \dfrac {1}{2} * a * t^2}$ 

La función que corresponde a la ecuación de **velocidad** en el MRUA depende de t, por lo tanto es una recta. $\ce{\quad \textrm{v} = v_0 + a * t}$ 

La función que corresponde a la ecuación de **aceleración** en el MRUA no depende del tiempo, luego es una horizontal. $\ce{\quad a = constante}$ 

### **4.3. Caída libre y lanzamiento vertical** {: .caja-subtitulo #no-toc}

Es un caso particular de MRUA en el eje $\ce{Y}$ debido a la aceleración de la gravedad ($\ce{g \approx 9,8 \ m \cdot s^{-2}}$).

Tomando **velocidad positiva** cuando **sube** y **velocidad negativa** cuando **baja** nos queda:

<div style="
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 100px;
    margin: 20px auto;
    width: fit-content;
">
    <!-- Primera caja: Posición -->
    <div class="arithmatex-box" style="
        background-color: #f0f7ff; 
        border: 1px solid #0056b3;
        padding: 0px 15px; 
        border-radius: 6px; 
        box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
    ">
         $$\ce{h = h_0 + v_0 * t - \dfrac {1}{2} * g * t^2}$$
    </div>

    <!-- Segunda caja: Velocidad -->
    <div class="arithmatex-box" style="
        background-color: #f0f7ff; 
        border: 1px solid #0056b3;
        padding: 0px 15px; 
        border-radius: 6px; 
        box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
    ">
         $$\ce{\textrm{v} = v_0 - g \cdot t}$$
    </div>
</div>

donde la aceleración es $\ce{-g}$.

![Salto inicial de baloncesto: lanzamiento vertical](imagenes/tema05/lanzamiento_vertical.png){ style="display: block; margin: 0 auto; width: 40%; height: auto;" }

Si la **velocidad inicial** es **nula**, tenemos la **caída libre**. Las expresiones anteriores quedan:

<div style="
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 100px;
    margin: 20px auto;
    width: fit-content;
">
    <!-- Primera caja: Posición -->
    <div class="arithmatex-box" style="
        background-color: #f0f7ff; 
        border: 1px solid #0056b3;
        padding: 0px 15px; 
        border-radius: 6px; 
        box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
    ">
         $$\ce{h = h_0 - \dfrac {1}{2} * g * t^2}$$
    </div>

    <!-- Segunda caja: Velocidad -->
    <div class="arithmatex-box" style="
        background-color: #f0f7ff; 
        border: 1px solid #0056b3;
        padding: 0px 15px; 
        border-radius: 6px; 
        box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
    ">
         $$\ce{\textrm{v} = - g \cdot t}$$
    </div>
</div>

### **4.4. Movimiento circular uniforme (MCU)** {: .caja-subtitulo #no-toc}

El **movimiento circular uniforme (MCU)** es un movimiento curvilíneo cuya trayectoria es una circunferencia y el módulo de su velocidad es constante. Esto implica que la aceleración tangencial es cero ($\ce{a_t = 0}$) y el módulo de la aceleración normal es constante ($\ce{a_n = cte}$).

**Magnitudes angulares:**

Como se observa en la gráfica de la trayectoria del movimiento circular, aunque el movimiento tiene dos dimensiones, podemos transformarlo en un movimiento en una sola dimensión si consideramos el **ángulo** que forma el vector posición con uno de los ejes ($\ce{\theta}$, ya que el módulo del vector posición no varía. En el SI el **ángulo** se mide en **radianes**. 

Se define radián como el ángulo cuyo arco tiene la misma longitud que el radio.

* **Ángulo ($\theta$):** 
  Dividiendo el espacio recorrido por el radio de la curvatura, tenemos el ángulo recorrido que se mide en radianes:

$$\ce{\quad \theta \ = \dfrac{\ce{s}}{\ce{R}}}$$

* **Velocidad angular ($\omega$):** $\ce{\quad \omega \ = \dfrac{\ce{\Delta\theta}}{\ce{\Delta t}} \quad }$ (rad/s)

$$\ce{\omega \ = \dfrac {\ce{\textrm{v}}}{\ce{R}}}$$
  
El **movimiento circular** es un movimiento periódico, es decir, cada cierto tiempo, el móvil pasa por la misma posición.

* **Periodo ($\ce{T}$):** Tiempo que tarda en dar una vuelta completa.
  
* **Frecuencia ($f$):** Vueltas que da el móvil en un segundo. $f \ce{= \dfrac{\ce{1}}{\ce{T}} }$. Su unidad es el $\ce{s^{-1}}$ o hercio (Hz).

![Velocidad y aceleración normal en el MCU](imagenes/tema05/mcu.png){ style="display: block; margin: 0 auto; width: 25%; height: auto;" }

**Relación magnitudes lineales-angulares:**

$$ \ce{\textrm{v} = \omega \cdot R }$$

**Ecuación del movimiento circular uniforme**

<div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
">
    $$ \ce{\theta \ = \theta_0 + \omega \cdot t }$$
</div>

## **5. Las fuerzas y sus efectos sobre el movimiento**

En física, la fuerza es una magnitud que nos permite medir las interacciones entre los cuerpos, así como sus efectos (cambios en el movimiento o deformaciones). Es una magnitud vectorial cuya unidad en el SI es el **newton (N)**: $1\,\text{N} = 1\,\text{kg}\cdot\text{m}\cdot\text{s}^{-2}$.

### A. Fuerza elástica: ley de Hooke {: .caja-subtitulo #no-toc}

Los cuerpos elásticos se deforman al aplicar una fuerza pero recuperan su forma al cesar. La ley de Hooke establece que la deformación es directamente proporcional a la fuerza:

$$ F = -k \cdot \Delta x $$

*(Donde $k$ es la constante elástica y el signo negativo indica que la fuerza recuperadora se opone a la deformación).*

![Dinamómetro: ley de Hooke](imagenes/tema05/ley_hooke.png){ style="display: block; margin: 0 auto; width: 15%; height: auto;" }

### B. Composición de fuerzas: fuerza resultante {: .caja-subtitulo #no-toc}

La fuerza resultante ($\vec{F}_R$) es la suma vectorial de todas las fuerzas que actúan sobre un cuerpo: $\vec{F}_R = \sum \vec{F}$. Si no coinciden con los ejes, se descomponen usando trigonometría.

![Fuerzas sobre una caja arrastrada con una cuerda](imagenes/tema05/composicion_fuerzas.png){ style="display: block; margin: 0 auto; width: 65%; height: auto;" }

### C. Las leyes de Newton {: .caja-subtitulo #no-toc}

1. **Primera ley (Inercia):** Si sobre un cuerpo no actúa ninguna fuerza o la resultante es cero, el cuerpo se mantendrá en reposo o seguirá con MRU ($\vec{v} = \text{cte}$).
2. **Segunda ley (Principio fundamental):** La existencia de una fuerza resultante distinta de cero produce una aceleración directamente proporcional a la fuerza:

    $$ \vec{F}_R = m \cdot \vec{a} $$

3. **Tercera ley (Acción y reacción):** En las interacciones entre dos cuerpos, a toda fuerza "acción" se opone otra igual en módulo y dirección, pero de sentido contrario, "reacción". Actúan sobre cuerpos diferentes, por lo que no se anulan.

![Primera ley de Newton: cohete sin fuerza resultante](imagenes/tema05/newton1.png){ style="display: inline-block; vertical-align: middle; width: 31%; height: auto;" }
![Segunda ley de Newton: cohete que acelera](imagenes/tema05/newton2.png){ style="display: inline-block; vertical-align: middle; width: 18%; height: auto;" }
![Tercera ley de Newton: acción y reacción entre cohete y gases](imagenes/tema05/newton3.png){ style="display: inline-block; vertical-align: middle; width: 44%; height: auto;" }
{: style="text-align: center;" }

### D. Fuerzas cotidianas {: .caja-subtitulo #no-toc}

* **Peso ($P$):** Fuerza con la que la Tierra atrae a los cuerpos. $P = m \cdot g$. Siempre dirigida hacia el centro de la Tierra.
* **Normal ($N$):** Fuerza perpendicular a la superficie de contacto.
* **Fuerza de rozamiento ($F_r$):** Se opone al movimiento relativo entre dos superficies. $F_r = \mu \cdot N$.
* **Tensión ($T$):** Fuerza transmitida por una cuerda o cable.
* **Fuerza centrípeta ($F_n$):** Encargada de producir cambios en la dirección del movimiento (MCU). $F_n = m \cdot a_n = m \cdot \frac{v^2}{R}$.

![Peso en un salto de altura](imagenes/tema05/peso.png){ style="display: inline-block; vertical-align: middle; width: 18%; height: auto;" }
![Fuerza normal sobre un podio](imagenes/tema05/normal.png){ style="display: inline-block; vertical-align: middle; width: 30%; height: auto;" }
![Fuerza de rozamiento al empujar un podio](imagenes/tema05/rozamiento.png){ style="display: inline-block; vertical-align: middle; width: 20%; height: auto;" }
![Fuerza centrípeta en el lanzamiento de martillo](imagenes/tema05/centripeta.png){ style="display: inline-block; vertical-align: middle; width: 25%; height: auto;" }
{: style="text-align: center;" }

**¿Cómo afrontar un problema de dinámica?**

1. Identifica y dibuja las fuerzas (diagrama de cuerpo libre).
2. Elige los ejes cartesianos (uno coincidiendo con el movimiento).
3. Aplica la segunda ley de Newton ($\sum F = m\cdot a$) a cada componente.

![Diagrama de fuerzas en un plano horizontal](imagenes/tema05/fuerzas_plano_horizontal.png){ style="display: inline-block; vertical-align: middle; width: 40%; height: auto;" }
![Diagrama de fuerzas en un plano inclinado](imagenes/tema05/fuerzas_plano_inclinado.png){ style="display: inline-block; vertical-align: middle; width: 42%; height: auto;" }
{: style="text-align: center;" }



## Actividades y Proyectos

### Laboratorio en el aula: Principio fundamental de la dinámica {: .caja-subtitulo #no-toc}

**Objetivo:** Comprobar la segunda ley de Newton ($F=m\cdot a$) analizando la relación entre la fuerza peso y la masa del portapesas que actúa como fuerza motriz de un carrito.

**Material:** Carrito experimental, riel, polea fija, hilo inextensible, portapesas, juego de pesas, cronómetro, cinta métrica.

![Montaje de la práctica con carrito, polea y portapesas](imagenes/tema05/practica_carrito.png){ style="display: block; margin: 0 auto; width: 55%; height: auto;" }

**Procedimiento:**

1. Calcula la masa del portapesas.
2. Sitúa una determinada masa y calcula el tiempo que tarda el carro en recorrer un metro.
3. Repite la medida 3 veces para cada masa y hazlo con al menos 5 masas distintas.
4. Construye una tabla con los tiempos medios y calcula la aceleración usando $e = \frac{1}{2} a t^2$.
5. Representa en una gráfica la aceleración frente a la masa del portapesas + pesas.

### Mira a tu alrededor: Los siete minutos de terror {: .caja-subtitulo #no-toc}

![Rover Perseverance en Marte](imagenes/tema05/perseverance.png){ style="display: block; margin: 0 auto; width: 60%; height: auto;" }

El rover *Perseverance* de la NASA aterrizó en Marte tras 470 millones de kilómetros. Durante el aterrizaje, su velocidad pasó de 19.500 a 3 km/h en siete minutos.

* **Cuestiones:**

    a) ¿A qué se debe el aumento de temperatura mencionado en el texto?<br>
    b) A la vista de los datos, ¿cuál será la aceleración que experimenta el *Perseverance*?<br>
    c) ¿Crees que Marte tiene atmósfera? ¿En qué te basas?

### Proyecto de investigación: ¿Fuerza centrí-qué? {: .caja-subtitulo #no-toc}

Siempre que un cuerpo se mueve con movimiento circular posee aceleración. La aceleración centrípeta mide la variación en la dirección de la velocidad y posee sentido perpendicular a la trayectoria.
Recordando que $a_n = \frac{v^2}{R}$, la segunda ley de Newton nos lleva a concluir que cualquier fuerza que actúe como fuerza centrípeta debe cumplir: $F_n = m \cdot \frac{v^2}{R}$.

**Tarea Final:**
Redactar una memoria de investigación titulada *Fuerza ¿centrí-qué?* incorporando los resultados de actividades experimentales (como el sistema de tapón de goma girando con una pesa colgando) y analizando procesos naturales y sistemas tecnológicos (planetas, lavadoras, montañas rusas) donde actúa esta fuerza.

![Montaje del tapón de goma que gira con una pesa colgando](imagenes/tema05/tapon_centripeta.png){ style="display: block; margin: 0 auto; width: 40%; height: auto;" }

![Sistema solar](imagenes/tema05/sistema_solar.png){ style="display: inline-block; vertical-align: middle; width: 29%; height: auto;" }
![Tambor de una lavadora](imagenes/tema05/lavadora.png){ style="display: inline-block; vertical-align: middle; width: 29%; height: auto;" }
![Rizo de una montaña rusa](imagenes/tema05/montana_rusa.png){ style="display: inline-block; vertical-align: middle; width: 37%; height: auto;" }
{: style="text-align: center;" }



### **Actividades de repaso rápido** {: .caja-subtitulo #no-toc}

<table>
 <tr>
 <td>1. Dados los vectores $\vec{a}=(-1,2)$, $\vec{b}=(1,-3)$, $\vec{c}=(0,2)$, calcula $\vec{a}+\vec{b}+\vec{c}$.</td>
 <td>2. Un objeto se mueve según $y=2,5+x-x^2$. Dibuja la gráfica de la trayectoria.</td>
 </tr>
 <tr>
 <td>3. Deduce la ecuación del MRU a partir de la definición de velocidad media.</td>
 <td>4. ¿Cuánto tardaría nuestra nave más rápida (15.000 km/h) en llegar a Alfa Centauri A (4,3 años luz)?</td>
 </tr>
 <tr>
 <td>5. Un ciclista sale de Madrid a Toledo a 36 km/h. Veinte minutos después sale otro desde Toledo a 15 m/s. ¿Dónde se cruzan?</td>
 <td>6. ¿Cuál es la distancia mínima de seguridad a 100 km/h si se necesitan 3 s para detenerse?</td>
 </tr>
</table>