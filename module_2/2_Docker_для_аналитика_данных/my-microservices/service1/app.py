from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello from Service 1"

@app.route('/call-service2')
def call_service2():
    response = requests.get('http://service2:5002/')
    return jsonify({"message": "Response from Service 2", "data": response.text})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)