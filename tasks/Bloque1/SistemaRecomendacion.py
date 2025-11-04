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
Evaluar la correlacion lineal (Tendencia compartida)
                    SUM(Xi - X')(Yi - Y')
            r = --------------------------------
                RAIZ(SUM(Xi-X')^2 SUM(Yi- Y')^2)
"""

import numpy as np

# Datos Base
ratings = np.array([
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
    b_mean = b[b > 0].mean() if np.any(b > 0) else 0
    a_centered = np.where(a > 0, a - a_mean, 0)
    b_centered = np.where(b > 0, b - b_mean, 0)
    numerador = np.sum(a_centered * b_centered)
    denominador = np.sqrt(np.sum(a_centered**2) * np.sum(b_centered**2))
    if denominador == 0:
        return 0
    return numerador / denominador

n_usuarios = ratings.shape[0]
for i in range(n_usuarios):
    for j in range(i + 1, n_usuarios):
        sim_cos = similitud_coseno(ratings[i], ratings[j])
        sim_pearson = similitud_pearson(ratings[i], ratings[j])
        print(f"Sim(U{i+1}, U{j+1}) -> Coseno: {sim_cos: .3f} | Pearson: {sim_pearson: .3f}")