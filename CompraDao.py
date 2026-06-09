from Models import Compra, SessionLocal
from sqlalchemy.orm import Session
from sqlalchemy.orm import Session, joinedload

class CompraDao:

    def __init__(self, db_session: Session):
        self.db = db_session

    def crearCompra(self, idCompra, idCliente, idPelicula, idMetodoPago, fecha, estadoPago):
        nueva_compra = Compra(
            idCompra=idCompra,
            idCliente=idCliente,
            idPelicula=idPelicula,
            idMetodoPago=idMetodoPago,
            fecha=fecha,
            estadoPago=estadoPago,
        )
        self.db.add(nueva_compra)
        self.db.commit()
        self.db.refresh(nueva_compra)
        return nueva_compra

    def busquedaID(self, idCompra):
        return (
            self.db.query(Compra)
            .options(joinedload(Compra.cliente),
                     joinedload(Compra.pelicula),
                     joinedload(Compra.metodo_pago))
            .filter(Compra.idCompra == idCompra)
            .first()
        )

    def busquedaPorCliente(self, idCliente):
        return (
            self.db.query(Compra)
            .options(joinedload(Compra.cliente),
                     joinedload(Compra.pelicula),
                     joinedload(Compra.metodo_pago))
            .filter(Compra.idCliente == idCliente)
            .all()
        )

    def mostrarTodo(self):
        return (
            self.db.query(Compra)
            .options(joinedload(Compra.cliente),
                     joinedload(Compra.pelicula),
                     joinedload(Compra.metodo_pago))
            .all()
        )

    def actualizar(self, idCompra, idCliente_nuevo, idPelicula_nueva, idMetodoPago_nuevo, fecha_nueva, estadoPago_nuevo):
        compra = self.busquedaID(idCompra)
        if compra:
            compra.idCliente = idCliente_nuevo
            compra.idPelicula = idPelicula_nueva
            compra.idMetodoPago = idMetodoPago_nuevo
            compra.fecha = fecha_nueva
            compra.estadoPago = estadoPago_nuevo

            self.db.commit()
        return compra

    def eliminar(self, idCompra):
        compra = self.busquedaID(idCompra)
        if compra:
            self.db.delete(compra)
            self.db.commit()
        return True