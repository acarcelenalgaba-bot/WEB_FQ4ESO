# Tema 5: El movimiento. Cinemática y dinámica

## **1. Introducción**

En esta unidad vamos a introducirnos en el mundo de la **física**, concretamente empezaremos estudiando el movimiento y sus causas. Veremos qué implica el movimiento y las magnitudes que lo describen (**cinemática**) para, posteriormente, establecer las magnitudes que originan ese movimiento (**dinámica**).

## **2. Las magnitudes vectoriales**

Cuando decimos que 1 L de agua tiene una masa de 1 kg, hemos definido perfectamente cuál es la masa y cuál es el volumen de esta cantidad de agua. En cambio, si nos dicen que tenemos que ir a un lugar que está situado a 2 km de nuestra posición, sin más, tendremos muchas dificultades para localizar el lugar indicado.

<div style="background-color: #e6f7ff; padding: 12px 16px; border-radius: 4px; color: #000000;">
Hay magnitudes que quedan perfectamente definidas por su valor numérico y por la unidad empleada. Estas son las <strong>magnitudes escalares</strong>. Por el contrario, existen otras magnitudes que necesitan, además, una dirección, un sentido y un punto de aplicación. Estas son las <strong>magnitudes vectoriales</strong>, y se representan mediante <strong>vectores</strong>.
</div>

### **2.1. Dimensiones y componentes de un vector** {: .caja-subtitulo #no-toc}

Cuando trabajamos con vectores, podemos hacerlo en una, dos o tres dimensiones. Las **componentes** de un vector en un sistema de referencia cartesiano son las proyecciones del vector sobre los ejes de coordenadas.

![...](imagenes/tema05/vector.png){ style="display: block; margin: 0 auto; width: 65%; height: auto;" }

### **2.2. Operaciones con vectores** {: .caja-subtitulo #no-toc}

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

### **Ejemplo resuelto:** {: .caja-subtitulo2 #no-toc}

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

### **Ecuación del movimiento:** {: .caja-subtitulo2 #no-toc}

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

### **Gráficas en MRU:** {: .caja-subtitulo2 #no-toc}

* **Posición-tiempo ($x$-$t$):** Línea recta. La pendiente es la velocidad.
* **Velocidad-tiempo ($v$-$t$):** Línea horizontal ($v = \text{cte}$).

![Gráfica posición-tiempo del MRU](imagenes/tema05/mru_xt.png){ style="display: inline-block; vertical-align: middle; width: 40%; height: auto;" }
![Gráfica velocidad-tiempo del MRU](imagenes/tema05/mru_vt.png){ style="display: inline-block; vertical-align: middle; width: 40%; height: auto;" }
{: style="text-align: center;" }

### **4.2. Movimiento rectilíneo uniformemente acelerado (MRUA)** {: .caja-subtitulo #no-toc}

En el MRUA, la celeridad aumenta de forma uniforme, la dirección se mantiene, la aceleración tangencial es constante y la normal vale cero.

### **Ecuaciones del movimiento:** {: .caja-subtitulo2 #no-toc}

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

### **Gráficas en MRUA:** {: .caja-subtitulo2 #no-toc}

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

### **Magnitudes angulares:** {: .caja-subtitulo2 #no-toc}

Como se observa en la gráfica de la trayectoria del movimiento circular, aunque el movimiento tiene dos dimensiones, podemos transformarlo en un movimiento en una sola dimensión si consideramos el **ángulo** ($\ce{\theta}$) que forma el vector posición con uno de los ejes, ya que el módulo del vector posición no varía. 

![Velocidad y aceleración normal en el MCU](imagenes/tema05/mcu.png){ style="display: block; margin: 0 auto; width: 25%; height: auto;" }

Se define **radián** como el ángulo cuyo arco tiene la misma longitud que el radio.

* **Ángulo ($\theta$):** 
  Dividiendo el espacio recorrido por el radio de la curvatura, tenemos el ángulo recorrido que se mide en **radianes** en el SI:

$$\ce{\quad \theta \ = \dfrac{\ce{x}}{\ce{R}}}$$

