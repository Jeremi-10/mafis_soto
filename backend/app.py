#importar flask 
# flask cors para conectar con el sevidro 
# pymysql para concentar con la base de datos 
from flask import Flask,jsonify , request
from flask_cors import CORS
import pymysql

app = Flask(__name__)
CORS(app) #permite que react llame sin bloqueos (a la appi)

# conection de base de datos 
def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="admin",
        database="activos",
        charset="utf8mb4",
        cursorclass= pymysql.cursors.DictCursor #cursors me permite hacer ssentencias en pymysql 
    ) 


# endpoint para obtener todos los activos 
@app.route("/activos", methods=["GET", "POST"])
def manage_activos():
    conn = get_connection()
    if request.method == 'POST':
        data = request.get_json()
        with conn.cursor() as cursor:
            SQL = "INSERT INTO activos (nombreActivo, ubicacion, estado) VALUES (%s, %s, %s)"
            cursor.execute(SQL, (data["nombreActivo"], data["ubicacion"], data["estado"]))
        conn.commit()
        conn.close()
        return jsonify({"message": "Activo creado exitosamente"})
    else:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM activos")
            rows = cursor.fetchall()
        conn.close()
        return jsonify(rows)


if __name__ == "__main__":
    app.run(debug=True)