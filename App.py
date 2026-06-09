

from flask import Flask, request, jsonify, render_template
from Models import SessionLocal
from PeliculaDao import PeliculaDao
from IdiomaDao import IdiomaDao
from MetodoPagoDao import MetodoPagoDao
from CompraDao import CompraDao
from AlquilerDao import AlquilerDao
from flask_cors import CORS

App = Flask(__name__)
CORS(App)

@App.route("/")
def index():
    return render_template("Pelicula.html")

@App.route("/idiomas-view")
def idiomas_view():
    return render_template("Idioma.html")

@App.route("/metodospago-view")
def metodospago_view():
    return render_template("MetodoPago.html")

@App.route("/compras-view")
def compras_view():
    return render_template("Compra.html")

@App.route("/alquileres-view")
def alquileres_view():
    return render_template("Alquiler.html")

def get_dao_pelicula():
    session = SessionLocal()
    return PeliculaDao(session), session


def pelicula_to_dict(pelicula):
    return {
        "idPelicula": pelicula.idPelicula,
        "titulo": pelicula.titulo,
        "director": pelicula.director,
        "anio": pelicula.anio,
        "genero": pelicula.genero,
        "duracion": pelicula.duracion,
        "puntuacion": pelicula.puntuacion
    }

@App.route("/peliculas", methods=["POST"])
def crear_pelicula():
    data = request.get_json()

    for campo in ["idPelicula", "titulo", "director", "anio", "genero", "duracion", "puntuacion"]: 
        if campo not in data:
            return jsonify({"error": f"Campo requerido faltante: '{campo}'"}), 400

    dao, session = get_dao_pelicula()
    try:
        pelicula = dao.crearPelicula(
            idPelicula=data["idPelicula"],
            titulo=data["titulo"],
            director=data["director"],
            anio=data["anio"],
            genero=data["genero"],
            duracion=data["duracion"],
            puntuacion=data["puntuacion"],
        )
        return jsonify(pelicula_to_dict(pelicula)), 201
    except Exception as e:
        session.rollback()         
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()             


@App.route("/peliculas", methods=["GET"])
def obtener_todas_pelis():
    dao, session = get_dao_pelicula()
    try:
        peliculas = dao.mostrarTodo()
        return jsonify([pelicula_to_dict(p) for p in peliculas]), 200
    finally:
        session.close()


@App.route("/peliculas/titulo/<string:titulo>", methods=["GET"])
def obtener_por_titulo_peli(titulo):
    dao, session = get_dao_pelicula()
    try:
        pelicula = dao.busquedaTitulo(titulo)
        if not pelicula:
            return jsonify({"error": f"No existe la Pelicula con Nombre='{titulo}'"}), 404
        return jsonify(pelicula_to_dict(pelicula)), 200
    finally:
        session.close()


@App.route("/peliculas/<int:idPelicula>", methods=["GET"])
def obtener_por_id_peli(idPelicula):
    dao, session = get_dao_pelicula()
    try:
        pelicula = dao.busquedaID(idPelicula)
        if not pelicula:
            return jsonify({"error": f"No existe Pelicula con ID={idPelicula}"}), 404
        return jsonify(pelicula_to_dict(pelicula)), 200
    finally:
        session.close()


@App.route("/peliculas/<int:idPelicula>", methods=["PUT"])
def actualizar_peli(idPelicula):
    data = request.get_json()

    for campo in ["idPelicula", "titulo", "director", "anio", "genero", "duracion", "puntuacion"]: 
        if campo not in data:
            return jsonify({"error": f"Campo requerido faltante: '{campo}'"}), 400

    dao, session = get_dao_pelicula()
    try:
        pelicula = dao.actualizar(
            idPelicula=idPelicula,
            nuevo_titulo=data["titulo"],
            nuevo_director=data["director"],
            nuevo_anio=data["anio"],
            nuevo_genero=data["genero"],
            nuevo_duracion=data["duracion"],
            nuevo_puntuacion=data["puntuacion"],
        )
        if not pelicula:
            return jsonify({"error": f"No existe Pelicula con ID={idPelicula}"}), 404
        return jsonify(pelicula_to_dict(pelicula)), 200
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()


