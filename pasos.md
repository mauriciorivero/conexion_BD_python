# Conexión a Base de Datos MySQL con Python

## Objetivo de Aprendizaje

En esta clase aprenderemos a conectar Python con una base de datos MySQL **sin usar frameworks**, usando únicamente la librería `mysql-connector-python`.

Al finalizar sabrás:
- Crear y gestionar una conexión a MySQL
- Crear tablas desde Python
- Insertar registros con manejo de errores
- Organizar el código en clases y módulos

---

## Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:

1. **MySQL Server** — motor de base de datos (puedes usar MAMP, XAMPP o MySQL nativo)
2. **Python 3.x** — lenguaje de programación
3. **UV** — gestor de dependencias moderno para Python

> **Verificación rápida:**
> ```bash
> python --version
> uv --version
> ```

---

## Paso 1 — Crear la Base de Datos en MySQL

Abre tu cliente MySQL (Workbench, terminal, phpMyAdmin) y ejecuta:

```sql
CREATE DATABASE biblioteca;
```

Esto crea la base de datos vacía donde guardaremos los libros.

> La tabla se creará automáticamente desde Python en pasos siguientes.

---

## Paso 2 — Inicializar el Proyecto con UV

UV es el gestor de dependencias que usaremos. Para inicializar un proyecto nuevo:

```bash
uv init conexion-bd
cd conexion-bd
```

Si clonas el proyecto existente, solo ejecuta:

```bash
uv sync
```

Esto lee el archivo `pyproject.toml` e instala todas las dependencias necesarias.

---

## Paso 3 — Instalar el Conector de MySQL

Para agregar `mysql-connector-python` al proyecto:

```bash
uv add mysql-connector-python
```

UV actualiza automáticamente `pyproject.toml` y `uv.lock`.

El archivo `pyproject.toml` queda así:

```toml
[project]
name = "conexion-bd"
version = "0.1.0"
requires-python = ">=3.14"
dependencies = [
    "mysql-connector-python>=9.6.0",
]
```

---

## Paso 4 — La Clase `Libro` (`libro.py`)

Creamos un **modelo de datos** para representar un libro:

```python
class Libro:
    def __init__(self, nombre, isbn, autor):
        self.nombre = nombre
        self.isbn = isbn
        self.autor = autor

    def __str__(self):
        return f"Libro: {self.nombre}, ISBN: {self.isbn}, Autor: {self.autor}"
```

### ¿Por qué una clase?
- Agrupa los datos relacionados en un solo objeto
- Hace el código más legible y reutilizable
- `__str__` permite imprimir el objeto de forma amigable

---

## Paso 5 — Función de Conexión (`db_connection.py`)

### `obtener_conexion()`

Establece la conexión con MySQL:

```python
import mysql.connector

def obtener_conexion():
    conexion = mysql.connector.connect(
        host="localhost",
        user="usuario_biblioteca",
        password="tu_contraseña",
        database="biblioteca",
        port=3306
    )
    print("Conexión exitosa a MySQL")
    return conexion
```

> Ajusta `user`, `password` y `port` según tu configuración local.

---

## Paso 6 — Función para Crear la Tabla (`db_connection.py`)

### `crear_tabla(cursor)`

Crea la tabla `libros` si no existe:

```python
def crear_tabla(cursor):
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS libros (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(255) NOT NULL,
            isbn VARCHAR(50) NOT NULL UNIQUE,
            autor VARCHAR(255) NOT NULL
        )
    """)
```

### Estructura de la tabla

| Campo    | Tipo         | Descripción                   |
|----------|--------------|-------------------------------|
| `id`     | INT PK AUTO  | Identificador único           |
| `nombre` | VARCHAR(255) | Título del libro              |
| `isbn`   | VARCHAR(50)  | Código ISBN (único)           |
| `autor`  | VARCHAR(255) | Nombre del autor              |

---

## Paso 7 — Función para Guardar un Libro (`db_connection.py`)

### `guardar_libro(conexion, libro)`

Inserta un libro en la base de datos con manejo de errores:

```python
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
```

### Conceptos clave
- **`commit()`** — confirma la transacción en la BD
- **`rollback()`** — deshace la operación si ocurre un error
- **`%s`** — parámetros seguros que previenen inyección SQL

---

## Paso 8 — El Script Principal (`main.py`)

Orquesta todo el flujo de la aplicación:

```python
from libro import Libro
from db_connection import obtener_conexion, crear_tabla, guardar_libro

def main():
    conexion = None
    try:
        conexion = obtener_conexion()

        cursor = conexion.cursor()
        crear_tabla(cursor)
        cursor.close()

        libro1 = Libro("The Martian", "76565", "Andy Weir")
        libro2 = Libro("La Biblia", "876543", "Dios")
        libro3 = Libro("El Senor de los Anillos", "234567", "JRR Tolkien")

        guardar_libro(conexion, libro1)
        guardar_libro(conexion, libro2)
        guardar_libro(conexion, libro3)

    except Exception as error:
        print(f"Error: {error}")
    finally:
        if conexion and conexion.is_connected():
            conexion.close()
            print("Conexión cerrada")

if __name__ == "__main__":
    main()
```

### Flujo del programa
1. Conectar a MySQL
2. Crear la tabla si no existe
3. Crear instancias de `Libro`
4. Guardar cada libro en la BD
5. Cerrar la conexión siempre (bloque `finally`)

---

## Paso 9 — Ejecutar la Aplicación

Con UV, ejecuta el script principal:

```bash
uv run main.py
```

### Salida esperada

```
Conexión exitosa a MySQL
Libro guardado exitosamente: Libro: The Martian, ISBN: 76565, Autor: Andy Weir
Libro guardado exitosamente: Libro: La Biblia, ISBN: 876543, Autor: Dios
Libro guardado exitosamente: Libro: El Senor de los Anillos, ISBN: 234567, Autor: JRR Tolkien
Conexión cerrada
```

---

## Resumen del Flujo Completo

```
main.py
  │
  ├── obtener_conexion()    → Conexión a MySQL
  ├── crear_tabla(cursor)   → CREATE TABLE IF NOT EXISTS
  │
  ├── Libro("The Martian", ...) → Objeto Python
  └── guardar_libro(conexion, libro)
          │
          ├── INSERT INTO libros VALUES (...)
          ├── commit() ✅  o  rollback() ❌
          └── cursor.close()
```

---

## Conceptos Aprendidos

- **OOP en Python** — clases, atributos, métodos especiales (`__str__`)
- **Conexión a BD** — `mysql.connector.connect()`
- **DDL desde Python** — `CREATE TABLE IF NOT EXISTS`
- **DML desde Python** — `INSERT INTO` con parámetros seguros
- **Transacciones** — `commit()` y `rollback()`
- **Buenas prácticas** — cierre de conexiones con `finally`, separación en módulos
