# Función para limpiar el código fuente
# Elimina comentarios y líneas vacías
def clean_code(code):

    # Divide el código en una lista de líneas usando el salto de línea como separador
    lines = code.split("\n")

    # Lista donde se guardarán las líneas limpias
    clean = []

    # Recorre cada línea del código
    for line in lines:

        # Elimina comentarios tipo // 
        # Divide la línea en dos partes y se queda con la parte antes del comentario
        line = line.split("//")[0]

        # Verifica si la línea no está vacía (ignora espacios en blanco)
        if line.strip():

            # Elimina espacios al inicio y final de la línea
            # y la agrega a la lista de líneas limpias
            clean.append(line.strip())

    # Une todas las líneas limpias en un solo string sin saltos de línea
    return "".join(clean).replace(" ", "")