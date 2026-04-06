from pymongo import MongoClient, errors

# Configuración de conexión (Local Docker)
MONGO_URI = "mongodb://localhost:27017/"

def obtener_coleccion():
    try:
        cliente = MongoClient(MONGO_URI, serverSelectionTimeoutMS=2000)
        # Forzar una conexión para validar si el servidor está activo
        cliente.server_info()
        db = cliente['biblioteca_personal']
        return db['libros']
    except errors.ServerSelectionTimeoutError:
        print("❌ Error: No se pudo conectar a MongoDB. ¿Está corriendo el contenedor?")
        return None
