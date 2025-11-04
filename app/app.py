from flask import Flask, request, render_template_string
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host='db',
        user='demo',
        password='demopass',
        database='demo'
    )

@app.route('/', methods=['GET', 'POST'])
def login():
    message = ''
    if request.method == 'POST':
        user = request.form['username']
        pwd = request.form['password']
        conn = get_db_connection()
        cursor = conn.cursor()
        # VULNERABLE QUERY
        query = f"SELECT * FROM users WHERE username = '{user}' AND password = '{pwd}'"
        cursor.execute(query)
        result = cursor.fetchone()
        if result:
            message = f"Bienvenido, {result[1]}!"
        else:
            message = "Credenciales inválidas"
    return render_template_string('''
        <h2>Login</h2>
        <form method="post">
            Usuario: <input name="username"><br>
            Contraseña: <input name="password" type="password"><br>
            <input type="submit" value="Ingresar">
        </form>
        <p>{{message}}</p>
    ''', message=message)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

@app.route('/', methods=['GET', 'POST'])
def login():
    message = ''
    if request.method == 'POST':
        user = request.form['username']
        pwd = request.form['password']
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            query = f"SELECT * FROM users WHERE username = '{user}' AND password = '{pwd}'"
            cursor.execute(query)
            result = cursor.fetchone()
            if result:
                message = f"Bienvenido, {result[1]}!"
            else:
                message = "Credenciales inválidas"
        except Exception as e:
            message = f"Error interno: {e}"
    return render_template_string('''
        <h2>Login</h2>
        <form method="post">
            Usuario: <input name="username"><br>
            Contraseña: <input name="password" type="password"><br>
            <input type="submit" value="Ingresar">
        </form>
        <p>{{message}}</p>
    ''', message=message)
