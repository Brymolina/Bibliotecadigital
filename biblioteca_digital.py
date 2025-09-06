# Sistema de Gestión de Biblioteca Digital
# Este programa que se ha creado emplea libros, usuarios y préstamos en una biblioteca digital.

# Clase Libro
class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        # guardo titulo y autor como tupla porque no cambian
        self.datos = (titulo, autor)
        self.categoria = categoria
        self.isbn = isbn

    def __str__(self):
        return f"{self.datos[0]} - {self.datos[1]} ({self.categoria}, ISBN: {self.isbn})"


# Clase Usuario
class Usuario:
    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.prestados = []  # lista con los libros prestados

    def __str__(self):
        return f"{self.nombre} (ID: {self.id_usuario})"


# Clase Biblioteca
class Biblioteca:
    def __init__(self):
        self.libros = {}       # diccionario con ISBN como clave
        self.usuarios = {}     # diccionario con ID como clave
        self.ids = set()       # conjunto para asegurar IDs únicos

    # añadir o quitar libros
    def agregar_libro(self, libro):
        if libro.isbn not in self.libros:
            self.libros[libro.isbn] = libro
            print("Libro agregado:", libro)
        else:
            print("Ese ISBN ya existe.")

    def quitar_libro(self, isbn):
        if isbn in self.libros:
            borrado = self.libros.pop(isbn)
            print("Libro eliminado:", borrado)
        else:
            print("No se encontró el libro.")

    # registrar o dar de baja usuarios
    def registrar_usuario(self, usuario):
        if usuario.id_usuario not in self.ids:
            self.usuarios[usuario.id_usuario] = usuario
            self.ids.add(usuario.id_usuario)
            print("Usuario registrado:", usuario)
        else:
            print("El ID ya existe.")

    def baja_usuario(self, id_usuario):
        if id_usuario in self.usuarios:
            eliminado = self.usuarios.pop(id_usuario)
            self.ids.remove(id_usuario)
            print("Usuario dado de baja:", eliminado)
        else:
            print("Usuario no encontrado.")

    # prestar o devolver libros
    def prestar_libro(self, id_usuario, isbn):
        if id_usuario in self.usuarios and isbn in self.libros:
            libro = self.libros.pop(isbn)
            self.usuarios[id_usuario].prestados.append(libro)
            print(f"{libro} prestado a {self.usuarios[id_usuario].nombre}")
        else:
            print("No se pudo prestar (usuario o libro no existe).")

    def devolver_libro(self, id_usuario, isbn):
        if id_usuario in self.usuarios:
            usuario = self.usuarios[id_usuario]
            for libro in usuario.prestados:
                if libro.isbn == isbn:
                    usuario.prestados.remove(libro)
                    self.libros[isbn] = libro
                    print("Libro devuelto:", libro)
                    return
            print("Ese libro no estaba prestado a este usuario.")
        else:
            print("Usuario no encontrado.")

    # buscar libros
    def buscar(self, tipo, valor):
        encontrados = []
        for libro in self.libros.values():
            if tipo == "titulo" and libro.datos[0].lower() == valor.lower():
                encontrados.append(libro)
            elif tipo == "autor" and libro.datos[1].lower() == valor.lower():
                encontrados.append(libro)
            elif tipo == "categoria" and libro.categoria.lower() == valor.lower():
                encontrados.append(libro)

        if encontrados:
            print("Resultados:")
            for l in encontrados:
                print("-", l)
        else:
            print("Nada encontrado.")

    # listar libros prestados
    def listar_prestados(self, id_usuario):
        if id_usuario in self.usuarios:
            usuario = self.usuarios[id_usuario]
            if usuario.prestados:
                print(f"Libros prestados a {usuario.nombre}:")
                for l in usuario.prestados:
                    print("-", l)
            else:
                print(f"{usuario.nombre} no tiene libros prestados.")
        else:
            print("Usuario no existe.")


# Pruebas rápidas
if __name__ == "__main__":
    mi_biblioteca = Biblioteca()

    # libros
    l1 = Libro("El Principito", "Antoine de Saint-Exupéry", "Infantil", "001")
    l2 = Libro("1984", "George Orwell", "Novela", "002")
    l3 = Libro("Curso de Python", "Charles Severance", "Programación", "003")

    mi_biblioteca.agregar_libro(l1)
    mi_biblioteca.agregar_libro(l2)
    mi_biblioteca.agregar_libro(l3)

    # usuarios
    u1 = Usuario("Bryan Molina", "U1")
    u2 = Usuario("María Olaya", "U2")

    mi_biblioteca.registrar_usuario(u1)
    mi_biblioteca.registrar_usuario(u2)

    # prestar y devolver
    mi_biblioteca.prestar_libro("U1", "001")
    mi_biblioteca.listar_prestados("U1")

    mi_biblioteca.devolver_libro("U1", "001")
    mi_biblioteca.listar_prestados("U1")

    # búsqueda
    mi_biblioteca.buscar("autor", "George Orwell")