@App.route("/peliculas/<int:idPelicula>", methods=["DELETE"])
def eliminar_peli(idPelicula):
    dao, session = get_dao_pelicula()
    try:
        if not dao.busquedaID(idPelicula):
            return jsonify({"error": f"No existe Pelicula con ID={idPelicula}"}), 404
        dao.eliminar(idPelicula)
        return jsonify({"mensaje": f"Pelicula ID={idPelicula} eliminada correctamente"}), 200
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

############################################################
############################################################

def get_dao_idioma():
    session = SessionLocal()
    return IdiomaDao(session), session

def idioma_to_dict(idioma):
    return {
          "idIdioma":      idioma.idIdioma,
          "nombre":        idioma.nombre,       
          "nombre_nativo": idioma.nombre_nativo, 
          "codigo_iso":    idioma.codigo_iso,          
    }

@App.route("/idiomas", methods=["POST"])
def crear_idioma():
    data = request.get_json()

    for campo in ["idIdioma", "nombre", "nombre_nativo", "codigo_iso"]: 
        if campo not in data:
            return jsonify({"error": f"Campo requerido faltante: '{campo}'"}), 400

    dao, session = get_dao_idioma()
    try:
        idioma = dao.crearIdioma(
            idIdioma=data["idIdioma"],
            nombre=data["nombre"],
            nombre_nativo=data["nombre_nativo"],
            codigo_iso=data["codigo_iso"]
        )
        return jsonify(idioma_to_dict(idioma)), 201
    except Exception as e:
        session.rollback()         
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()             


@App.route("/idiomas", methods=["GET"])
def obtener_todas_idioma():
    dao, session = get_dao_idioma()
    try:
        idiomas = dao.mostrarTodo()
        return jsonify([idioma_to_dict(p) for p in idiomas]), 200
    finally:
        session.close()


@App.route("/idiomas/nombre/<string:nombre>", methods=["GET"])
def obtener_por_nombre_idioma(nombre):
    dao, session = get_dao_idioma()
    try:
        idioma = dao.busquedaNombre(nombre)
        if not idioma:
            return jsonify({"error": f"No existe el Idioma con Nombre='{nombre}'"}), 404
        return jsonify(idioma_to_dict(idioma)), 200
    finally:
        session.close()


@App.route("/idiomas/<int:idIdioma>", methods=["GET"])
def obtener_por_id_idioma(idIdioma):
    dao, session = get_dao_idioma()
    try:
        idioma = dao.busquedaID(idIdioma)
        if not idioma:
            return jsonify({"error": f"No existe Idioma con ID={idIdioma}"}), 404
        return jsonify(idioma_to_dict(idioma)), 200
    finally:
        session.close()


@App.route("/idiomas/<int:idIdioma>", methods=["PUT"])
def actualizar_idioma(idIdioma):
    data = request.get_json()

    for campo in ["idIdioma", "nombre", "nombre_nativo", "codigo_iso"]: 
        if campo not in data:
            return jsonify({"error": f"Campo requerido faltante: '{campo}'"}), 400

    dao, session = get_dao_idioma()
    try:
        idioma = dao.actualizar(
            idIdioma=idIdioma,
            nombre_nuevo=data["nombre"],
            nombre_nativo_nuevo=data["nombre_nativo"],
            codigo_iso_nuevo=data["codigo_iso"],
        )
        if not idioma:
            return jsonify({"error": f"No existe Idioma con ID={idIdioma}"}), 404
        return jsonify(idioma_to_dict(idioma)), 200
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()


@App.route("/idiomas/<int:idIdioma>", methods=["DELETE"])
def eliminar_idioma(idIdioma):
    dao, session = get_dao_idioma()
    try:
        if not dao.busquedaID(idIdioma):
            return jsonify({"error": f"No existe Idioma con ID={idIdioma}"}), 404
        dao.eliminar(idIdioma)
        return jsonify({"mensaje": f"Idioma ID={idIdioma} eliminada correctamente"}), 200
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

