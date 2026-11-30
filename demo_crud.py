"""
demo_crud.py
Corre las cuatro operaciones CRUD una tras otra para mostrar que funcionan.
Crea una pelicula de prueba, la consulta, la actualiza y al final la elimina,
asi la coleccion queda igual que al principio.
"""
from crud_movies import (crear_pelicula, buscar_por_id, buscar_por_titulo,
                         mejores_por_genero, actualizar_pelicula,
                         eliminar_pelicula, contar_peliculas, mostrar)
from conexion import cerrar_conexion


def titulo(texto):
    print("\n" + "=" * 60)
    print(texto)
    print("=" * 60)


titulo("0) Conexion a MongoDB Atlas - sample_mflix.movies")
total_inicial = contar_peliculas()
print(f"Peliculas en la coleccion: {total_inicial}")

titulo("1) CREATE - insertar una pelicula nueva")
nuevo_id = crear_pelicula(
    "Practica CRUD UACH", 2026, ["Drama", "Comedy"],
    ["Mauricio Belmonte"], "Pelicula de prueba para la actividad 6.9")
print(f"Pelicula insertada con _id: {nuevo_id}")
print(f"Ahora hay {contar_peliculas()} peliculas")

titulo("2) READ - consultar documentos")
print("Pelicula recien creada:")
mostrar(buscar_por_id(str(nuevo_id)))
print("\nBusqueda por titulo que contenga 'Matrix':")
for p in buscar_por_titulo("Matrix"):
    mostrar(p)
print("\nTop 5 peliculas de Sci-Fi por calificacion IMDb:")
for p in mejores_por_genero("Sci-Fi"):
    mostrar(p)

titulo("3) UPDATE - modificar la pelicula de prueba")
modificados = actualizar_pelicula(str(nuevo_id), {
    "title": "Practica CRUD UACH (Editada)", "year": 2025,
    "imdb.rating": 9.5})
print(f"Documentos modificados: {modificados}")
mostrar(buscar_por_id(str(nuevo_id)))

titulo("4) DELETE - eliminar la pelicula de prueba")
eliminados = eliminar_pelicula(str(nuevo_id))
print(f"Documentos eliminados: {eliminados}")
print(f"Buscar de nuevo por _id: {buscar_por_id(str(nuevo_id))}")
print(f"Peliculas al final: {contar_peliculas()} (al inicio: {total_inicial})")

cerrar_conexion()
print("\nCRUD completado correctamente.")
