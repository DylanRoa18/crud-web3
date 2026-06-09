from Models import Alquiler, SessionLocal
from sqlalchemy.orm import Session
from sqlalchemy.orm import Session, joinedload

class AlquilerDao:

    def __init__(self, db_session: Session):
        self.db = db_session

    def crearAlquiler(self, idAlquiler, idCliente, idPelicula, fechaInicio, fechaFin, estado):
        nuevo_alquiler = Alquiler(
            idAlquiler=idAlquiler,
            idCliente=idCliente,
            idPelicula=idPelicula,
            fechaInicio=fechaInicio,
            fechaFin=fechaFin,
            estado=estado,
        )
        self.db.add(nuevo_alquiler)
        self.db.commit()
        self.db.refresh(nuevo_alquiler)
        return nuevo_alquiler

    def busquedaID(self, idAlquiler):
        return (self.db.query(Alquiler)
        .options(joinedload(Alquiler.cliente), joinedload(Alquiler.pelicula))
        .filter(Alquiler.idAlquiler == idAlquiler).first())

    def busquedaPorCliente(self, idCliente):
        return (self.db.query(Alquiler)
        .options(joinedload(Alquiler.cliente), joinedload(Alquiler.pelicula))
        .filter(Alquiler.idCliente == idCliente).all())

    def mostrarTodo(self):
        return (self.db.query(Alquiler)
        .options(joinedload(Alquiler.cliente), joinedload(Alquiler.pelicula))
        .all())

    def actualizar(self, idAlquiler, idCliente_nuevo, idPelicula_nueva, fechaInicio_nueva, fechaFin_nueva, estado_nuevo):
        alquiler = self.busquedaID(idAlquiler)
        if alquiler:
            alquiler.idCliente = idCliente_nuevo
            alquiler.idPelicula = idPelicula_nueva
            alquiler.fechaInicio = fechaInicio_nueva
            alquiler.fechaFin = fechaFin_nueva
            alquiler.estado = estado_nuevo

            self.db.commit()
        return alquiler

    def eliminar(self, idAlquiler):
        alquiler = self.busquedaID(idAlquiler)
        if alquiler:
            self.db.delete(alquiler)
            self.db.commit()
        return True