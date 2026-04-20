from flask import Flask, request, jsonify
from flask_cors import CORS
import psycopg2

app = Flask(__name__)
CORS(app)

conn = psycopg2.connect(
    dbname="savings_goals",
    user="postgres",
    password="1234",
    host="localhost",
    port="5433"
)

# ✅ GET бүх өгөгдөл
@app.route('/goals', methods=['GET'])
def get_goals():
    cur = conn.cursor()
    cur.execute("SELECT * FROM savings_goals ORDER BY id")
    rows = cur.fetchall()

    result = []
    for row in rows:
        result.append({
            "id": row[0],
            "goal_name": row[1],
            "target_amount": float(row[2]),
            "current_amount": float(row[3]),
            "deadline": str(row[4])
        })

    return jsonify(result)


# ✅ POST (Create)
@app.route('/goals', methods=['POST'])
def add_goal():
    data = request.json
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO savings_goals (goal_name, target_amount, current_amount, deadline)
        VALUES (%s, %s, %s, %s)
    """, (
        data['goal_name'],
        data['target_amount'],
        data['current_amount'],
        data['deadline']
    ))

    conn.commit()
    return jsonify({"message": "Added successfully"})


# ✅ PUT (Update)
@app.route('/goals/<int:id>', methods=['PUT'])
def update_goal(id):
    data = request.json
    cur = conn.cursor()

    cur.execute("""
        UPDATE savings_goals
        SET goal_name=%s, target_amount=%s, current_amount=%s, deadline=%s
        WHERE id=%s
    """, (
        data['goal_name'],
        data['target_amount'],
        data['current_amount'],
        data['deadline'],
        id
    ))

    conn.commit()
    return jsonify({"message": "Updated successfully"})


# ✅ DELETE
@app.route('/goals/<int:id>', methods=['DELETE'])
def delete_goal(id):
    cur = conn.cursor()
    cur.execute("DELETE FROM savings_goals WHERE id=%s", (id,))
    conn.commit()

    return jsonify({"message": "Deleted successfully"})


if __name__ == '__main__':
    app.run(debug=True)