* **Velocidad angular ($\omega$):** $\ce{\quad \omega \ = \dfrac{\ce{\Delta\theta}}{\ce{\Delta t}} \quad }$ (rad/s)

El **movimiento circular** es un movimiento periódico, es decir, cada cierto tiempo, el móvil pasa por la misma posición. Definiéndose magnitudes propias a los movimientos periódicos como son periodo y frecuencia:

* **Periodo ($\ce{T}$):** Tiempo que tarda en dar una vuelta completa.
  
* **Frecuencia ($f$):** Vueltas que da el móvil en un segundo. $f \ce{= \dfrac{\ce{1}}{\ce{T}} }$. Su unidad es el $\ce{s^{-1}}$ o hercio (Hz).


### **Relación magnitudes lineales-angulares:** {: .caja-subtitulo2 #no-toc}

Si partimos de la velocidad lineal, $\ce{\textrm{v}}$: 

$$ \ce{\textrm{v} = \dfrac {\ce{\Delta x}}{\ce{\Delta t}} = \dfrac {\ce{R * \Delta \theta}}{\ce{\Delta t}} = R * \omega } $$

$$ \ce{\textrm{v} = \omega \cdot R }$$

$$\ce{\omega \ = \dfrac {\ce{\textrm{v}}}{\ce{R}}}$$

donde $\ce{\boldsymbol{\textrm{v}}}$ es la velocidad lineal, $\boldsymbol{\ce{a_N}}$ la aceleración normal, $\boldsymbol{\ce{R}}$, el radio de giro, $\boldsymbol{\ce{x}}$, el espacio recorrido y $\boldsymbol{\ce{t}}$, el tiempo transcurrido.

### **Ecuación del movimiento circular uniforme** {: .caja-subtitulo2 #no-toc}

Para encontrar la expresión de la ecuación del MCU podemos partir de la ecuación del MRU y de las relaciones entre magnitudes lineales y angulares, o bien partir de la definición de la velocidad angular.

A partir de la ecuación de posición del MRU.   $\ce{\quad \rightarrow \quad x = x_0 + v*t}$

Dividiendo los dos miembros entre el radio (R).  $\ce{\quad \rightarrow \quad \dfrac {\ce{x}}{\ce{R}} = \dfrac {\ce{x_0}}{\ce{R}} + \dfrac {\ce{v*t}}{\ce{R}}}$

La **ecuación de posición** del MCU resulta:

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

**Piensa y razona.**

Has visto cómo hemos encontrado la ecuación del MCU a partir de la ecuación del MRU. ¿Te ves capaz de conseguirla a partir de la definición de $\ce{\omega}$?

## **5. Las fuerzas y sus efectos sobre el movimiento**

En física, la **fuerza** es una magnitud que nos permite medir las interacciones entre los cuerpos, así como sus efectos (cambios en el movimiento o deformaciones). La parte de la física encargada del estudio de las fuerzas se denomina **dinámica**.

Los **efectos** que pueden producir las fuerzas en los cuerpos son de dos tipos:

* Producen cambios en el **movimiento**. 
* Producen deformaciones en los **cuerpos**.

La **fuerza** es una magnitud vectorial cuya unidad en el SI es el **newton (N)**: $\ce{\quad 1 \ N = 1  \ kg \cdot m \cdot s^{-2}}$.

### **5.1. Fuerza elástica: ley de Hooke** {: .caja-subtitulo #no-toc}

Los **cuerpos elásticos** se deforman al aplicar una fuerza pero recuperan su forma al cesar. La **ley de Hooke** establece que la deformación es directamente proporcional a la fuerza:

<div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15);
">
    $$ \ce{F = -k \cdot \Delta x } $$
</div>

(Donde $\ce{k}$ es la constante elástica y el signo negativo indica que la fuerza recuperadora se opone a la deformación).

Para medir fuerzas se puede utilizar el **dinamómetro**. 

![Dinamómetro: ley de Hooke](imagenes/tema05/ley_hooke.png){ style="display: block; margin: 0 auto; width: 15%; height: auto;" }

### **5.2. Composición de fuerzas: fuerza resultante** {: .caja-subtitulo #no-toc}