##########################################################################
##########################################################################

def get_dao_pago():
    session = SessionLocal()
    return MetodoPagoDao(session), session

def metodo_pago_to_dict(metodo_pago):
    return {
        "idMetodoPago":  metodo_pago.idMetodoPago,
        "redFinanciera": metodo_pago.redFinanciera,
        "banco":         metodo_pago.banco,
    }

@App.route("/metodos_pago", methods=["POST"])
def crear_metodo_pago():
    data = request.get_json()

    for campo in ["idMetodoPago", "redFinanciera", "banco"]:
        if campo not in data:
            return jsonify({"error": f"Campo requerido faltante: '{campo}'"}), 400

    dao, session = get_dao_pago()
    try:
        metodo_pago = dao.crearMetodoPago(
            idMetodoPago=data["idMetodoPago"],
            redFinanciera=data["redFinanciera"],
            banco=data["banco"]
        )
        return jsonify(metodo_pago_to_dict(metodo_pago)), 201
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()


@App.route("/metodos_pago", methods=["GET"])
def obtener_todos_metodos_pago():
    dao, session = get_dao_pago()
    try:
        metodos_pago = dao.mostrarTodo()
        return jsonify([metodo_pago_to_dict(p) for p in metodos_pago]), 200
    finally:
        session.close()


@App.route("/metodos_pago/red/<string:redFinanciera>", methods=["GET"])
def obtener_por_red(redFinanciera):
    dao, session = get_dao_pago()
    try:
        metodo_pago = dao.busquedaRedFinanciera(redFinanciera)
        if not metodo_pago:
            return jsonify({"error": f"No existe Metodo de Pago con Red Financiera='{redFinanciera}'"}), 404
        return jsonify(metodo_pago_to_dict(metodo_pago)), 200
    finally:
        session.close()


@App.route("/metodos_pago/<int:idMetodoPago>", methods=["GET"])
def obtener_por_id_metodo_pago(idMetodoPago):
    dao, session = get_dao_pago()
    try:
        metodo_pago = dao.busquedaID(idMetodoPago)
        if not metodo_pago:
            return jsonify({"error": f"No existe Metodo de Pago con ID={idMetodoPago}"}), 404
        return jsonify(metodo_pago_to_dict(metodo_pago)), 200
    finally:
        session.close()


@App.route("/metodos_pago/<int:idMetodoPago>", methods=["PUT"])
def actualizar_metodo_pago(idMetodoPago):
    data = request.get_json()

    for campo in ["idMetodoPago", "redFinanciera", "banco"]:
        if campo not in data:
            return jsonify({"error": f"Campo requerido faltante: '{campo}'"}), 400

    dao, session = get_dao_pago()
    try:
        metodo_pago = dao.actualizar(
            idMetodoPago=idMetodoPago,
            redFinanciera_nueva=data["redFinanciera"],
            banco_nuevo=data["banco"],
        )
        if not metodo_pago:
            return jsonify({"error": f"No existe Metodo de Pago con ID={idMetodoPago}"}), 404
        return jsonify(metodo_pago_to_dict(metodo_pago)), 200
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()


@App.route("/metodos_pago/<int:idMetodoPago>", methods=["DELETE"])
def eliminar_metodo_pago(idMetodoPago):
    dao, session = get_dao_pago()
    try:
        if not dao.busquedaID(idMetodoPago):
            return jsonify({"error": f"No existe Metodo de Pago con ID={idMetodoPago}"}), 404
        dao.eliminar(idMetodoPago)
        return jsonify({"mensaje": f"Metodo de Pago ID={idMetodoPago} eliminado correctamente"}), 200
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

##############################################################################
##############################################################################

def get_dao_compra():
    session = SessionLocal()
    return CompraDao(session), session

