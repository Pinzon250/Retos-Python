"""
Implementar un sistema que calcule la simulutd entre usuarios o productos segun sus valoraciones
• Se puede usar el coseno de los vectores para la similitud de orientacion
• y/o el coeficiente de correlacion de Pearson (Para similitud de comportamientos)


Ejemplo:
USUARIO  PRODUCTO A  PRODUCTO B  PRODUCTO C  PRODUCTO D
U1           5           3           0           1  
U2           4           0           0           1
U3           1           1           0           5
U4           1           0           0           4 
U5           0           1           5           4 

0 = No califico

Coseno de similitud
Se mide el angulo entre dos vectores
                           A * B
            sim(A, B) =  ----------
                        ||A|| * ||B||
Si vale 1 son identicos
Si vale 0 son totalmente diferentes
Si vale -1 opuestos

Pearson
Evaluac la correlacion lineal (Tendencia compartida)
                    SUM(Xi - X')(Yi - Y')
            r = --------------------------------
                RAIZ(SUM(Xi-X')^2 SUM(Yi- Y')^2)
"""

import numpy as np

# Datos Base
ratins = np.array([
    [5, 3, 0, 1],
    [4, 0 ,0, 1],
    [1, 1, 0, 5],
    [1, 0, 0, 4],
    [0, 1, 5, 5]
])

# Similutd del coseno
def similitud_coseno(a, b):
    numerador = np.dot(a, b)
    denominador = np.linalg.norm(a) * np.linalg.norm(b)
    if denominador == 0:
        return 0
    return numerador / denominador


# Similitud de pearson
def similitud_pearson(a, b):
    a_mean = a[a > 0].mean() if np.any(a > 0) else 0