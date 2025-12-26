from flask import Flask, render_template, request

app = Flask(__name__)


def simular_catastro(provincia, municipio, via, numero):
    # DATOS SIMULADOS PARA LA DEMO
    superficie_parcela = 500.0     # m² de parcela
    superficie_construida = 150.0  # m² construidos
    return superficie_parcela, superficie_construida


def calcular_precios(m2_jardin, tipo_cliente):
    if tipo_cliente == "vivienda":
        tarifas = {
            "BÁSICO": {"precio_m2": 1.5, "minimo": 150},
            "ESTÁNDAR": {"precio_m2": 2.0, "minimo": 200},
            "PREMIUM": {"precio_m2": 2.5, "minimo": 300},
        }
    elif tipo_cliente == "comunidad":
        tarifas = {
            "BÁSICO": {"precio_m2": 1.2, "minimo": 250},
            "ESTÁNDAR": {"precio_m2": 1.6, "minimo": 350},
            "PREMIUM": {"precio_m2": 2.0, "minimo": 450},
        }
    else:  # hotel
        tarifas = {
            "BÁSICO": {"precio_m2": 1.0, "minimo": 400},
            "ESTÁNDAR": {"precio_m2": 1.4, "minimo": 600},
            "PREMIUM": {"precio_m2": 1.8, "minimo": 800},
        }

    ofertas = []
    for nombre, regla in tarifas.items():
        bruto = m2_jardin * regla["precio_m2"]
        precio = max(bruto, regla["minimo"])
        ofertas.append(
            {
                "nombre": nombre,
                "precio": round(precio, 2),
                "precio_m2": regla["precio_m2"],
                "minimo": regla["minimo"],
            }
        )
    return ofertas


@app.route("/", methods=["GET"])
def formulario():
    return render_template("form.html")


@app.route("/calcular", methods=["POST"])
def calcular():
    provincia = request.form.get("provincia", "").strip()
    municipio = request.form.get("municipio", "").strip()
    via = request.form.get("via", "").strip()
    numero = request.form.get("numero", "").strip()
    tipo_cliente = request.form.get("tipo_cliente", "vivienda")

    nombre = request.form.get("nombre", "").strip()
    telefono = request.form.get("telefono", "").strip()
    email = request.form.get("email", "").strip()

    if not provincia or not municipio or not via or not numero:
        error = "Por favor, rellena todos los campos de dirección."
        return render_template("form.html", error=error)

    superficie_parcela, superficie_construida = simular_catastro(
        provincia, municipio, via, numero
    )

    m2_jardin = max(0.0, superficie_parcela - superficie_construida)

    ofertas = calcular_precios(m2_jardin, tipo_cliente)

    return render_template(
        "result.html",
        provincia=provincia,
        municipio=municipio,
        via=via,
        numero=numero,
        tipo_cliente=tipo_cliente,
        superficie_parcela=superficie_parcela,
        superficie_construida=superficie_construida,
        m2_jardin=round(m2_jardin, 2),
        ofertas=ofertas,
        nombre=nombre,
        telefono=telefono,
        email=email,
    )


if __name__ == "__main__":
    app.run(debug=True)
