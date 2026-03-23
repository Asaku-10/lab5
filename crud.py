from flask import Flask, jsonify
import psycopg2

app = Flask(__name__)

conn = psycopg2.connect(
    dbname="savings_goals",
    user="postgres",
    password="1234",
    host="localhost",
    port="5433"
)

@app.route('/goals', methods=['GET'])
def get_goals():
    cur = conn.cursor()
    cur.execute("SELECT * FROM savings_goals")
    rows = cur.fetchall()

    result = []
    for row in rows:
        result.append({
            "id": row[0],
            "goal_name": row[1],
            "target_amount": float(row[2]),
            "current_amount": float(row[3]),
            "deadline": str(row[4]),
            "created_at": str(row[5])
        })

    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)