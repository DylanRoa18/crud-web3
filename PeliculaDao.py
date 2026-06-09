
from Models import Pelicula, SessionLocal
from sqlalchemy.orm import Session

class PeliculaDao:

    def __init__(self, db_session: Session):
        self.db = db_session

    def crearPelicula(self, idPelicula, titulo, director, anio, genero, duracion, puntuacion):
        nueva_pelicula = Pelicula(
            idPelicula=idPelicula,
            titulo=titulo,
            director=director,
            anio=anio,
            genero=genero,
            duracion=duracion,
            puntuacion=puntuacion
        )
        self.db.add(nueva_pelicula)
        self.db.commit()
        self.db.refresh(nueva_pelicula)  
        return nueva_pelicula

    def busquedaID(self, idPelicula):
        return self.db.query(Pelicula).filter(Pelicula.idPelicula == idPelicula).first()

    def busquedaTitulo(self, titulo):
        return self.db.query(Pelicula).filter(Pelicula.titulo == titulo).first()

    def mostrarTodo(self):
        return self.db.query(Pelicula).all()

    def actualizar(self, idPelicula, nuevo_titulo, nuevo_director, nuevo_anio, nuevo_genero, nuevo_duracion, nuevo_puntuacion):
        pelicula = self.busquedaID(idPelicula)
        if pelicula:
            pelicula.titulo       = nuevo_titulo
            pelicula.director     = nuevo_director
            pelicula.anio         = nuevo_anio
            pelicula.genero       = nuevo_genero
            pelicula.duracion     = nuevo_duracion
            pelicula.puntuacion   = nuevo_puntuacion
            self.db.commit()
        return pelicula

    
    def eliminar(self, idPelicula):
        pelicula = self.busquedaID(idPelicula)
        if pelicula:
            self.db.delete(pelicula)
            self.db.commit()
        return True