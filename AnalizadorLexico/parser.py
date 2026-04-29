# Definición de la clase Parser
class Parser:

    # Constructor de la clase
    def __init__(self, tokens):
        # Guarda la lista de tokens generados por el lexer
        self.tokens = tokens
        
        # Inicializa la tabla de símbolos como un diccionario vacío
        # Formato: { nombre_variable : (tipo, valor) }
        self.symbol_table = {}

    # Método principal que construye la tabla de símbolos
    def parse(self):
        # Índice para recorrer la lista de tokens
        i = 0

        # Recorre todos los tokens
        while i < len(self.tokens):
            # Token actual
            token = self.tokens[i]

            # -------------------------
            # DETECCIÓN DE DECLARACIONES
            # -------------------------
            # Verifica si el token es una palabra clave de tipo de dato
            if token[0] == 'KEYWORD' and token[1] in ['entero', 'cadena', 'booleano']:
                
                # Guarda el tipo de dato (entero, cadena, booleano)
                tipo = token[1]

                # Verifica que el siguiente token sea un identificador (nombre de variable)
                if i + 1 < len(self.tokens) and self.tokens[i + 1][0] == 'ID':
                    
                    # Obtiene el nombre de la variable
                    nombre = self.tokens[i + 1][1]
                    
                    # Inicializa el valor como None (por si no hay asignación)
                    valor = None

                    # -------------------------
                    # VERIFICAR ASIGNACIÓN (=)
                    # -------------------------
                    # Verifica si después del ID hay un '='
                    if (i + 2 < len(self.tokens) and 
                        self.tokens[i + 2][0] == 'ASSIGN'):

                        # Verifica que exista un token después del '='
                        if i + 3 < len(self.tokens):
                            
                            # Token que contiene el valor asignado
                            val_token = self.tokens[i + 3]

                            # -------------------------
                            # TIPOS DE VALOR
                            # -------------------------

                            # Si es un número
                            if val_token[0] == 'NUMBER':
                                valor = int(val_token[1])  # Convierte a entero

                            # Si es una cadena (texto entre comillas)
                            elif val_token[0] == 'STRING':
                                valor = val_token[1][1:-1]  # Quita las comillas

                            # Si es un booleano (true / false)
                            elif val_token[0] == 'KEYWORD' and val_token[1] in ['true', 'false']:
                                valor = True if val_token[1] == 'true' else False

                            # Si es otra variable (referencia)
                            elif val_token[0] == 'ID':
                                valor = f"ref({val_token[1]})"

                            # Si es algo más complejo (ej: operación)
                            else:
                                valor = "EXPRESION"

                    # -------------------------
                    # GUARDAR EN TABLA DE SÍMBOLOS
                    # -------------------------
                    # Guarda la variable en el diccionario
                    self.symbol_table[nombre] = (tipo, valor)

            # Avanza al siguiente token
            i += 1

        # Retorna la tabla de símbolos completa
        return self.symbol_table

    # -------------------------
    # GUARDAR TABLA EN ARCHIVO
    # -------------------------
    def save_symbol_table(self):
        
        # Abre o crea el archivo progfte.sym en modo escritura
        with open("progfte.sym", "w") as f:
            
            # Recorre cada variable en la tabla
            for nombre, (tipo, valor) in self.symbol_table.items():
                
                # Escribe cada variable en formato:
                # nombre : (tipo, valor)
                f.write(f"{nombre} : ({tipo},{valor})\n")