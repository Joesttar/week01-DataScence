import numpy as np

# 1. Creamos un array de 1D y la tranformamos en 2D
data = np.arange(1, 11) # Creamos un array de 1D con números del 1 al 10
matrix = data.reshape(2, 5) # Reshape para convertirlo en una matriz de 2 filas y 5 columnas

# 2. Broadcasting: sumamos un esclalar a toda una matriz
result = matrix * 2
print("Matriz original:\n", matrix)
print("Matriz después de broadcasting:\n", result)