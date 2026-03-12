import mysql.connector

def obtener_conexion():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="usuario_biblioteca",
            password="Af3ijzcx_q2geyw67d_000",
            database="biblioteca",
            port=8889. 
        )
        print("Conexión exitosa a MySQL")
        return conexion
    except mysql.connector.Error as error:
        print(f"Error de conexión a MySQL: {error}")
        raise

def crear_tabla(cursor):
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS libros (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(255) NOT NULL,
            isbn VARCHAR(50) NOT NULL UNIQUE,
            autor VARCHAR(255) NOT NULL
        )
    """)

def guardar_libro(conexion, libro):
    cursor = conexion.cursor()
    try:
        cursor.execute(
            "INSERT INTO libros (nombre, isbn, autor) VALUES (%s, %s, %s)",
            (libro.nombre, libro.isbn, libro.autor)
        )
        conexion.commit()
        print(f"Libro guardado exitosamente: {libro}")
    except mysql.connector.Error as error:
        print(f"Error al guardar el libro: {error}")
        conexion.rollback()
    finally:
        cursor.close()