Cuando sobre un cuerpo actúa más de una fuerza es útil usar el concepto de **fuerza resultante**.

La **fuerza resultante** ($\vec{F}_R$) es la suma vectorial de todas las fuerzas que actúan sobre un cuerpo: $\vec{F}_R = \sum \vec{F}$. Si no coinciden con los ejes, se descomponen usando trigonometría.

![Fuerzas sobre una caja arrastrada con una cuerda](imagenes/tema05/composicion_fuerzas.png){ style="display: block; margin: 0 auto; width: 65%; height: auto;" }

<div style="background-color: #fed8e8; padding: 12px 16px; border-radius: 4px; color: #000000; width: fit-content;">
<strong>Ejemplo resuelto</strong>
</div>

Para llevar una barca corriente arriba nos ayudamos de dos camiones tal como aparece en la figura. Si cada camión ejerce una fuerza de 200 N sobre la barca y el río opone sobre la barca una fuerza de 150 N, ¿qué fuerza resultante actúa sobre la barca? 

![...](imagenes/tema05/barca_arrastrada_por_dos_camiones.png){ style="display: block; margin: 0 auto; width: 30%; height: auto;" }

**Solución** 

Primero elegimos los ejes de nuestro sistema de referencia y descomponemos las fuerzas en función de dichos ejes: 

![...](imagenes/tema05/diagrama_descomposicion_fuerzas.png){ style="display: block; margin: 0 auto; width: 30%; height: auto;" }

<div style="display: flex; justify-content: space-between; gap: 30px;">
  <div style="flex: 1;">
    <strong>Eje X:</strong><br><br>
    $\ce{F_{1X} = F_1 \cdot cos \ (45^\circ) = 200 \cdot \cos \ (45^\circ) = 141,42 \ N}$<br><br>
    $\ce{F_{2X} = F_2 \cdot cos \ (-45^\circ) = 200 \cdot \cos \ (-45^\circ) = 141,42 \ N}$<br><br>
    $\ce{F_3 = - 150 N}$
  </div>
  <div style="flex: 1;">
    <strong>Eje Y:</strong><br><br>
    $\ce{F_{1Y} = F_1 \cdot sen \ (45^\circ) = 200 \cdot sen \ (45^\circ) = 141,42 \ N}$<br><br>
    $\ce{F_{2Y} = F_2 \cdot sen \ (-45^\circ) = 200 \cdot sen \ (-45^\circ) = -141,42 \ N}$
  </div>
</div>

Sumamos las fuerzas por ejes: 

$\ce{\quad F_{RX} = 141,42 + 141,42 - 150 = 132,84 N }$

$\ce{\quad F_{RY} = 141,42 - 141,42 = 0 N }$

Por tanto: 

$\ce{\quad F_R = (132,84; 0) N}$

### **5.3. Las leyes de Newton** {: .caja-subtitulo #no-toc}

Las **leyes de la dinámica** fueron compiladas y organizadas por el físico y matemático inglés **Isaac Newton** a finales del siglo XVII. Por eso son conocidas como leyes de Newton. 

Hasta aquel momento se asociaba el movimiento a la presencia de fuerzas. El movimiento existía porque había una fuerza que lo mantenía. Si empujo un carro, este se mueve; si dejo de empujarlo, se detiene. 

1. **Primera ley (Inercia):** Si sobre un cuerpo no actúa **ninguna fuerza** o la **fuerza resultante** es **cero**, el cuerpo se mantendrá en **reposo** o seguirá con **movimiento rectilíneo uniforme**, MRU ($\ce{\vec{v} = cte}$). <br>
    Como no actúa ninguna fuerza, y el cohete está parado, seguirá parado. <br> 
   
    ![Primera ley de Newton: cohete sin fuerza resultante](imagenes/tema05/newton1.png){ style="display: block; vertical-align: middle; width: 31%; height: auto;" }

2. **Segunda ley (Principio fundamental):** La existencia de una fuerza resultante distinta de cero produce una aceleración directamente proporcional a la fuerza: <br> <div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15); "> $$ \ce{\vec{F}_R = m \cdot \vec{a}} $$ </div> <br> Cuando se encienden los motores, estos ejercen una fuerza y el cohete empieza a moverse con una aceleración $\ce{\vec{a}}$. <br>
    <br>
    ![Segunda ley de Newton: cohete que acelera](imagenes/tema05/newton2.png){ style="display: block; vertical-align: middle; width: 40%; height: auto;" }

