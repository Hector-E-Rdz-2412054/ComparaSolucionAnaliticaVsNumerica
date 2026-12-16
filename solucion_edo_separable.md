# CheckPoint 8 - EDO separable: solucion analitica y metodo de Euler

## 1. Ecuacion diferencial separable

Se considera el problema de valor inicial (PVI):

$\frac{dy}{dt} = -2\,t\,y, \qquad y(0) = 1$

Es **separable** porque el lado derecho se factoriza como un producto de una funcion de $t$ por una funcion de $y$: $f(t, y) = g(t)\,h(y)$ con $g(t) = -2t$ y $h(y) = y$.

### 1.1 Separacion de variables

Se agrupa todo lo que depende de $y$ con $dy$ y todo lo que depende de $t$ con $dt$ (suponiendo $y \neq 0$):

$\frac{dy}{y} = -2\,t\,dt$

### 1.2 Integracion de ambos lados

$\int \frac{dy}{y} = \int -2\,t\,dt$

$\ln|y| = -t^{2} + C_1$

### 1.3 Despeje de $y$

Aplicando exponencial en ambos lados:

$|y| = e^{-t^{2} + C_1} = e^{C_1}\,e^{-t^{2}}$

Definiendo $C = \pm e^{C_1}$ (y admitiendo $C = 0$, que recupera la solucion trivial $y = 0$):

$y(t) = C\,e^{-t^{2}} \qquad \text{(solucion general)}$

### 1.4 Aplicacion de la condicion inicial

Con $y(0) = 1$:

$1 = C\,e^{0} \;\Rightarrow\; C = 1$

### 1.5 Solucion exacta del PVI

$\boxed{\,y(t) = e^{-t^{2}}\,}$

### 1.6 Verificacion

Derivando: $y'(t) = -2t\,e^{-t^{2}} = -2t\,y(t)$, que coincide con la EDO, y $y(0) = e^{0} = 1$ cumple la condicion inicial.

## 2. Metodo de Euler

Intervalo $t \in [0, 1]$, paso $h = 0.2$, numero de pasos $N = (t_f - t_0)/h = 5$.

Formula de recurrencia (Euler explicito):

$t_{n+1} = t_n + h, \qquad y_{n+1} = y_n + h\,f(t_n, y_n) = y_n + h\,(-2\,t_n\,y_n) = y_n\,(1 - 2\,h\,t_n)$

### 2.1 Desarrollo paso a paso

* **Paso 0 → 1:** $t_0 = 0.0$, $y_0 = 1.000000$, $f(t_0, y_0) = -2(0.0)(1.000000) = 0.000000$\
  $y_{1} = 1.000000 + 0.2\,(0.000000) = 1.000000$
* **Paso 1 → 2:** $t_1 = 0.2$, $y_1 = 1.000000$, $f(t_1, y_1) = -2(0.2)(1.000000) = -0.400000$\
  $y_{2} = 1.000000 + 0.2\,(-0.400000) = 0.920000$
* **Paso 2 → 3:** $t_2 = 0.4$, $y_2 = 0.920000$, $f(t_2, y_2) = -2(0.4)(0.920000) = -0.736000$\
  $y_{3} = 0.920000 + 0.2\,(-0.736000) = 0.772800$
* **Paso 3 → 4:** $t_3 = 0.6$, $y_3 = 0.772800$, $f(t_3, y_3) = -2(0.6)(0.772800) = -0.927360$\
  $y_{4} = 0.772800 + 0.2\,(-0.927360) = 0.587328$
* **Paso 4 → 5:** $t_4 = 0.8$, $y_4 = 0.587328$, $f(t_4, y_4) = -2(0.8)(0.587328) = -0.939725$\
  $y_{5} = 0.587328 + 0.2\,(-0.939725) = 0.399383$

### 2.2 Tabla Euler vs. solucion exacta

| n | $t_n$ | $y_n$ (Euler) | $y(t_n)$ exacta $= e^{-t_n^2}$ | Error absoluto | Error relativo (%) |
| - | ----- | ------------- | ------------------------------ | -------------- | ------------------ |
| 0 | 0.0   | 1.000000      | 1.000000                       | 0.000000       | 0.000              |
| 1 | 0.2   | 1.000000      | 0.960789                       | 0.039211       | 4.081              |
| 2 | 0.4   | 0.920000      | 0.852144                       | 0.067856       | 7.963              |
| 3 | 0.6   | 0.772800      | 0.697676                       | 0.075124       | 10.768             |
| 4 | 0.8   | 0.587328      | 0.527292                       | 0.060036       | 11.386             |
| 5 | 1.0   | 0.399383      | 0.367879                       | 0.031504       | 8.564              |

## 3. Conclusiones

* Valor aproximado en $t = 1$: $y_{Euler} = 0.399383$; valor exacto $y(1) = e^{-1} = 0.367879$; error absoluto $0.031504$.
* Error absoluto maximo en la malla: $0.075124$.
* El metodo de Euler es de **primer orden**: el error global es $O(h)$. Reducir $h$ a la mitad reduce el error aproximadamente a la mitad.
* Euler **sobreestima** en toda la malla. Como $y'' = (4t^2 - 2)e^{-t^2}$ es negativa en $[0, 1/\sqrt{2})$ (curva concava), cada paso tangente queda por encima de la curva y el error crece hasta $t = 0.6$; para $t > 1/\sqrt{2} \approx 0.707$ la curva es convexa y el error acumulado empieza a disminuir.

