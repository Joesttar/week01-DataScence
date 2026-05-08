import pandas as pd

# Creamos un diccionario para nuestro DataFrame
data = {
    'producto': ['Laptop', 'Mouse', 'Monitor', 'Teclado'],
    'precio': ['1200', '25', '300', '50'],
    'stock': [10, 50, 20, 30]
}

# Creamos el DataFrame a partir del diccionario
df = pd.DataFrame(data)
df.set_index('producto', inplace=True) # Establecemos la columna 'producto' como índice del DataFrame

# utilizamos iloc y loc para acceder a los datos
print(df.loc['Monitor', 'precio']) # Accedemos a la fila del monitor utilizando loc
print(df.iloc[2:4]) # Accedemos a las filas 2 y 3 utilizando iloc

# agregamos una nueva columna  
df['Valor_inventario'] = df['precio'].astype(int) * df['stock']