"""
Archivo de inicialización del servidor backend Flask.
Ejecutar con: python backend_run.py
"""

from backend import create_app

app = create_app()

if __name__ == "__main__":
    print("🚀 Iniciando servidor backend...")
    print("📡 API disponible en: http://localhost:5000/api")
    print("🏥 Health check: http://localhost:5000/api/health")
    print("🤖 Predicción: http://localhost:5000/api/predict")
    print("ℹ️  Info del modelo: http://localhost:5000/api/model-info")
    print("\n✅ Servidor corriendo...\n")
    
    app.run(debug=True, host="0.0.0.0", port=5000)
