from flask import Flask

app = Flask(__name__)


@app.get("/")
def inicio():
    return "Hola mundo", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
