from flask import Flask, jsonify
import os
import socket
import datetime

app = Flask(__name__)

APP_VERSION = os.environ.get('APP_VERSION', '1.0.0')
APP_ENV = os.environ.get('APP_ENV', 'production')
APP_NAME = os.environ.get('APP_NAME', 'k8s-demo-app')

@app.route('/')
def home():
    return jsonify({
        'app': APP_NAME,
        'version': APP_VERSION,
        'environment': APP_ENV,
        'message': 'Running on Kubernetes! 🚀'
    })

@app.route('/health')
def health():
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.datetime.utcnow().isoformat(),
        'hostname': socket.gethostname()
    })

@app.route('/ready')
def ready():
    return jsonify({
        'status': 'ready',
        'hostname': socket.gethostname()
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)