class Tarea:

    def __init__(self, id: int, titulo: str, descripcion: str):
        self.id = id
        self.titulo = titulo
        self.descripcion = descripcion

    def diccionario(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "descripcion": self.descripcion
        }