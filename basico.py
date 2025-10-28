# ----------------------------------------------------
# PRIMER PROGRAMA EN PYTHON: "Hola Mundo"
# ----------------------------------------------------
print("Hola, bienvenido a Python") # Esto muestra texto en pantalla
# ----------------------------------------------------
# VARIABLES Y TIPOS DE DATOS
# ----------------------------------------------------
nombre = "Tefry" # Una cadena de texto (string)
edad = 18 # Un número entero (int)
altura = 1.75 # Un número decimal (float)
es_estudiante = True # Un valor booleano (True o False)
print("Nombre:", nombre)
print("Edad:", edad)
print("Altura:", altura)
print("¿Es estudiante?", es_estudiante)
# ----------------------------------------------------
# ENTRADA DE DATOS
# ----------------------------------------------------
# input siempre devuelve texto, por eso hay que convertirlo si necesitamos un número
usuario = input("Escribe tu nombre: ")
print("Encantado de conocerte,", usuario)
# ----------------------------------------------------
# OPERACIONES BÁSICAS
# ----------------------------------------------------
a = 10
b = 3
print("Suma:", a + b)
print("Resta:", a - b)
print("Multiplicación:", a * b)
print("División:", a / b)
print("División entera:", a // b) # sin decimales
print("Resto de la división:", a % b)
# ----------------------------------------------------
# CONDICIONALES
# ----------------------------------------------------
if edad >= 18:
    print(nombre, "es mayor de edad")
else:
    print(nombre, "es menor de edad")
# ----------------------------------------------------
# BUCLES
# ----------------------------------------------------
# Bucle for (contar de 1 a 5)
for i in range(1, 6):
    print("Número:", i)
# Bucle while (repite hasta que la condición sea falsa)
contador = 0
while contador < 3:
    print("Contador vale:", contador)
    contador += 1 # equivalente a contador = contador + 1
# ----------------------------------------------------
# FUNCIONES
# ----------------------------------------------------
def saludar(persona):
    """Esta función recibe un nombre y saluda."""
    print("Hola,", persona, "¡bienvenido a Python!")

saludar(usuario) # Llamada a la función
# ----------------------------------------------------
# LISTAS (colecciones de datos)
# ----------------------------------------------------
frutas = ["manzana", "plátano", "pera"]
print("Lista de frutas:", frutas)
print("Primera fruta:", frutas[0]) # posición 0
print("Última fruta:", frutas[-1]) # posición desde el final
# Recorremos la lista
for fruta in frutas:
    print("Me gusta la", fruta)