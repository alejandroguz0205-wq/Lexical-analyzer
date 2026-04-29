# Importa la función lexer (análisis léxico)
from lexer import lexer

# Importa la función para limpiar el código (quitar comentarios, espacios, etc.)
from utils import clean_code

# Importa la clase Parser (análisis sintáctico y tabla de símbolos)
from parser import Parser


# -------------------------
# FUNCIÓN PARA GUARDAR TOKENS
# -------------------------
def save_tokens(tokens):
    # Abre (o crea) el archivo progfte.tok en modo escritura
    with open("progfte.tok", "w") as f:
        
        # Recorre cada token generado por el lexer
        for t in tokens:
            
            # Escribe cada token en una línea del archivo
            f.write(f"{t}\n")


# -------------------------
# PROGRAMA PRINCIPAL
# -------------------------
if __name__ == "__main__":

    # Abre el archivo de código fuente en modo lectura
    with open("progfte.txt", "r") as f:
        
        # Lee todo el contenido del archivo y lo guarda en la variable 'code'
        code = f.read()

    # Bloque para manejo de errores (léxicos o sintácticos)
    try:
        # -------------------------
        # 1. LIMPIEZA DEL CÓDIGO
        # -------------------------
        
        # Elimina comentarios, espacios innecesarios, etc.
        clean = clean_code(code)
        
        # Guarda el código limpio en el archivo progfte.dep
        with open("progfte.dep", "w") as f:
            f.write(clean)

        # -------------------------
        # 2. ANÁLISIS LÉXICO
        # -------------------------
        
        # Convierte el código fuente en una lista de tokens
        tokens = lexer(code)
        
        # Guarda los tokens generados en el archivo progfte.tok
        save_tokens(tokens)

        # -------------------------
        # 3. ANÁLISIS SINTÁCTICO
        # -------------------------
        
        # Crea una instancia del parser con los tokens
        parser = Parser(tokens)
        
        # Ejecuta el análisis sintáctico y construye la tabla de símbolos
        symbol_table = parser.parse()
        
        # Guarda la tabla de símbolos en un archivo (ej. progfte.sym)
        parser.save_symbol_table()

        # -------------------------
        # MENSAJE FINAL
        # -------------------------
        
        # Indica que todo el proceso terminó correctamente
        print("Análisis terminado correctamente")

    # -------------------------
    # MANEJO DE ERRORES
    # -------------------------
    except SyntaxError as e:
        
        # Mensaje general de error
        print("\n❌ ERROR DETECTADO:")
        
        # Muestra el detalle del error (línea, columna, etc.)
        print(e)