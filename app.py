from flask import Flask, jsonify

app = Flask(__name__, static_folder="public", static_url_path="/public")

@app.route("/")
def hello():
    return "Hello, World!"

@app.route("/api/v1/cat")
def get_cat():
    cat = {
        "cat_id": "1",
        "name": "Mittens",
        "birthdate": "2021-03-10",
        "weight": 4.2,
        "owner": "John Doe",
        "image": "https://place-hold.it/320x240&text=Cat"
    }
    return jsonify(cat)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=3000, debug=True)
