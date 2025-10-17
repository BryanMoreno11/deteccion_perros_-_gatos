"""
Servidor simple para servir el frontend estático.
"""

from flask import Flask, send_from_directory
import os

app = Flask(__name__, static_folder='static', static_url_path='/static')

@app.route('/')
def index():
    """Sirve la página principal"""
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    """Sirve archivos estáticos"""
    return send_from_directory('.', path)

if __name__ == '__main__':
    print("🎨 Iniciando servidor frontend...")
    print("🌐 Frontend disponible en: http://localhost:3000")
    print("\n✅ Servidor frontend corriendo...\n")
    app.run(debug=True, host="0.0.0.0", port=3000)
