# Proyecto de Conexión a Base de Datos MySQL con Python

Este proyecto demuestra cómo conectarse a una base de datos MySQL usando Python sin frameworks, solo con las bibliotecas estándar.

## Estructura del Proyecto

- `libro.py`: Clase Libro con atributos nombre, isbn y autor
- `main.py`: Script principal que crea la conexión, tabla y guarda libros en la BD

## Requisitos Previos

1. **MySQL Server** instalado y ejecutándose
2. **Python 3.x** instalado
3. **UV** para gestión de dependencias

## Configuración de la Base de Datos

Antes de ejecutar el proyecto, crea la base de datos en MySQL:

```sql
CREATE DATABASE biblioteca;
```

## Configuración de Credenciales

Edita el archivo `main.py` y ajusta las credenciales de conexión según tu configuración:

```python
conexion = mysql.connector.connect(
    host="localhost",      # Cambiar si es necesario
    user="root",           # Tu usuario de MySQL
    password="",           # Tu contraseña de MySQL
    database="biblioteca"  # Nombre de la base de datos
)
```

## Instalación de Dependencias

El proyecto ya está inicializado con UV. Las dependencias se instalan automáticamente:

```bash
uv sync
```

## Ejecución

Para ejecutar el proyecto:

```bash
uv run main.py
```

## Funcionalidades

- Conexión a MySQL usando `mysql.connector`
- Creación automática de tabla `libros` si no existe
- Inserción de libros con manejo de errores
- Cierre seguro de conexiones

## Estructura de la Tabla

```sql
CREATE TABLE libros (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    isbn VARCHAR(50) NOT NULL UNIQUE,
    autor VARCHAR(255) NOT NULL
)
```
