from profesor import profesor
class profesor_asociado (profesor):

    def __init__(self, nombre, asignatura, antiguedad):
        super().__init__(nombre, asignatura)
        self.antiguedad=antiguedad

        def datos_profesor(self):
        return (f"nombre: {self.nombre}) asignatura: {self.asignatura} antiguedad: {self.antiguedad}")

        def años_faltantes_retiro(self):
            return 25-self.antiguedad