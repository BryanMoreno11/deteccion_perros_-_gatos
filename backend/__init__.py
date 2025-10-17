"""
Módulo de inicialización del backend Flask.
"""

from flask import Flask, jsonify
from flask_cors import CORS
import os
import sys

# Agregar el directorio raíz al path para imports
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))


def create_app():
    """
    Factory function para crear y configurar la aplicación Flask.
    
    Returns:
        Flask: Instancia de la aplicación Flask configurada
    """
    app = Flask(__name__)
    
    # Configuración
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
    app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'uploads')
    
    # Crear carpeta de uploads si no existe
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # Habilitar CORS
    CORS(app, resources={
        r"/api/*": {
            "origins": "*",
            "methods": ["GET", "POST", "OPTIONS"],
            "allow_headers": ["Content-Type"]
        }
    })
    
    # Manejador de errores global
    @app.errorhandler(413)
    def request_entity_too_large(error):
        return jsonify({
            'error': 'Archivo demasiado grande. Máximo 16MB por archivo.'
        }), 413
    
    @app.errorhandler(500)
    def internal_server_error(error):
        return jsonify({
            'error': 'Error interno del servidor',
            'message': str(error)
        }), 500
    
    # Registrar blueprints
    from backend.routes import api_bp
    app.register_blueprint(api_bp, url_prefix='/api')
    
    return app
