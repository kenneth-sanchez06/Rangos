# Cálculo de Dominio en 2D con Divide y Vencerás en Python

Script en Python que genera puntos aleatorios en el plano cartesiano, los ordena por coordenada `x` mediante merge sort, calcula cuántos puntos dominan a cada punto usando una estrategia de divide y vencerás y grafica los resultados junto con su contador de dominio mediante `matplotlib`.

## Tecnologías
- Python 3
- `matplotlib` (`matplotlib.pyplot`)
- Librería estándar de Python (`random`)

## Estructura del proyecto
```text
├── Punto.py
├── GeneraPuntos.py
└── README.md
```
## Funcionamiento
Punto.py: Define la clase Punto con coordenadas x e y, un atributo contador inicializado en 0 y el método __repr__ para mostrar su estado en consola.
GeneraPuntos.py:
- crear_lista(longitud): Genera una lista de instancias de Punto con coordenadas enteras aleatorias entre 1 y 10.
- ordena y mezclar: Ordenan la lista de puntos de forma ascendente según p.x aplicando merge sort.
- divide_sectores y dominio_total: Dividen recursivamente la lista en mitades izquierda y derecha y comparan pares para incrementar contador en los puntos de la derecha dominados por puntos de la izquierda.
- graficar(lista_puntos): Dibuja los puntos en un plano de 0 a 11 con cuadrícula y etiqueta cada punto con su valor de contador.
  
## Ejecución
- Clona o descarga Punto.py y GeneraPuntos.py en el mismo directorio.
- Asegúrate de tener matplotlib instalado en tu entorno de Python.

## Autor 
Angel Kenneth Sánchez Sandoval
