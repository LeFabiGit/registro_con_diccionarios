"""Agenda de contactos
Administra una lista de diccionarios para guardar contactos (nombre, teléfono, email)
con funciones para agregar, buscar, eliminar y listar registros.
"""

agenda = []


def agregar_contacto():
  nombre = input("Nombre: ")
  telefono = input("Teléfono: ")
  email = input("Email: ")

  contacto = {"nombre": nombre, "telefono": telefono, "email": email}
  agenda.append(contacto)
  print("Contacto guardado.\n")


def buscar_contacto():
  buscar = input("Nombre a buscar: ")
  encontrado = False

  for c in agenda:
    if c["nombre"].lower() == buscar.lower():
      print(
          f"Encontrado -> Nombre: {c['nombre']}, Tel: {c['telefono']}, Email:"
          f" {c['email']}\n"
      )
      encontrado = True
      break

  if not encontrado:
    print("Contacto no encontrado.\n")


def eliminar_contacto():
  eliminar = input("Nombre del contacto a eliminar: ")
  eliminado = False

  for c in agenda:
    if c["nombre"].lower() == eliminar.lower():
      agenda.remove(c)
      print("Contacto eliminado.\n")
      eliminado = True
      break

  if not eliminado:
    print("No se encontró ese contacto.\n")


def listar_contactos():
  if len(agenda) == 0:
    print("La agenda está vacía.\n")
  else:
    print("\n--- Lista de Contactos ---")
    for c in agenda:
      print(
          f"Nombre: {c['nombre']} | Tel: {c['telefono']} | Email: {c['email']}"
      )
    print()


# Menú principal
while True:
  print("1. Agregar contacto")
  print("2. Buscar contacto")
  print("3. Eliminar contacto")
  print("4. Listar contactos")
  print("5. Salir")

  opcion = input("Elige una opción: ")
  print()

  if opcion == "1":
    agregar_contacto()
  elif opcion == "2":
    buscar_contacto()
  elif opcion == "3":
    eliminar_contacto()
  elif opcion == "4":
    listar_contactos()
  elif opcion == "5":
    print("Saliendo de la agenda...")
    break
  else:
    print("Opción no válida.\n")