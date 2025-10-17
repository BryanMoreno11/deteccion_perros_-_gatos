"""
Archivo de configuración central para el proyecto.
"""

import os

# Rutas base
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODELO_DIR = os.path.join(BASE_DIR, 'modelo')
UPLOADS_DIR = os.path.join(BASE_DIR, 'uploads')

# Configuración del modelo
MODELO_WEIGHTS_PATH = os.path.join(MODELO_DIR, 'modelo.weights.h5')
IMAGE_SIZE = (224, 224)
CLASES = ['cats', 'dogs']

# Configuración del servidor
BACKEND_HOST = '0.0.0.0'
BACKEND_PORT = 5000
FRONTEND_HOST = '0.0.0.0'
FRONTEND_PORT = 3000

# Configuración de Flask
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}

# URLs
API_BASE_URL = f'http://localhost:{BACKEND_PORT}/api'
FRONTEND_URL = f'http://localhost:{FRONTEND_PORT}'

def crear_directorios():
    """Crea los directorios necesarios si no existen"""
    os.makedirs(UPLOADS_DIR, exist_ok=True)
    print(f"✅ Directorio de uploads verificado: {UPLOADS_DIR}")

def verificar_modelo():
    """Verifica que el modelo existe"""
    if not os.path.exists(MODELO_WEIGHTS_PATH):
        raise FileNotFoundError(
            f"❌ No se encontró el modelo en: {MODELO_WEIGHTS_PATH}\n"
            f"   Asegúrate de que el archivo modelo.weights.h5 esté en la carpeta 'modelo/'"
        )
    print(f"✅ Modelo encontrado: {MODELO_WEIGHTS_PATH}")
    return True
