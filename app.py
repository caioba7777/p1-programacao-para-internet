from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "chave-secreta-simulador"


def classificar_veiculo(consumo):
    if consumo < 8:
        return "Beberrão", "danger"
    elif consumo <= 15:
        return "Padrão", "secondary"
    elif consumo <= 18:
        return "Econômico", "info"
    else:
        return "Super Econômico", "success"


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        distancia_str = request.form.get("distancia", "").strip()
        consumo_str = request.form.get("consumo", "").strip()
        preco_str = request.form.get("preco", "").strip()

        try:
            if not distancia_str or not consumo_str or not preco_str:
                flash("Preencha todos os campos obrigatórios.", "danger")
                return render_template(
                    "index.html",
                    distancia=distancia_str,
                    consumo=consumo_str,
                    preco=preco_str
                )

            distancia = float(distancia_str)
            consumo = float(consumo_str)
            preco = float(preco_str)

            if distancia <= 0 or consumo <= 0 or preco <= 0:
                flash("Os valores devem ser maiores que zero.", "danger")
                return render_template(
                    "index.html",
                    distancia=distancia_str,
                    consumo=consumo_str,
                    preco=preco_str
                )

            litros_necessarios = distancia / consumo
            custo_total = litros_necessarios * preco
            custo_por_km = custo_total / distancia

            classificacao, cor = classificar_veiculo(consumo)

            return render_template(
                "resultado.html",
                distancia=distancia,
                consumo=consumo,
                preco=preco,
                litros_necessarios=litros_necessarios,
                custo_total=custo_total,
                custo_por_km=custo_por_km,
                classificacao=classificacao,
                cor=cor
            )

        except ValueError:
            flash("Digite apenas números válidos nos campos.", "danger")
            return render_template(
                "index.html",
                distancia=distancia_str,
                consumo=consumo_str,
                preco=preco_str
            )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)