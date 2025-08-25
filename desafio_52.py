
class Libro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor

# Crear un libro con Pablo Neruda como autor
libro = Libro("Los versos del capitán", "Pablo Neruda")

# Mostrar el autor
print(libro.autor)  # Resultado: Pablo Neruda

# Cambiar el autor
libro.autor = "Gabriela Mistral"
print(libro.autor)  # Resultado: Gabriela Mistral
