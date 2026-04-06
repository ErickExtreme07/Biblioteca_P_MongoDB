from database_mongo import obtener_coleccion
from bson.objectid import ObjectId

def agregar_libro(titulo, autor, genero, estado):
    coleccion = obtener_coleccion()
    if coleccion is not None:
        libro = {
            "titulo": titulo,
            "autor": autor,
            "genero": genero,
            "estado": estado
        }
        resultado = coleccion.insert_one(libro)
        print(f"✅ Libro agregado con ID: {resultado.inserted_id}")

def ver_libros():
    coleccion = obtener_coleccion()
    if coleccion is not None:
        libros = list(coleccion.find())
        if not libros:
            print("📭 La biblioteca está vacía.")
        return libros
    return []

def actualizar_libro(id_str, campo, nuevo_valor):
    coleccion = obtener_coleccion()
    if coleccion is not None:
        try:
            # MongoDB usa ObjectId para sus IDs únicos
            resultado = coleccion.update_one(
                {"_id": ObjectId(id_str)},
                {"$set": {campo: nuevo_valor}}
            )
            if resultado.matched_count > 0:
                print("✅ Libro actualizado con éxito.")
            else:
                print("⚠️ No se encontró un libro con ese ID.")
        except Exception as e:
            print(f"❌ Error en el formato del ID o datos: {e}")

def eliminar_libro(id_str):
    coleccion = obtener_coleccion()
    if coleccion is not None:
        try:
            coleccion.delete_one({"_id": ObjectId(id_str)})
            print("🗑️ Libro eliminado.")
        except:
            print("❌ ID no válido.")

def buscar_libros(campo, valor):
    coleccion = obtener_coleccion()
    if coleccion is not None:
        # Búsqueda flexible usando expresiones regulares (insensible a mayúsculas)
        query = {campo: {"$regex": valor, "$options": "i"}}
        resultados = list(coleccion.find(query))
        return resultados
    return []
