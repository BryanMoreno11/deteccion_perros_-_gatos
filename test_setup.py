"""
Script de prueba para verificar que la configuración está correcta.
"""

import os
import sys

def test_structure():
    """Verifica que la estructura de carpetas es correcta"""
    print("🔍 Verificando estructura del proyecto...")
    
    required_files = [
        'backend/__init__.py',
        'backend/routes.py',
        'backend_run.py',
        'frontend/index.html',
        'frontend/app.py',
        'frontend/static/css/styles.css',
        'frontend/static/js/app.js',
        'frontend_run.py',
        'service/predictor.py',
        'modelo/modelo.weights.h5',
        'requirements.txt',
        'README.md'
    ]
    
    missing = []
    for file in required_files:
        if not os.path.exists(file):
            missing.append(file)
            print(f"   ❌ Falta: {file}")
        else:
            print(f"   ✅ {file}")
    
    if missing:
        print(f"\n❌ Faltan {len(missing)} archivos")
        return False
    else:
        print("\n✅ Todos los archivos están presentes")
        return True

def test_imports():
    """Verifica que las dependencias se pueden importar"""
    print("\n🔍 Verificando dependencias...")
    
    dependencies = [
        ('tensorflow', 'TensorFlow'),
        ('flask', 'Flask'),
        ('flask_cors', 'Flask-CORS'),
        ('PIL', 'Pillow'),
        ('numpy', 'NumPy')
    ]
    
    missing = []
    for module, name in dependencies:
        try:
            __import__(module)
            print(f"   ✅ {name}")
        except ImportError:
            missing.append(name)
            print(f"   ❌ {name} no instalado")
    
    if missing:
        print(f"\n❌ Faltan {len(missing)} dependencias")
        print("   Ejecuta: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ Todas las dependencias están instaladas")
        return True

def test_model():
    """Verifica que el modelo se puede cargar"""
    print("\n🔍 Verificando modelo...")
    
    try:
        from service.predictor import ModeloPredictor
        ruta_modelo = os.path.join('modelo', 'modelo.weights.h5')
        
        if not os.path.exists(ruta_modelo):
            print(f"   ❌ No se encuentra el modelo en: {ruta_modelo}")
            return False
        
        print(f"   ✅ Archivo del modelo encontrado")
        print(f"   📊 Tamaño: {os.path.getsize(ruta_modelo) / (1024*1024):.2f} MB")
        
        # Intentar cargar el modelo
        print("   🔄 Cargando modelo...")
        predictor = ModeloPredictor(ruta_modelo)
        print("   ✅ Modelo cargado exitosamente")
        print(f"   📐 Input shape: {predictor.modelo.input_shape}")
        print(f"   📊 Output shape: {predictor.modelo.output_shape}")
        
        return True
        
    except Exception as e:
        print(f"   ❌ Error al cargar el modelo: {e}")
        return False

def main():
    """Ejecuta todas las pruebas"""
    print("="*60)
    print("🧪 PRUEBAS DE CONFIGURACIÓN DEL PROYECTO")
    print("="*60 + "\n")
    
    results = []
    
    # Test 1: Estructura
    results.append(test_structure())
    
    # Test 2: Dependencias
    results.append(test_imports())
    
    # Test 3: Modelo (solo si las dependencias están instaladas)
    if results[1]:
        results.append(test_model())
    
    # Resumen
    print("\n" + "="*60)
    print("📊 RESUMEN")
    print("="*60)
    
    if all(results):
        print("\n✅ ¡TODO ESTÁ LISTO!")
        print("\n📝 Próximos pasos:")
        print("   1. Abre una terminal y ejecuta: python backend_run.py")
        print("   2. Abre otra terminal y ejecuta: python frontend_run.py")
        print("   3. Abre tu navegador en: http://localhost:3000")
        print("\n🎉 ¡Disfruta clasificando gatos y perros!")
    else:
        print("\n❌ Hay problemas que resolver")
        print("   Revisa los errores anteriores y corrígelos")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    main()
