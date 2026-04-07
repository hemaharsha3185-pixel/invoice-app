from flask import Flask, request

app = Flask(__name__)
invoices = {}

@app.route('/')
def home():
    return "Invoice v1 Running"

@app.route('/create', methods=['POST'])
def create():
    id = request.form['id']
    invoices[id] = request.form['data']
    return "Created"

@app.route('/view/<id>')
def view(id):
    return invoices.get(id, "Not Found")

app.run(host='0.0.0.0', port=5000)