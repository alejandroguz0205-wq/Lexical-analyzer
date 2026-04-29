# Librería que permite trabajar con expresiones regulares
import re

# -------------------------
# DEFINICIÓN DE TOKENS
# -------------------------
# Cada tupla representa:
# (nombre_del_token, expresión_regular)
tokens = [
    ('NUMBER', r'\d+'),                 # Números enteros
    ('STRING', r'\".*?\"'),             # Cadenas entre comillas

    ('IGUAL', r'=='),                  # Operador ==
    ('DIFERENTE', r'!='),              # Operador !=

    ('ASSIGN', r'='),                  # Asignación =
    ('PLUS', r'\+'),                   # Suma +
    ('MINUS', r'-'),                   # Resta -
    ('MULT', r'\*'),                   # Multiplicación *
    ('DIV', r'/'),                     # Division /
    ('MENORQ', r'<'),                  # Menor que <
    ('MAYORQ', r'>'),                  # Mayor que >

    ('LPAREN', r'\('),                 # Paréntesis izquierdo (
    ('RPAREN', r'\)'),                 # Paréntesis derecho )
    ('SEMICOLON', r';'),               # Punto y coma ;

    ('ID', r'[a-zA-Z][a-zA-Z0-9]*'),   # Identificadores (variables)

    ('SKIP', r'[ \t\n]+'),             # Espacios, tabs y saltos de línea (se ignoran)
    ('COMMENT', r'//.*'),              # Comentarios tipo // (se ignoran)
]

# -------------------------
# PALABRAS RESERVADAS
# -------------------------
# Si un ID coincide con alguna de estas, se convierte en KEYWORD
keywords = {
    'entero', 'cadena', 'booleano',
    'si', 'sino', 'imprimir', 'leer', 
    'and', 'or', 'not',
    'pf2025', 'decl', 'inicio', 'fin'
}


# -------------------------
# FUNCIÓN PRINCIPAL DEL LEXER
# -------------------------
def lexer(code):

    # Lista donde se guardarán los tokens generados
    result = []

    # Variables para llevar control de línea y columna
    line = 1
    col = 1

    # Copia del código original (para mostrar errores correctamente)
    original_code = code  

    # Mientras aún haya código por analizar
    while code:

        # Variable para saber si algún patrón hizo match
        match = None

        # Recorre todos los tokens definidos
        for token_type, pattern in tokens:

            # Compila la expresión regular
            regex = re.compile(pattern)

            # Intenta hacer match al inicio del código
            match = regex.match(code)

            # Si encuentra coincidencia
            if match:

                # Obtiene el texto que coincide
                text = match.group(0)

                # -------------------------
                # ACTUALIZAR LÍNEA Y COLUMNA
                # -------------------------
                lines = text.split('\n')

                # Si el texto contiene saltos de línea
                if len(lines) > 1:
                    line += len(lines) - 1           # aumenta número de líneas
                    col = len(lines[-1]) + 1         # columna final
                else:
                    col += len(text)                 # avanza en la misma línea

                # -------------------------
                # DETECCIÓN DE KEYWORDS
                # -------------------------
                # Si es identificador pero coincide con palabra reservada
                if token_type == 'ID' and text in keywords:
                    token_type = 'KEYWORD'

                # -------------------------
                # GUARDAR TOKEN
                # -------------------------
                # Ignora espacios y comentarios
                if token_type not in ['SKIP', 'COMMENT']:
                    result.append((token_type, text))

                # -------------------------
                # AVANZAR EN EL CÓDIGO
                # -------------------------
                # Elimina la parte ya reconocida
                code = code[len(text):]

                # Sale del for para continuar con el siguiente fragmento
                break

        # -------------------------
        # ERROR LÉXICO
        # -------------------------
        # Si ningún patrón coincidió
        if not match:

            # Obtiene la línea donde ocurrió el error
            error_line = original_code.split('\n')[line - 1]

            # Lanza error con detalle (línea, columna y marcador)
            raise SyntaxError(
                f"Error léxico en línea {line}, columna {col}\n"
                f"{error_line}\n"
                f"{' ' * (col - 1)}^"
            )

    # Devuelve la lista de tokens generados
    return result