"""
Módulo de rutas y endpoints del API.
"""

from flask import Blueprint, request, jsonify
import os
import base64
from werkzeug.utils import secure_filename
from service.predictor import ModeloPredictor

# Crear blueprint
api_bp = Blueprint('api', __name__)

# Inicializar el modelo (singleton)
RUTA_MODELO = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'modelo', 'modelo.weights.h5')
predictor = None

def get_predictor():
    """
    Obtiene la instancia del predictor (lazy loading).
    """
    global predictor
    if predictor is None:
        print("🔥 Inicializando modelo...")
        predictor = ModeloPredictor(RUTA_MODELO)
    return predictor


@api_bp.route('/health', methods=['GET'])
def health_check():
    """
    Endpoint para verificar que el servicio está funcionando.
    """
    return jsonify({
        'status': 'ok',
        'message': 'Servicio de predicción activo'
    }), 200


@api_bp.route('/predict', methods=['POST'])
def predict():
    """
    Endpoint para predecir imágenes.
    Acepta múltiples imágenes en formato multipart/form-data.
    
    Returns:
        JSON con las predicciones de cada imagen
    """
    try:
        # Verificar que se enviaron archivos
        if 'images' not in request.files:
            return jsonify({
                'error': 'No se enviaron imágenes'
            }), 400
        
        files = request.files.getlist('images')
        
        if len(files) == 0:
            return jsonify({
                'error': 'La lista de imágenes está vacía'
            }), 400
        
        # Obtener el predictor
        model = get_predictor()
        
        # Procesar cada imagen
        resultados = []
        upload_folder = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'uploads')
        
        for idx, file in enumerate(files):
            if file.filename == '':
                continue
            
            # Guardar temporalmente la imagen
            filename = secure_filename(f"temp_{idx}_{file.filename}")
            filepath = os.path.join(upload_folder, filename)
            file.save(filepath)
            
            try:
                # Realizar predicción
                clase, confianza, prob_raw = model.predecir_imagen(filepath)
                
                # Leer la imagen y convertirla a base64 para enviarla al frontend
                with open(filepath, 'rb') as img_file:
                    img_data = base64.b64encode(img_file.read()).decode('utf-8')
                
                resultados.append({
                    'filename': file.filename,
                    'clase': clase,
                    'confianza': round(confianza, 2),
                    'probabilidad_raw': round(prob_raw, 4),
                    'image_data': f"data:image/jpeg;base64,{img_data}"
                })
                
            except Exception as e:
                resultados.append({
                    'filename': file.filename,
                    'error': str(e),
                    'clase': 'error',
                    'confianza': 0
                })
            
            finally:
                # Eliminar archivo temporal
                if os.path.exists(filepath):
                    os.remove(filepath)
        
        return jsonify({
            'success': True,
            'total_images': len(resultados),
            'predictions': resultados
        }), 200
        
    except Exception as e:
        return jsonify({
            'error': f'Error en el servidor: {str(e)}'
        }), 500


@api_bp.route('/model-info', methods=['GET'])
def model_info():
    """
    Endpoint para obtener información del modelo.
    """
    try:
        model = get_predictor()
        return jsonify({
            'input_shape': str(model.modelo.input_shape),
            'output_shape': str(model.modelo.output_shape),
            'clases': model.clases,
            'tamaño_imagen': model.tamaño_imagen
        }), 200
    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 500
