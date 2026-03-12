class Libro:
    def __init__(self, nombre, isbn, autor):
        self.nombre = nombre
        self.isbn = isbn
        self.autor = autor
    
    def __str__(self):
        return f"Libro: {self.nombre}, ISBN: {self.isbn}, Autor: {self.autor}"
