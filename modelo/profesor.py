class profesor:
    def __init__(self, nombre, asignatura, semestre, antiguedad):
        self.nombre=nombre
        self.asignatura=asignatura
        self.semestre=semestre
        self.antiguedad=antiguedad
    def datos_profesor(self):
        return (f"nombre: {self.nombre}) profesion: {self.asignatura}")