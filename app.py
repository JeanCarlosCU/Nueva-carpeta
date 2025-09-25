from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = ""

    if request.method == "POST":
        operacion = request.form["operacion"]

        try:
            if operacion in ["sumar", "restar", "multiplicar", "dividir"]:
                n1 = float(request.form["n1"])
                n2 = float(request.form["n2"])

                if operacion == "sumar":
                    resultado = n1 + n2
                elif operacion == "restar":
                    resultado = n1 - n2
                elif operacion == "multiplicar":
                    resultado = n1 * n2
                elif operacion == "dividir":
                    if n2 != 0:
                        resultado = n1 / n2
                    else:
                        resultado = "No se puede dividir entre cero"

            elif operacion in ["maximo", "minimo"]:
                lista = request.form["lista"]
                numeros = [float(x.strip()) for x in lista.split(",")]

                if operacion == "maximo":
                    resultado = max(numeros)
                elif operacion == "minimo":
                    resultado = min(numeros)

        except:
            resultado = "Error: revisa los datos ingresados"

    return render_template("index.html", resultado=resultado)

if __name__ == "__main__":
    app.run(debug=True)
