class Docente: 
    def __init__(self, id_docente, id_usuario, Especialidad):
        self.id_docente = id_docente
        self.id_usuario = id_usuario
        self.Especialidad = Especialidad

    def __str__(self):
        return f"{self.id_docente}-{self.id_usuario}-{self.Especialidad}"
    
