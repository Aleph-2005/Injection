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
    query_used = ''
    if request.method == 'POST':
        user = request.form['username']
        pwd = request.form['password']
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            
            # QUERY VULNERABLE - AQUÍ ESTÁ LA INYECCIÓN
            query = f"SELECT * FROM users WHERE username = '{user}' AND password = '{pwd}'"
            query_used = query  # Mostrar la query usada
            
            cursor.execute(query)
            results = cursor.fetchall()  # Cambiado a fetchall para ver todos los resultados
            
            if results:
                message = f"¡Login exitoso! Se encontraron {len(results)} registros:<br>"
                for result in results:
                    message += f"ID: {result[0]}, Usuario: {result[1]}, Contraseña: {result[2]}<br>"
            else:
                message = "Credenciales inválidas"
                
        except Exception as e:
            message = f"Error en la consulta: {str(e)}"

    return render_template_string('''
        <h2>Login Demo SQL Injection</h2>
        <form method="post">
            Usuario: <input name="username"><br>
            Contraseña: <input name="password" type="password"><br>
            <input type="submit" value="Ingresar">
        </form>
        <p><strong>Resultado:</strong> {{message|safe}}</p>
        {% if query_used %}
        <p><strong>Query ejecutada:</strong> <code>{{query_used}}</code></p>
        {% endif %}
        <hr>
        <h3>Ejemplos de SQL Injection:</h3>
        <ul>
            <li><code>' OR '1'='1' --</code> (Bypass login)</li>
            <li><code>' UNION SELECT 1,username,password FROM users --</code> (Ver todos los usuarios)</li>
            <li><code>' UNION SELECT 1,table_name,column_name FROM information_schema.columns --</code> (Explorar BD)</li>
        </ul>
    ''', message=message, query_used=query_used)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)