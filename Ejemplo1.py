import numpy as np


matriz = np.random.rand(5, 5) # Creamos una matriz con numero aleatorios de tamaño 5x5
print("Matriz original:\n", matriz)

# Broadcasting: restamos la media de cada columna
media_matriz = np.mean(matriz, axis=0) # Calculamos la media de cada columna
matriz_resultado = matriz - media_matriz # Restamos la media de cada columna a cada elemento de la matriz

print("Matriz después de restar la media de cada columna:\n", matriz_resultado)