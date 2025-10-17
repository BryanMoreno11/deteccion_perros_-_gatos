"""
Archivo de inicialización del servidor frontend.
Ejecutar con: python frontend_run.py
"""

import os
import sys

# Agregar el directorio frontend al path
frontend_dir = os.path.join(os.path.dirname(__file__), 'frontend')
sys.path.insert(0, frontend_dir)

from app import app

if __name__ == "__main__":
    print("🎨 Iniciando servidor frontend...")
    print("🌐 Frontend disponible en: http://localhost:3000")
    print("📝 Asegúrate de que el backend esté corriendo en http://localhost:5000")
    print("\n✅ Servidor frontend corriendo...\n")
    
    app.run(debug=True, host="0.0.0.0", port=3000)
