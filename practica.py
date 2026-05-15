from flask import Flask

app  = Flask(__name__)

@app.route('/')
def inicio():
    return "Practica número 1 de PaaS"

if __name__ == '__main__':
    app.run()