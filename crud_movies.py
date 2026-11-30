"""
crud_movies.py
Operaciones CRUD (Create, Read, Update, Delete) sobre la coleccion
sample_mflix.movies en MongoDB Atlas, con un menu sencillo en consola.
"""
from datetime import datetime

from bson import ObjectId
from bson.errors import InvalidId

from conexion import obtener_coleccion, cerrar_conexion

CAMPOS = {"title": 1, "year": 1, "genres": 1, "directors": 1, "imdb.rating": 1}


# ---------------------------- CREATE ----------------------------
def crear_pelicula(titulo, anio, generos, directores, sinopsis=""):
    peliculas = obtener_coleccion()
    documento = {
        "title": titulo,
        "year": anio,
        "genres": generos,
        "directors": directores,
        "plot": sinopsis,
        "imdb": {"rating": None, "votes": 0},
        "lastupdated": datetime.now().isoformat(timespec="seconds"),
        "creado_por_practica": True,
    }
    resultado = peliculas.insert_one(documento)
    return resultado.inserted_id


# ----------------------------- READ -----------------------------
def buscar_por_titulo(titulo, limite=5):
    peliculas = obtener_coleccion()
    filtro = {"title": {"$regex": titulo, "$options": "i"}}
    return list(peliculas.find(filtro, CAMPOS).limit(limite))


def buscar_por_id(id_texto):
    peliculas = obtener_coleccion()
    return peliculas.find_one({"_id": ObjectId(id_texto)})


def mejores_por_genero(genero, limite=5):
    peliculas = obtener_coleccion()
    filtro = {"genres": genero, "imdb.rating": {"$type": "number"}}
    return list(
        peliculas.find(filtro, CAMPOS).sort("imdb.rating", -1).limit(limite)
    )


def contar_peliculas():
    return obtener_coleccion().count_documents({})


# ---------------------------- UPDATE ----------------------------
def actualizar_pelicula(id_texto, cambios):
    peliculas = obtener_coleccion()
    cambios["lastupdated"] = datetime.now().isoformat(timespec="seconds")
    resultado = peliculas.update_one({"_id": ObjectId(id_texto)}, {"$set": cambios})
    return resultado.modified_count


# ---------------------------- DELETE ----------------------------
def eliminar_pelicula(id_texto):
    peliculas = obtener_coleccion()
    resultado = peliculas.delete_one({"_id": ObjectId(id_texto)})
    return resultado.deleted_count


# --------------------------- Utilidades -------------------------
def mostrar(pelicula):
    rating = pelicula.get("imdb", {}).get("rating", "-")
    print(f"  [{pelicula['_id']}] {pelicula.get('title')} ({pelicula.get('year')})"
          f" | Generos: {', '.join(pelicula.get('genres', []))}"
          f" | IMDb: {rating}")


def pedir_lista(mensaje):
    texto = input(mensaje)
    return [x.strip() for x in texto.split(",") if x.strip()]


def menu():
    opciones = """
=========== CRUD peliculas - sample_mflix ===========
 1) Agregar pelicula            (Create)
 2) Buscar por titulo           (Read)
 3) Top 5 de un genero          (Read)
 4) Actualizar pelicula por ID  (Update)
 5) Eliminar pelicula por ID    (Delete)
 6) Contar peliculas
 0) Salir
"""
    while True:
        print(opciones)
        opcion = input("Elige una opcion: ").strip()
        try:
            if opcion == "1":
                titulo = input("Titulo: ")
                anio = int(input("Anio: "))
                generos = pedir_lista("Generos (separados por coma): ")
                directores = pedir_lista("Directores (separados por coma): ")
                sinopsis = input("Sinopsis: ")
                nuevo_id = crear_pelicula(titulo, anio, generos, directores, sinopsis)
                print(f"Pelicula creada con ID: {nuevo_id}")
            elif opcion == "2":
                for p in buscar_por_titulo(input("Texto a buscar: ")):
                    mostrar(p)
            elif opcion == "3":
                for p in mejores_por_genero(input("Genero (ej. Drama): ")):
                    mostrar(p)
            elif opcion == "4":
                id_texto = input("ID de la pelicula: ")
                campo = input("Campo a cambiar (title, year, plot): ")
                valor = input("Nuevo valor: ")
                if campo == "year":
                    valor = int(valor)
                print(f"Documentos modificados: {actualizar_pelicula(id_texto, {campo: valor})}")
            elif opcion == "5":
                id_texto = input("ID de la pelicula: ")
                if input("Seguro? (s/n): ").lower() == "s":
                    print(f"Documentos eliminados: {eliminar_pelicula(id_texto)}")
            elif opcion == "6":
                print(f"Total de peliculas: {contar_peliculas()}")
            elif opcion == "0":
                break
            else:
                print("Opcion no valida")
        except (ValueError, InvalidId) as error:
            print(f"Dato no valido: {error}")
    cerrar_conexion()
    print("Conexion cerrada. Hasta luego!")


if __name__ == "__main__":
    menu()
