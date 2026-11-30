
from flask import Flask, render_template

app = Flask(__name__)

# Información de los tamaños de las casas
casas = {
    "pequena": {
        "nombre": "Pequeña",
        "metros": 60
    },
    "mediana": {
        "nombre": "Mediana",
        "metros": 100
    },
    "grande": {
        "nombre": "Grande",
        "metros": 150
    }
}


# Primera página: seleccionar tamaño de casa
@app.route("/")
def inicio():
    return render_template("index.html")


# Segunda página: seleccionar luces
@app.route("/casa/<tamano>")
def elegir_luces(tamano):

    if tamano not in casas:
        return "Tamaño de casa no válido", 404

    return render_template(
        "luces.html",
        tamano=tamano,
        casa=casas[tamano]
    )


# Tercera página: seleccionar dispositivos
@app.route("/luces/<tamano>/<int:luces>")
def elegir_dispositivos(tamano, luces):

    if tamano not in casas:
        return "Tamaño de casa no válido", 404

    if luces not in [4, 7, 10]:
        return "Cantidad de luces no válida", 404

    return render_template(
        "dispositivos.html",
        tamano=tamano,
        casa=casas[tamano],
        luces=luces
    )


# Cuarta página: calcular eficiencia energética
@app.route("/resultado/<tamano>/<int:luces>/<int:dispositivos>")
def resultado(tamano, luces, dispositivos):

    if tamano not in casas:
        return "Tamaño de casa no válido", 404

    if luces not in [4, 7, 10]:
        return "Cantidad de luces no válida", 404

    if dispositivos not in [3, 7, 10]:
        return "Cantidad de dispositivos no válida", 404

    metros = casas[tamano]["metros"]

    # Fórmula didáctica para obtener un puntaje
    consumo = (metros / 10) + (luces * 2) + (dispositivos * 2)

    eficiencia = max(0, min(100, 100 - consumo))

    if eficiencia >= 70:
        mensaje = "¡Excelente! Tu casa tiene un buen puntaje energético."
    elif eficiencia >= 40:
        mensaje = "Tu casa puede mejorar su consumo de energía."
    else:
        mensaje = "Tu casa necesita algunas mejoras para ahorrar energía."

    return render_template(
        "resultado.html",
        casa=casas[tamano],
        luces=luces,
        dispositivos=dispositivos,
        eficiencia=round(eficiencia),
        mensaje=mensaje
    )


if __name__ == "__main__":
    app.run(debug=True)
