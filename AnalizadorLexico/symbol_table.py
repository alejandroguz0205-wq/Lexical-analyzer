# Diccionario global que funcionará como tabla de símbolos
# Aquí se almacenarán las variables declaradas en el programa
# Formato: { nombre_variable : (tipo, valor) }
symbol_table = {}

# Función para declarar una variable
def declare_variable(tipo, nombre, valor):
    # Agrega una nueva entrada a la tabla de símbolos
    # 'nombre' es la clave del diccionario
    # (tipo, valor) es una tupla que guarda el tipo de dato y su valor
    symbol_table[nombre] = (tipo, valor)

# Función para guardar la tabla de símbolos en un archivo
def save_symbol_table():
    # Abre (o crea) el archivo "progfte.tab" en modo escritura ("w")
    # Si el archivo ya existe, se sobrescribe
    with open("progfte.tab", "w") as f:
        
        # Recorre cada elemento del diccionario
        # k = nombre de la variable
        # v = tupla (tipo, valor)
        for k, v in symbol_table.items():
            
            # Escribe en el archivo cada variable en formato texto
            # Ejemplo de salida: x: ('entero', 10)
            f.write(f"{k}: {v}\n")