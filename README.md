# Actividad 6.9 - Aplicacion Python con MongoDB Atlas

CRUD (Create, Read, Update, Delete) sobre la coleccion `movies` de la base `sample_mflix` en MongoDB Atlas.

**Alumno:** Mauricio Belmonte Roman - Bases de Datos No Relacionales, UACH Facultad de Ingenieria.

## Archivos
- `conexion.py` - conexion a Atlas leyendo `MONGODB_URI` desde `.env`.
- `crud_movies.py` - funciones CRUD y menu interactivo.
- `demo_crud.py` - ejecuta las 4 operaciones seguidas.

## Como correrlo
```bash
pip install -r requirements.txt
cp .env.example .env   # y pon tu cadena de conexion
python demo_crud.py    # demo automatica
python crud_movies.py  # menu interactivo
```
El archivo `.env` esta en `.gitignore` para no subir la contrasena.
