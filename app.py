from flask import Flask, render_template
from datetime import date

app = Flask(__name__)

# =========================
# INDEX
# =========================
@app.route('/')
def index():
    return render_template('index.html')


# =========================
# QUESTÃO 1
# =========================
@app.route('/q1_pedirpizza/')
@app.route('/q1_pedirpizza/<sabor>')
def pedirpizza(sabor="Mussarela"):
    return render_template('q1_pedirpizza.html', sabor=sabor)


# =========================
# QUESTÃO 2
# =========================
from datetime import date

@app.route('/q2_idade/')
@app.route('/q2_idade/<int:ano>')
def idade(ano=None):

    ano_atual = date.today().year

    # valor padrão
    if ano is None:
        ano = ano_atual

    idade = ano_atual - ano

    return render_template('idade.html', ano=ano, idade=idade)


# =========================
# QUESTÃO 3
# =========================
@app.route('/q3_cordefundo/')
@app.route('/q3_cordefundo/<cor>')
def cordefundo(cor="white"):
    return render_template('q3_cordefundo.html', cor=cor)


# =========================
# QUESTÃO 4
# =========================
@app.route('/q4_calculadora/')
@app.route('/q4_calculadora/<int:n1>/<int:n2>')
def calculadora(n1=1, n2=1):

    soma =  + n2
    sub = n1 - n2
    mult = n1 * n2
    div = n1 / n2 if n2 != 0 else "Erro"

    return render_template(
        'q4_calculadora.html',
        n1=n1, n2=n2,
        soma=soma, sub=sub,
        mult=mult, div=div
    )


if __name__ == '__main__':
    app.run(debug=True)