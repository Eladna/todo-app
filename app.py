from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

todos = []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos)

@app.route("/todos", methods=["POST"])
def add_todo():
    data = request.json
    todos.append(data)
    return jsonify({"status": "todo added"}), 201
    
@app.route("/todos/<int:index>", methods=["DELETE"])
def delete_todo(index):
    if index < len(todos):
        todos.pop(index)
    return jsonify({"status": "deleted"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)


