from flask import Flask, render_template, request
import numpy as np

app = Flask(__name__)

def biseccion(f, a, b, tol):
    iteraciones = []
    while abs(b - a) > tol:
        c = (a + b) / 2
        iteraciones.append((a, b, c, f(c)))
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    return c, iteraciones

def metodo_euler(p0, r, h, tiempo):
    t = 0
    datos = []
    p = p0
    while t <= tiempo:
        datos.append((t, p))
        p = p + h * (r * p)
        t += h
    return datos

def regresion_lineal(x, y):
    x = np.array(x)
    y = np.array(y)
    n = len(x)
    a = (n*np.sum(x*y) - np.sum(x)*np.sum(y)) / (n*np.sum(x*x) - (np.sum(x))**2)
    b = (np.sum(y) - a*np.sum(x)) / n
    return a, b

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/biseccion", methods=["GET", "POST"])
def biseccion_page():
    resultado = None
    tabla = None
    if request.method == "POST":
        a = float(request.form["a"])
        b = float(request.form["b"])
        tol = float(request.form["tol"])
        expr = request.form["funcion"]
        f = lambda x: eval(expr)
        resultado, tabla = biseccion(f, a, b, tol)
    return render_template("biseccion.html", resultado=resultado, tabla=tabla)

@app.route("/euler", methods=["GET", "POST"])
def euler_page():
    datos = None
    if request.method == "POST":
        p0 = float(request.form["p0"])
        r = float(request.form["r"])
        h = float(request.form["h"])
        tiempo = float(request.form["tiempo"])
        datos = metodo_euler(p0, r, h, tiempo)
    return render_template("euler.html", datos=datos)

@app.route("/regresion", methods=["GET", "POST"])
def regresion_page():
    a = b = None
    if request.method == "POST":
        x = list(map(float, request.form["x"].split(",")))
        y = list(map(float, request.form["y"].split(",")))
        a, b = regresion_lineal(x, y)
    return render_template("regresion.html", a=a, b=b)

if __name__ == "__main__":
    app.run()