3. **Tercera ley (Acción y reacción):** En las interacciones entre dos cuerpos, a toda fuerza "acción" se opone otra igual en módulo y dirección, pero de sentido contrario, "reacción". Actúan sobre cuerpos diferentes, por lo que no se anulan.

![Tercera ley de Newton: acción y reacción entre cohete y gases](imagenes/tema05/newton3.png){ style="display: block; vertical-align: middle; width: 35%; height: auto;" }
{: style="text-align: center;" } 

<br> **Acción**: Fuerza que ejerce el cohete sobre los gases. <br>
**Reacción**: Fuerza que ejercen los gases sobre el cohete.

### **5.4. Fuerzas cotidianas** {: .caja-subtitulo #no-toc}

Las fuerzas nos rodean. Forman parte de nuestra vida y de nuestros actos. El **peso**, la **normal**, la **fuerza de rozamiento** o la **fuerza centrípeta** nos permiten andar, correr, saltar... Nada sería lo mismo sin ellas. 

* **Peso ($\ce{P}$):** Es la fuerza con que la **Tierra** atrae a los cuerpos por el hecho de tener masa. Es por eso por lo que a menudo confundimos los conceptos masa y peso. Para calcular el peso debemos multiplicar la masa por la aceleración de la gravedad, g: <div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15); "> $$ \ce{P = m * g} $$ </div> 
  En cuanto a la dirección y el sentido, siempre está dirigido hacia el centro de la Tierra. 
  
  ![Fuerza normal sobre un podio](imagenes/tema05/salto_de_altura_fuerza_peso.png){ style="display: block; vertical-align: middle; width: 25%; height: auto;" }

* **Normal ($\ce{N}$):** Es una fuerza que aparece siempre que se ejerce una fuerza sobre una superficie, y es perpendicular a ella. Si la superficie es horizontal, la fuerza normal provocada por el peso será igual a este en intensidad, pero de sentido contrario. Si la superficie no es horizontal, habrá que calcular el valor de la normal en cada caso. 

![Fuerza normal sobre un podio](imagenes/tema05/normal.png){ style="display: block; vertical-align: middle; width: 30%; height: auto;" }

* **Fuerza de rozamiento ($\ce{F_r}$):** Estamos tan acostumbrados a vivir con rozamiento que nos cuesta entender que ejerce una fuerza. La fuerza de rozamiento aparece siempre que hay un movimiento relativo entre dos superficies en contacto y se opone a él, es decir, su sentido se opone al movimiento. <br> <div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15); "> $$ \ce{F_r = \mu * N }$$ </div> <br> Donde $\ce{\mu}$ es el coeficiente de rozamiento.

![Fuerza de rozamiento de corredores](imagenes/tema05/corredores_fuerza_rozamiento.png){ style="display: block; vertical-align: middle; width: 30%; height: auto;" }

* **Tensión ($\ce{T}$):** Cuando encontramos cuerpos enlazados por una cuerda o cable, aparece una fuerza a la que llamamos **tensión** ($\ce{T}$). Si la cuerda es inextensible y consideramos su masa despreciable, la tensión será la misma en todos los puntos de la cuerda. En el caso de la lanzadora, la tensión será igual a la fuerza centrípeta. 

* **Fuerza centrípeta ($\ce{F_n}$):** La fuerza centrípeta o normal se encarga de producir cambios en la dirección del movimiento. Es perpendicular a la velocidad. En el momento en que la atleta suelte el martillo, esta fuerza desaparecerá y el martillo saldría con movimiento rectilíneo uniforme si no fuese por la fuerza peso. <br> 
  <div class="arithmatex-box" style="
    width: fit-content;
    margin: 20px auto;
    background-color: #f0f7ff; 
    border: 1px solid #0056b3;
    padding: 0px 10px; 
    border-radius: 6px; 
    box-shadow: 0 5px 15px rgba(0, 86, 179, 0.15); "> $$ \ce{F_n = m * a_n = m * \dfrac {\ce{v^2}}{\ce{R}} } $$ </div>  
  ![Fuerza centrípeta en el lanzamiento de martillo](imagenes/tema05/centripeta.png){ style="display: inline-block; vertical-align: middle; width: 25%; height: auto;" }
{: style="text-align: center;" }

