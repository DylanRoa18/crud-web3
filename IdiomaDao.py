
from Models import Idioma, SessionLocal
from sqlalchemy.orm import Session

class IdiomaDao:

    def __init__(self, db_session: Session):
        self.db = db_session

    def crearIdioma(self, idIdioma, nombre, nombre_nativo, codigo_iso):
        nuevo_idioma = Idioma(
            idIdioma=idIdioma,
            nombre=nombre,
            nombre_nativo=nombre_nativo,
            codigo_iso=codigo_iso,
        )
        self.db.add(nuevo_idioma)
        self.db.commit()
        self.db.refresh(nuevo_idioma)  
        return nuevo_idioma

    def busquedaID(self, idIdioma):
        return self.db.query(Idioma).filter(Idioma.idIdioma == idIdioma).first()

    def busquedaNombre(self, nombre):
        return self.db.query(Idioma).filter(Idioma.nombre == nombre).first()

    def mostrarTodo(self):
        return self.db.query(Idioma).all()

    def actualizar(self, idIdioma, nombre_nuevo, nombre_nativo_nuevo, codigo_iso_nuevo):
        idioma = self.busquedaID(idIdioma)
        if idioma:
            idioma.nombre          = nombre_nuevo
            idioma.nombre_nativo   = nombre_nativo_nuevo
            idioma.codigo_iso      = codigo_iso_nuevo
        
            self.db.commit()
        return idioma
    
    def eliminar(self, idIdioma):
        idioma = self.busquedaID(idIdioma)
        if idioma:
            self.db.delete(idioma)
            self.db.commit()
        return True