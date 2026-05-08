from flask import Flask, render_template, request, abort, redirect, url_for

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        try:
            nota1 = float(request.form['nota1'])
            nota2 = float(request.form['nota2'])
            nota3 = float(request.form['nota3'])
            asistencia = float(request.form['asistencia'])

            if not (10 <= nota1 <= 70 and 10 <= nota2 <= 70 and 10 <= nota3 <= 70):
                abort(400, "Las notas deben estar entre 10 y 70")
            if not (0 <= asistencia <= 100):
                abort(400, "La asistencia debe estar entre 0 y 100")
        except ValueError:
            abort(400, "Los valores ingresados no son válidos")

        promedio = (nota1 + nota2 + nota3) / 3

        if promedio >= 40 and asistencia >= 75:
            estado = "Aprobado"
        else:
            estado = "Reprobado"

        return render_template('ejercicio1.html', resultado=True,
                               promedio=round(promedio, 2),
                               estado=estado,
                               nota1=nota1, nota2=nota2, nota3=nota3, asistencia=asistencia)

    return render_template('ejercicio1.html', resultado=False)


@app.route('/reset')
def reset():
    return redirect(url_for('index'))


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        nombre1 = request.form['nombre1'].strip()
        nombre2 = request.form['nombre2'].strip()
        nombre3 = request.form['nombre3'].strip()

        if not nombre1 or not nombre2 or not nombre3:
            abort(400, "Todos los nombres deben ser ingresados")

        nombres = [(nombre1, len(nombre1)), (nombre2, len(nombre2)), (nombre3, len(nombre3))]
        nombre_mas_largo = max(nombres, key=lambda x: x[1])

        return render_template('ejercicio2.html', resultado=True,
                               nombre_mas_largo=nombre_mas_largo[0],
                               cantidad_caracteres=nombre_mas_largo[1],
                               nombre1=nombre1, nombre2=nombre2, nombre3=nombre3)

    return render_template('ejercicio2.html', resultado=False)


@app.errorhandler(400)
def error_400(e):
    return render_template('error.html', mensaje=str(e)), 400


if __name__ == '__main__':
    app.run(debug=True)