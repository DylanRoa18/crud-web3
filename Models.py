

from sqlalchemy import create_engine, Column, Integer, String, Text, Float, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from sqlalchemy.orm import relationship

Base = declarative_base()

connection_string = "mysql+mysqlconnector://root:Root@localhost:3306/web"
engine = create_engine(connection_string, echo=True)
SessionLocal = sessionmaker(bind=engine)

class Cliente(Base):
    __tablename__ = 'cliente'

    id_Cliente = Column(Integer, primary_key=True, autoincrement=True)
    cedula = Column(Integer, nullable=False, unique=True)
    nombre = Column(String(55), nullable=False)
    apellido = Column(String(55), nullable=False)
    contraseña = Column(String(20), nullable=False)
    puntos = Column(Integer, default=0)
    correo = Column(String(45), nullable=False, unique=True)

class Pelicula(Base):
    __tablename__ = 'peliculas'

    idPelicula = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(100), nullable=False)
    director = Column(String(100))
    anio = Column(Integer)
    genero = Column(String(50))
    duracion = Column(Integer)  
    puntuacion = Column(Float)

class Idioma(Base):
    __tablename__ = 'idiomas'

    idIdioma = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(50), nullable=False)
    nombre_nativo = Column(String(50))
    codigo_iso = Column(String(5), unique=True, nullable=False)

class MetodoPago(Base):
    __tablename__ = 'metodo_pago'

    idMetodoPago = Column(Integer, primary_key=True, autoincrement=True)
    redFinanciera = Column(String(100), nullable=False)
    banco = Column(String(100), nullable=False)

class Compra(Base):
    __tablename__ = 'compra'

    idCompra = Column(Integer, primary_key=True, autoincrement=True)

    idCliente = Column(Integer, ForeignKey('cliente.id_Cliente'), nullable=False)
    idPelicula = Column(Integer, ForeignKey('peliculas.idPelicula'), nullable=False)
    idMetodoPago = Column(Integer, ForeignKey('metodo_pago.idMetodoPago'), nullable=False)

    fecha = Column(String(50), nullable=False)
    estadoPago = Column(String(50), nullable=False)

    cliente = relationship("Cliente")
    pelicula = relationship("Pelicula")
    metodo_pago = relationship("MetodoPago")

class Alquiler(Base):
    __tablename__ = 'alquiler'

    idAlquiler = Column(Integer, primary_key=True, autoincrement=True)

    idCliente = Column(Integer, ForeignKey('cliente.id_Cliente'), nullable=False)
    idPelicula = Column(Integer, ForeignKey('peliculas.idPelicula'), nullable=False)

    fechaInicio = Column(String(50), nullable=False)
    fechaFin = Column(String(50), nullable=False)
    estado = Column(String(50), nullable=False)

    cliente = relationship("Cliente")
    pelicula = relationship("Pelicula")

Base.metadata.create_all(engine)