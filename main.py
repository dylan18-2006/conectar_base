from config.db import Database 
from services.usuario_service import UsuarioService
from models.docentes import Docente

def main():
    db = Database()
    db.connect()

    service = UsuarioService(db)

    while True:
        print("\n1.Crear")
        print("2.Listar")
        print("3.Actualizar")
        print("4.Eliminar")
        print("5.Salir")

        op = input("Opcion: ")

        if op == "1":
            id_docente = input("id_docente: ")
            id_usuario = input("id_usuario: ")
            Especialidad = input("Especialidad: ")
            service.crear(Docente(id_docente,id_usuario, Especialidad))

        elif op == "2":
            for u in service.listar():
                print(u)

        elif op == "3":
            id_docente = int(input("id_docente: "))
            id_usuario = input("id_usuario: ")
            Especialidad = input("Especialidad: ")
            service.actializar(Docente(id_docente, id_usuario, Especialidad))

        elif op == "4":
            id_docente = int(input("id_docente: "))
            service.eliminar(id_docente)

        elif op == "5":
            db.close()
            break

if __name__ =="__main__":
    main()