### **Importante** {: .caja-subtitulo2 #no-toc}

Cuando una fuerza, como el peso, no actúa sobre los ejes escogidos, debemos descomponerla en sus componentes P($\ce{P_x}$, $\ce{P_y}$). 

Para ello observamos que el ángulo $\ce{\alpha}$ del plano inclinado aparece relacionando, mediante un triángulo rectángulo, al módulo del vector como hipotenusa y a sus componentes como catetos. 

![Componentes del peso](imagenes/tema05/plano_inclinado_descomposicion_peso.png){ style="display: inline-block; vertical-align: middle; width: 40%; height: auto;" }
{: style="text-align: center;" }

![Triangulo del peso](imagenes/tema05/triangulo_componentes_peso.png){ style="display: inline-block; vertical-align: middle; width: 25%; height: auto; margin-right: 20px;" } $\begin{aligned} \ce{\quad sen(\alpha)} &= \dfrac{\ce{P_x}}{\ce{P}} \quad \rightarrow \quad \ce{P_x = P \cdot sen(\alpha)} \\ \ce{\quad cos(\alpha)} &= \dfrac{\ce{P_y}}{\ce{P}} \quad \rightarrow \quad \ce{P_y = P \cdot cos(\alpha)} \end{aligned}$
{: style="text-align: center;" }

Suele utilizarse una regla nemotécnica. «El cateto contiguo es el coseno». 

### **¿Cómo afrontar un problema de dinámica?** {: .caja-subtitulo2 #no-toc}

Cuando nos enfrentamos a un problema de dinámica, es útil seguir estos pasos:

<div style="background-color: #e6f7ff; padding: 12px 16px; border-radius: 4px; color: #000000;">
1. Identifica y dibuja las fuerzas que actúan sobre el sistema que estás estudiando (diagrama de cuerpo libre). <br><br>
   
2. Elige los ejes cartesianos adecuados para cada cuerpo (mejor si uno de ellos coincide con la dirección del movimiento). <br><br>
   
3. Aplica la segunda ley de Newton ($\ce{\sum F = m\cdot a}$) a cada componente cartesiana.
<br>

</div>

<br>

<div style="background-color: #fed8e8; padding: 12px 16px; border-radius: 4px; color: #000000; width: fit-content;">
<strong>Ejemplo resuelto 1</strong>
</div>

Una chica está empujando una caja de 50 kg por una superficie horizontal. Sabiendo que el coeficiente de rozamiento entre la caja y el suelo es de $\ce{\mu \ = 0,3}$, ¿qué fuerza debe hacer para mantener la velocidad constante? 

![Diagrama de fuerzas en un plano horizontal](imagenes/tema05/fuerzas_plano_horizontal_inicial.png){ style="display: inline-block; vertical-align: middle; width: 30%; height: auto;" }

**Solución** 

1. Las fuerzas que actúan sobre la caja son el **peso** ($\ce{P}$), la **normal** ($\ce{N}$), la **fuerza** que ejerce la chica ($\ce{F}$) y la **fuerza del rozamiento** ($\ce{F_r}$).

2. Dibujamos el diagrama de fuerzas y elegimos el sistema de ejes más conveniente.
   $\quad$ ![Diagrama de fuerzas en un plano horizontal](imagenes/tema05/fuerzas_plano_horizontal.png){ style="display: inline-block; vertical-align: middle; width: 30%; height: auto;" }

3. Aplicamos la segunda ley de Newton a cada eje y considerando que la caja se queda al nivel del plano (ni asciende ni se hunde) y su velocidad es constante.

