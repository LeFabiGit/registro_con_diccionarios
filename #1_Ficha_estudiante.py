"""Ficha de estudiante
Solicita los datos de un estudiante al usuario, los guarda en un diccionario
y muestra la ficha con formato en la consola.
"""

# Pedimos los datos al usuario
nombre = input("Ingresa el nombre del estudiante: ")
edad = int(input("Ingresa la edad: "))
carrera = input("Ingresa la carrera: ")
promedio = float(input("Ingresa el promedio: "))

# Guardamos los datos en un diccionario
estudiante = {
    "nombre": nombre,
    "edad": edad,
    "carrera": carrera,
    "promedio": promedio,
}

# Mostramos la ficha formateada
print("\n--- Ficha del Estudiante ---")
print("Nombre:", estudiante["nombre"])
print("Edad:", estudiante["edad"], "años")
print("Carrera:", estudiante["carrera"])
print("Promedio:", estudiante["promedio"])