def compra_to_dict(compra):
    return {
        "idCompra":          compra.idCompra,
        "idCliente":         compra.idCliente,
        "nombreCliente":     compra.cliente.nombre      if compra.cliente      else None,
        "apellidoCliente":   compra.cliente.apellido    if compra.cliente      else None,
        "correoCliente":     compra.cliente.correo      if compra.cliente      else None,
        "idPelicula":        compra.idPelicula,
        "tituloPelicula":    compra.pelicula.titulo      if compra.pelicula     else None,
        "idMetodoPago":      compra.idMetodoPago,
        "redFinanciera":     compra.metodo_pago.redFinanciera if compra.metodo_pago else None,
        "banco":             compra.metodo_pago.banco        if compra.metodo_pago else None,
        "fecha":             str(compra.fecha),
        "estadoPago":        compra.estadoPago,
    }


@App.route("/compras", methods=["POST"])
def crear_compra():
    data = request.get_json()

    for campo in ["idCompra", "idCliente", "idPelicula", "idMetodoPago", "fecha", "estadoPago"]:
        if campo not in data:
            return jsonify({"error": f"Campo requerido faltante: '{campo}'"}), 400

    dao, session = get_dao_compra()
    try:
        compra = dao.crearCompra(
            idCompra=data["idCompra"],
            idCliente=data["idCliente"],
            idPelicula=data["idPelicula"],
            idMetodoPago=data["idMetodoPago"],
            fecha=data["fecha"],
            estadoPago=data["estadoPago"],
        )
        return jsonify(compra_to_dict(compra)), 201
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()


@App.route("/compras", methods=["GET"])
def obtener_todas_compras():
    dao, session = get_dao_compra()
    try:
        compras = dao.mostrarTodo()
        return jsonify([compra_to_dict(c) for c in compras]), 200
    finally:
        session.close()


@App.route("/compras/<int:idCompra>", methods=["GET"])
def obtener_por_id_compra(idCompra):
    dao, session = get_dao_compra()
    try:
        compra = dao.busquedaID(idCompra)
        if not compra:
            return jsonify({"error": f"No existe Compra con ID={idCompra}"}), 404
        return jsonify(compra_to_dict(compra)), 200
    finally:
        session.close()


@App.route("/compras/cliente/<int:idCliente>", methods=["GET"])
def obtener_por_cliente(idCliente):
    dao, session = get_dao_compra()
    try:
        compras = dao.busquedaPorCliente(idCliente)
        if not compras:
            return jsonify({"error": f"No existen compras para el Cliente ID={idCliente}"}), 404
        return jsonify([compra_to_dict(c) for c in compras]), 200
    finally:
        session.close()


@App.route("/compras/<int:idCompra>", methods=["PUT"])
def actualizar_compra(idCompra):
    data = request.get_json()

    for campo in ["idCompra", "idCliente", "idPelicula", "idMetodoPago", "fecha", "estadoPago"]:
        if campo not in data:
            return jsonify({"error": f"Campo requerido faltante: '{campo}'"}), 400

    dao, session = get_dao_compra()
    try:
        compra = dao.actualizar(
            idCompra=idCompra,
            idCliente_nuevo=data["idCliente"],
            idPelicula_nueva=data["idPelicula"],
            idMetodoPago_nuevo=data["idMetodoPago"],
            fecha_nueva=data["fecha"],
            estadoPago_nuevo=data["estadoPago"],
        )
        if not compra:
            return jsonify({"error": f"No existe Compra con ID={idCompra}"}), 404
        return jsonify(compra_to_dict(compra)), 200
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()


@App.route("/compras/<int:idCompra>", methods=["DELETE"])
def eliminar_compra(idCompra):
    dao, session = get_dao_compra()
    try:
        if not dao.busquedaID(idCompra):
            return jsonify({"error": f"No existe Compra con ID={idCompra}"}), 404
        dao.eliminar(idCompra)
        return jsonify({"mensaje": f"Compra ID={idCompra} eliminada correctamente"}), 200
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

#################################################################################
#################################################################################

def get_dao_alquiler():
    session = SessionLocal()
    return AlquilerDao(session), session