$$
\left.
\begin{aligned}
\text{Eje } y \quad & \ce{\sum F_y = N - P = m * a_y} \\
\\
\text{Eje } x \quad & \ce{\sum F_x = F - F_r = m * a_x}
\end{aligned}
\right\}
\quad
\begin{aligned}
& \ce{\hspace{2cm} N - P = 0 \quad ; \quad N = P = m * g }  \\
\\
& \ce{\hspace{2cm}F - \mu * N = 0 \quad ; \quad F - \mu * m * g = 0} 
\end{aligned}
$$ 

Por tanto, la fuerza que debe hacer la chica será: $\ce{F = \mu * m * g = 0,3 * 50 * 9,8 = 147 N}$ 

<div style="background-color: #fed8e8; padding: 12px 16px; border-radius: 4px; color: #000000; width: fit-content;">
<strong>Ejemplo resuelto 2</strong>
</div>

Dos objetos cuelgan de los extremos de una cuerda que pasa por una polea. Si las masas de estos objetos son 4 y 6 kg e inicialmente están al mismo nivel, ¿qué distancia los separará después de 5 s? 

![Diagrama de fuerzas en un plano horizontal](imagenes/tema05/polea_dos_masas_inicial.png){ style="display: inline-block; vertical-align: middle; width: 30%; height: auto;" }

**Solución**

1. En este caso sobre cada cuerpo solo actúan el **peso** y la **tensión**. 

2. Dibujamos el diagrama de fuerzas y elegimos un único eje, que coincide con la cuerda.
   $\quad$ ![Diagrama de fuerzas en un plano horizontal](imagenes/tema05/polea_dos_masas.png){ style="display: inline-block; vertical-align: middle; width: 30%; height: auto;" }

3. Planteamos las ecuaciones de Newton para cada cuerpo.
 
$$
\left.
\begin{aligned}
\ce{Para m_1:} \quad & \ce{T_1 - P_1 = m_1 * a_1} \\
\\
\ce{Para m_2:} \quad & \ce{P_2 - T_2 = m_2 * a_2}
\end{aligned}
\right\}
$$ 

Como la cuerda es inextensible se cumple que $\ce{\quad a_1 = a_2 = a; \quad T_1 = T_2 = T}$

$$
\begin{array}{ll}
\left.
\begin{aligned}
 & \ce{T - P_1 = m_1 * a} \\
 & \ce{P_2 - T = m_2 * a}
\end{aligned}
\right\} & \left.
\begin{aligned}
 & \ce{\quad T - m_1 * g = m_1 * a} \\
 & \ce{\quad m_2 * g  - T = m_2 * a}
\end{aligned}
\right\}
\\
\hline
& \ce{(m_2 - m_1 ) * g = (m_1  + m_2) * a}
\end{array}
$$ 

$\ce{a = \dfrac {\ce{(m_2 - m_1) * g}}{\ce{m_1 + m_2}} = \dfrac {\ce{(6 - 4)*9,8}}{\ce{6 + 4}} = 1,96 \; m*s^{-2} }$

