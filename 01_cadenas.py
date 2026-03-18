print("Parte 1: Declaración de cadenas")

cadena_uno = "Este es un 'texto' declarado con comillas \"dobles\"\nOtra linea"
cadena_dos = "Este es un \"texto\" declarado con comillas 'simples'\nOtra linea"
cadena_tres = """
Texto con comillas triples
Otra linea de texto
"""

print(cadena_uno)
print(cadena_dos)
print(cadena_tres)

print("Parte 2: Elementos de una cadena")

frase = "Buenos días"

# Accedemos a una letra
print(frase[0])

# Accedemos a las letras entre los indices 0 y 3 (sin contar el 3)
print(frase[0:3])

# Accedemos a la ultima letra
print(frase[-1])

# El tercer parametro me permite poner caracteres a ignorar
print(frase[0:5:3])

# Volteamos la palabra
print(frase[::-1])

print("Parte 3: Operaciónes con cadenas")