def alquiler_to_dict(alquiler):
    return {
        "idAlquiler":      alquiler.idAlquiler,
        "idCliente":       alquiler.idCliente,
        "nombreCliente":   alquiler.cliente.nombre    if alquiler.cliente  else None,
        "apellidoCliente": alquiler.cliente.apellido  if alquiler.cliente  else None,
        "correoCliente":   alquiler.cliente.correo    if alquiler.cliente  else None,
        "idPelicula":      alquiler.idPelicula,
        "tituloPelicula":  alquiler.pelicula.titulo   if alquiler.pelicula else None,
        "fechaInicio":     str(alquiler.fechaInicio),
        "fechaFin":        str(alquiler.fechaFin),
        "estado":          alquiler.estado,
    }


@App.route("/alquileres", methods=["POST"])
def crear_alquiler():
    data = request.get_json()

    for campo in ["idAlquiler", "idCliente", "idPelicula", "fechaInicio", "fechaFin", "estado"]:
        if campo not in data:
            return jsonify({"error": f"Campo requerido faltante: '{campo}'"}), 400

    dao, session = get_dao_alquiler()
    try:
        alquiler = dao.crearAlquiler(
            idAlquiler=data["idAlquiler"],
            idCliente=data["idCliente"],
            idPelicula=data["idPelicula"],
            fechaInicio=data["fechaInicio"],
            fechaFin=data["fechaFin"],
            estado=data["estado"],
        )
        return jsonify(alquiler_to_dict(alquiler)), 201
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()


@App.route("/alquileres", methods=["GET"])
def obtener_todos_alquileres():
    dao, session = get_dao_alquiler()
    try:
        alquileres = dao.mostrarTodo()
        return jsonify([alquiler_to_dict(a) for a in alquileres]), 200
    finally:
        session.close()


@App.route("/alquileres/<int:idAlquiler>", methods=["GET"])
def obtener_por_id_alquiler(idAlquiler):
    dao, session = get_dao_alquiler()
    try:
        alquiler = dao.busquedaID(idAlquiler)
        if not alquiler:
            return jsonify({"error": f"No existe Alquiler con ID={idAlquiler}"}), 404
        return jsonify(alquiler_to_dict(alquiler)), 200
    finally:
        session.close()


@App.route("/alquileres/cliente/<int:idCliente>", methods=["GET"])
def obtener_alquileres_por_cliente(idCliente):
    dao, session = get_dao_alquiler()
    try:
        alquileres = dao.busquedaPorCliente(idCliente)
        if not alquileres:
            return jsonify({"error": f"No existen alquileres para el Cliente ID={idCliente}"}), 404
        return jsonify([alquiler_to_dict(a) for a in alquileres]), 200
    finally:
        session.close()


@App.route("/alquileres/<int:idAlquiler>", methods=["PUT"])
def actualizar_alquiler(idAlquiler):
    data = request.get_json()

    for campo in ["idAlquiler", "idCliente", "idPelicula", "fechaInicio", "fechaFin", "estado"]:
        if campo not in data:
            return jsonify({"error": f"Campo requerido faltante: '{campo}'"}), 400

    dao, session = get_dao_alquiler()
    try:
        alquiler = dao.actualizar(
            idAlquiler=idAlquiler,
            idCliente_nuevo=data["idCliente"],
            idPelicula_nueva=data["idPelicula"],
            fechaInicio_nueva=data["fechaInicio"],
            fechaFin_nueva=data["fechaFin"],
            estado_nuevo=data["estado"],
        )
        if not alquiler:
            return jsonify({"error": f"No existe Alquiler con ID={idAlquiler}"}), 404
        return jsonify(alquiler_to_dict(alquiler)), 200
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()


@App.route("/alquileres/<int:idAlquiler>", methods=["DELETE"])
def eliminar_alquiler(idAlquiler):
    dao, session = get_dao_alquiler()
    try:
        if not dao.busquedaID(idAlquiler):
            return jsonify({"error": f"No existe Alquiler con ID={idAlquiler}"}), 404
        dao.eliminar(idAlquiler)
        return jsonify({"mensaje": f"Alquiler ID={idAlquiler} eliminado correctamente"}), 200
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()

if __name__ == "__main__":
    App.run(debug=True, port=5000)