Los cuerpos tienen un MRUA ($\ce{x_0 = 0 m}$ y $\ce{v_0 = 0 m*s^{-1}}$ y en 5 s cada uno recorre la misma distancia x. Por tanto, la distancia que los separa será $\ce{2*x}$, y por tanto:

$\ce{d = 2 * x = 2 * \left(\dfrac {1}{2} * a * t^2\right) = a * t^2 = 1,96 * 5^2 = 49 m}$

<div style="background-color: #fed8e8; padding: 12px 16px; border-radius: 4px; color: #000000; width: fit-content;">
<strong>Ejemplo resuelto 3</strong>
</div>

Un cuerpo de 7 kg pende mediante una polea de otro cuerpo de 4 kg que se encuentra apoyado en un plano inclinado 30°. Sabiendo que $\ce{\mu \ = 0,15}$, determina la aceleración del conjunto y la tensión de la cuerda. 

![Diagrama de fuerzas en un plano inclinado](imagenes/tema05/plano_inclinado_30_con_polea_inicial.png){ style="display: inline-block; vertical-align: middle; width: 30%; height: auto;" }
{: style="text-align: center;" }

**Solución** 

1. Fuerzas sobre $\ce{m_1}$: el **peso** ($\ce{P_1}$), la **normal** ($\ce{N_1}$), la **fuerza de rozamiento** ($\ce{F_1}$), la **tensión** ($\ce{T_1}$) que ejerce la cuerda sobre $\ce{m_1}$. <br>
   Fuerzas sobre $\ce{m_2}$: el **peso** ($\ce{P_2}$), la **tensión** ($\ce{T_2}$) que ejerce la cuerda sobre $\ce{m_2}$.

2. Dibujamos el sistema de fuerzas y los ejes para cada cuerpo (elegimos como sentido positivo el del movimiento, hacia arriba de la rampa). $\quad$ ![Diagrama de fuerzas en un plano inclinado](imagenes/tema05/plano_inclinado_30_con_polea.png){ style="display: inline-block; vertical-align: middle; width: 30%; height: auto;" }
{: style="text-align: center;" }

3. Aplicamos la segunda ley de Newton a cada cuerpo $\ce{m_1}$, $\ce{m_2}$, y en cada uno de los ejes.

$$
\begin{aligned}
\ce{m_1} &: \left\{
\begin{aligned}
  \ce{\sum F_y &= N_1 - P_y \quad \rightarrow \quad N_1 = P_y = m_1 \cdot g \cdot \cos(30^{\circ})} \\
  \\
  \ce{\sum F_x &= T_1 - F_r - P_x \quad \rightarrow \quad T_1 - \mu \cdot N_1 - m_1 \cdot g \cdot \operatorname{sen}(30^{\circ}) = m_1 \cdot a_x}
\end{aligned}
\right.
\\[1.5em]
\ce{m_2} &: \left\{
\begin{aligned}
  \ce{Eje  x: \quad \sum F_x &= P_2 - T_2 = m_2 * a_x}
\end{aligned}
\right.
\end{aligned}
$$

Como el hilo es inextensible y sin masa, la aceleración será la misma para las dos masas y por la tercera ley de la dinámica: $\ce{T_1 = T_2 = T}$

$$
\begin{aligned}
\ce{m_1} &: \left\{
\begin{aligned}
  \ce{ & \quad T - \mu * m_1 * g * cos \ (30^{\circ}) - m_1 * g * sen \ (30^{\circ}) = m_1 * a}
\end{aligned}
\right.
\\[1.5em]
\ce{m_2} &: \left\{
\begin{aligned}
  \ce{ & \quad m_2 * g - T = m_2 * a}
\end{aligned}
\right.
\end{aligned}
$$

Sumando las dos expresiones: 

$$\ce{m_2 * g - \mu * m_1 * g * cos 30° - m_1 * g * sen 30° = (m_1 + m_2) * a}$$

$$\ce{a = \dfrac {\ce{m_2 * g - \mu * m_1 * g * cos 30° - m_1 * g * sen 30°}}{\ce{m_1 + m_2}} = 4 m*s^{-2}}$$

$$\ce{T = m_2 * (g - a) = 7 * (9,8 - 4) = 40,6 N }$$

<div style="background-color: #fed8e8; padding: 12px 16px; border-radius: 4px; color: #000000; width: fit-content;">
<strong>Ejemplo resuelto 4</strong>
</div>

Dejamos caer libremente un objeto de 20 kg de masa sobre un plano inclinado 35° sobre la horizontal y recorre 25 m antes de llegar a un plano horizontal. Si el coeficiente de rozamiento entre el suelo y el objeto es $\ce{\mu \ = 0,3}$ en los dos planos, ¿cuántos metros recorrerá sobre la superficie horizontal antes de detenerse? 

![Diagrama de fuerzas en un plano inclinado](imagenes/tema05/plano_inclinado_35_fuerzas_inicial.png){ style="display: inline-block; vertical-align: middle; width: 30%; height: auto;" }
{: style="text-align: center;" }

**Solución** 

Dividiremos el movimiento en dos tramos, primero el plano inclinado y después la superficie horizontal. 

**En el plano inclinado** 

Debemos determinar la velocidad con la que acaba el plano inclinado. Para ello: 

$$\ce{\sum F \quad \xrightarrow{\ce{Din{á}mica}} \quad a \quad \xrightarrow{\ce{Cinem{á}tica}} \quad \textrm{v}  }$$

1. Sobre el cuerpo actúan el **peso**, P, la **normal**, N, y la **fuerza de rozamiento**, $\ce{F_R}$

2. Dibujamos el diagrama de fuerzas y elegimos el sistema de referencia. 

![Diagrama de fuerzas en un plano inclinado](imagenes/tema05/plano_inclinado_35_fuerzas.png){ style="display: inline-block; vertical-align: middle; width: 30%; height: auto;" }
{: style="text-align: center;" }

**Dinámica**. Calculamos la aceleración que experimenta, aplicando la segunda ley de Newton a cada eje.

$$
\left.
\begin{aligned}
\text{Eje } y \quad & \ce{\sum F_y = N - P_y = m * a_y} \\
\\
\text{Eje } x \quad & \ce{\sum F_x = P_x - F_r = m * a_x}
\end{aligned}
\right\}
\quad
\begin{aligned}
& \ce{\hspace{0.5cm} N - P_y = 0 \quad ; \quad N = P_y = m * g * cos \ (35^{\circ}) }  \\
\\
& \ce{\hspace{0.5cm} P_x - F_R = m * a \quad ; \quad m * g * sen \ (35^{\circ}) - \mu * m * g * \cos \ (35^{\circ}) = m * a} 
\end{aligned}
$$ 

Simplificamos las masas, agrupamos y resolvemos.

$$\ce{a = g * (sen \ 35 - \mu * cos 35) = 9,8 * (sen \ 35 - 0,3 * cos \ 35) = 3,21 \ m*s^{-2} }$$

**Cinemática**. Con la aceleración podemos utilizar las ecuaciones de movimiento. 

$$\ce{x = x_0 + v_0 * t + \dfrac {1}{2} * a * t^2 \quad ; \quad  25 = \dfrac {1}{2} * 3,21 * t^2 \quad ; \quad t = \sqrt {\ce{\dfrac {\ce{2 * 25}}{\ce{3,21}}} } = 3,95 \ s }$$
 
El tiempo en llegar al final del pleno inclinado. 

$$ \ce{\textrm{v} = v_0 + a * t \quad ; \quad \textrm{v} = 0 + 3,21 * 3,95 = 12,67 \ m*s^{-1}  } $$

Velocidad con la que llega al plano horizontal. 

**En el plano horizontal**   

Repetimos los puntos anteriores en la superficie horizontal. 

![Diagrama de fuerzas en un plano inclinado](imagenes/tema05/plano_horizontal_fuerzas.png){ style="display: inline-block; vertical-align: middle; width: 30%; height: auto;" }
{: style="text-align: center;" }

**Dinámica**

Calculamos la aceleración que experimenta.

$$
\left.
\begin{aligned}
\text{Eje } y \quad & \ce{\sum F_y = N - P = m * a_y} \\
\\
\text{Eje } x \quad & \ce{\sum F_x = - F_r = m * a_x}
\end{aligned}
\right\}
\quad
\begin{aligned}
& \ce{\hspace{0.5cm} N - P = 0 \quad ; \quad N = P = m * g }  \\
\\
& \ce{\hspace{0.5cm} - F_R = m * a \quad ; \quad - \mu * m * g = m * a} 
\end{aligned}
$$ 

$$\ce{a = - \mu * g = - 0,3 * 9,8 = - 2,94 \ m*s^{-2} }$$ < 0 implica que frena

**Cinemática**

Datos conocidos: $\quad \ce{x_0 = 0 m; \quad \textrm{v} = 0 \ m*s^{-1}; \quad v_0 = 12,67 \ m*s^{-1}; \quad a = - 2,94 \ m*s^{-2} }$


$$ \ce{\textrm{v} = v_0 + a * t \quad ; \quad 0 = 12,67 - 2,94 * t \quad ; \quad t = \dfrac {\ce{12,67}}{\ce{2,94}} = 4,31 \ s}   $$

$$\ce{x = x_0 + v_0 * t + \dfrac {1}{2} * a * t^2 \quad ; \quad  x = 0 + 12,67 * 4,31 - \dfrac {1}{2} * 2,94 * 4,31^2 = 27,30 \ m }$$
 



