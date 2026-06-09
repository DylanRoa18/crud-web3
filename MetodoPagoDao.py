from Models import MetodoPago, SessionLocal
from sqlalchemy.orm import Session

class MetodoPagoDao:

    def __init__(self, db_session: Session):
        self.db = db_session

    def crearMetodoPago(self, idMetodoPago, redFinanciera, banco):
        nuevo_metodo_pago = MetodoPago(
            idMetodoPago=idMetodoPago,
            redFinanciera=redFinanciera,
            banco=banco,
        )
        self.db.add(nuevo_metodo_pago)
        self.db.commit()
        self.db.refresh(nuevo_metodo_pago)
        return nuevo_metodo_pago

    def busquedaID(self, idMetodoPago):
        return self.db.query(MetodoPago).filter(MetodoPago.idMetodoPago == idMetodoPago).first()

    def busquedaRedFinanciera(self, redFinanciera):
        return self.db.query(MetodoPago).filter(MetodoPago.redFinanciera == redFinanciera).first()

    def mostrarTodo(self):
        return self.db.query(MetodoPago).all()

    def actualizar(self, idMetodoPago, redFinanciera_nueva, banco_nuevo):
        metodo_pago = self.busquedaID(idMetodoPago)
        if metodo_pago:
            metodo_pago.redFinanciera = redFinanciera_nueva
            metodo_pago.banco = banco_nuevo

            self.db.commit()
        return metodo_pago

    def eliminar(self, idMetodoPago):
        metodo_pago = self.busquedaID(idMetodoPago)
        if metodo_pago:
            self.db.delete(metodo_pago)
            self.db.commit()
        return True