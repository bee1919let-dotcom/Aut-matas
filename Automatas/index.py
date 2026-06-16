from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "biblioteca_digital_secret"

@app.route("/")
def index():
    return render_template("index.html")
 
@app.route("/menu")
def menu():
    return render_template("menu.html")

@app.route("/recursos")
def recursos():
    return render_template("recursos.html")

@app.route("/ejemplos")
def ejemplos():
    return render_template("ejemplos.html")

@app.route("/tipos")
def tipos():
    return render_template("tipos.html")

@app.route("/son")
def son():
    return render_template("son.html")

@app.route("/unidadU")
def unidadU():
    return render_template("unidadU.html")

@app.route("/unidadD")
def unidadD():
    return render_template("unidadD.html")

@app.route("/unidadT")
def unidadT():
    return render_template("unidadT.html")

@app.route("/unidadCu")
def unidadCu():
    return render_template("unidadCu.html")

@app.route("/unidadC")
def unidadC():
    return render_template("unidadC.html")

@app.route("/unidadS")
def unidadS():
    return render_template("unidadS.html")

if __name__ == "__main__":
    app.run(debug=True)