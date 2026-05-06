from models.docentes import Docente

class UsuarioService:
    def __init__(self, db):
        self.db = db 

    def crear(self, Docente):
        cursor = self.db.get__cursor()
        cursor.execute(
            "INSERT INTO docentes (id_docente, id_usuario, Especialidad) VALUES (%s, %s)",
            (Docente.id_docente, Docente.id_usuario, Docente.Especialidad)
        )
        self.db.commit()

    def listar(self):
        cursor = self.db.get__cursor()
        cursor.execute("SELECT * FROM docente")
        datos = cursor.fetchall()

        Docente = []
        for d in datos:
            Docente.append(Docente(d[1], d[2], d[0]))
        return Docente
    def actializar(self, Docente):
       cursor = self.db.get__cursor()
       cursor.execute(
          "UPDATE docente SET id_docente=%s, id_usuario=%s Especialidad=%s",
          (Docente.id_docente, Docente.id_usuario, Docente.Especialidad)
       )
       self.db.commit()

    def eliminar(self, id_docente):
       cursor= self.db.get__cursor()
       cursor.execute("DELETE FRO Docente id_docente=%s", (id_docente,))
       self.db.commit()

        
    