"""Catálogo de películas
Administra una lista de diccionarios con datos de películas e implementa
funciones para filtrar por género, filtrar por año, ordenar por duración
y calcular la duración promedio.
"""

catalogo = [
    {
        "titulo": "Inception",
        "director": "Christopher Nolan",
        "anio": 2010,
        "genero": "Ciencia Ficción",
        "duracion": 148,
    },
    {
        "titulo": "Coco",
        "director": "Lee Unkrich",
        "anio": 2017,
        "genero": "Animación",
        "duracion": 105,
    },
    {
        "titulo": "Interstellar",
        "director": "Christopher Nolan",
        "anio": 2014,
        "genero": "Ciencia Ficción",
        "duracion": 169,
    },
    {
        "titulo": "Toy Story",
        "director": "John Lasseter",
        "anio": 1995,
        "genero": "Animación",
        "duracion": 81,
    },
    {
        "titulo": "Parasite",
        "director": "Bong Joon-ho",
        "anio": 2019,
        "genero": "Drama",
        "duracion": 132,
    },
]


def filtrar_por_genero(genero):
  print(f"\n--- Películas de género: {genero} ---")
  encontradas = False
  for p in catalogo:
    if p["genero"].lower() == genero.lower():
      print(
          f"- {p['titulo']} ({p['anio']}) | Dir: {p['director']} |"
          f" {p['duracion']} min"
      )
      encontradas = True
  if not encontradas:
    print("No hay películas de ese género.")


def filtrar_por_anio(anio):
  print(f"\n--- Películas estrenadas después de {anio} ---")
  encontradas = False
  for p in catalogo:
    if p["anio"] > anio:
      print(f"- {p['titulo']} ({p['anio']}) | {p['genero']}")
      encontradas = True
  if not encontradas:
    print("No hay películas posteriores a ese año.")


def ordenar_por_duracion(ascendente=True):
  # Hacemos una copia de la lista para no desordenar la original
  lista_ordenada = catalogo.copy()
  n = len(lista_ordenada)

  # Ordenamiento burbuja por duración
  for i in range(n - 1):
    for j in range(n - 1 - i):
      if ascendente:
        condicion = (
            lista_ordenada[j]["duracion"] > lista_ordenada[j + 1]["duracion"]
        )
      else:
        condicion = (
            lista_ordenada[j]["duracion"] < lista_ordenada[j + 1]["duracion"]
        )

      if condicion:
        aux = lista_ordenada[j]
        lista_ordenada[j] = lista_ordenada[j + 1]
        lista_ordenada[j + 1] = aux

  orden = "Ascendente" if ascendente else "Descendente"
  print(f"\n--- Películas ordenadas por duración ({orden}) ---")
  for p in lista_ordenada:
    print(f"- {p['titulo']}: {p['duracion']} min")


def calcular_promedio_duracion():
  suma = 0
  for p in catalogo:
    suma = suma + p["duracion"]
  promedio = suma / len(catalogo)
  print(f"\nDuración promedio del catálogo: {promedio:.1f} minutos")


# Pruebas de las funciones
gen = input("Ingresa un género para filtrar (ej. Animación, Ciencia Ficción): ")
filtrar_por_genero(gen)

anio_buscar = int(input("\nMostrar películas después del año (ej. 2012): "))
filtrar_por_anio(anio_buscar)

ordenar_por_duracion(ascendente=True)
ordenar_por_duracion(ascendente=False)
calcular_promedio_duracion()