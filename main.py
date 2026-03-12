from libro import Libro
from db_connection import obtener_conexion, crear_tabla, guardar_libro

def main():
    conexion = None
    try:
        conexion = obtener_conexion()
        
        cursor = conexion.cursor()
        crear_tabla(cursor)
        cursor.close()
        
        
        libro4 = Libro("The Martian", "76565", "Andy Weir")
        libro5 = Libro("La Biblia", "876543", "Dios")
        libro6 = Libro("El Senor de los Anillos", "234567", "JRR Tolkien")
        
        guardar_libro(conexion, libro4)
        guardar_libro(conexion, libro5)
        guardar_libro(conexion, libro6)
        
    except Exception as error:
        print(f"Error: {error}")
    finally:
        if conexion and conexion.is_connected():
            conexion.close()
            print("Conexión cerrada")

if __name__ == "__main__":
    main()
