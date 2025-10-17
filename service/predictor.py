
"""
Módulo para cargar el modelo preentrenado y realizar predicciones
de clasificación de imágenes de gatos y perros.
"""

import tensorflow as tf
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import GlobalAveragePooling2D, BatchNormalization, Dense, Dropout
import numpy as np
import os


class ModeloPredictor:
    """
    Clase para manejar la carga del modelo y predicciones de imágenes.
    """
    
    def __init__(self, ruta_pesos):
        """
        Inicializa el predictor reconstruyendo el modelo y cargando pesos.
        
        Args:
            ruta_pesos (str): Ruta al archivo .weights.h5 con los pesos del modelo
        """
        self.ruta_pesos = ruta_pesos
        self.modelo = None
        self.tamaño_imagen = (224, 224)
        self.clases = ['cats', 'dogs']
        
        self._construir_y_cargar_modelo()
    
    def _construir_y_cargar_modelo(self):
        """
        Reconstruye la arquitectura del modelo y carga los pesos.
        """
        try:
            if not os.path.exists(self.ruta_pesos):
                raise FileNotFoundError(f"No se encontraron los pesos en: {self.ruta_pesos}")
            
            print(f"Construyendo arquitectura del modelo...")
            
            # Reconstruir la arquitectura exacta del modelo entrenado
            base_model = MobileNetV2(
                weights='imagenet',
                include_top=False,
                input_shape=(224, 224, 3)
            )
            base_model.trainable = True
            
            self.modelo = Sequential([
                base_model,
                GlobalAveragePooling2D(),
                BatchNormalization(),
                Dense(512, activation='relu'),
                Dropout(0.5),
                Dense(256, activation='relu'),
                Dropout(0.3),
                Dense(128, activation='relu'),
                Dropout(0.2),
                Dense(1, activation='sigmoid')
            ])
            
            print(f"Cargando pesos desde: {self.ruta_pesos}")
            self.modelo.load_weights(self.ruta_pesos)
            
            print(f"Modelo cargado exitosamente!")
            print(f"Input shape: {self.modelo.input_shape}")
            print(f"Output shape: {self.modelo.output_shape}")
            
        except Exception as e:
            print(f"Error al cargar el modelo: {e}")
            raise
    
    def predecir_imagen(self, ruta_imagen):
        """
        Predice la clase de una imagen.
        
        Args:
            ruta_imagen (str): Ruta a la imagen a predecir
            
        Returns:
            tuple: (clase_predicha, confianza, probabilidad_raw)
        """
        try:
            if not os.path.exists(ruta_imagen):
                raise FileNotFoundError(f"Imagen no encontrada: {ruta_imagen}")
            
            img = image.load_img(ruta_imagen, target_size=self.tamaño_imagen)
            img_array = image.img_to_array(img)
            img_array = img_array / 255.0
            img_array = np.expand_dims(img_array, axis=0)
            
            pred = self.modelo.predict(img_array, verbose=0)
            probabilidad = float(pred[0][0])
            
            if probabilidad > 0.5:
                clase_predicha = 'dogs'
                confianza = probabilidad
            else:
                clase_predicha = 'cats'
                confianza = 1 - probabilidad
            
            return clase_predicha, confianza * 100, probabilidad
            
        except Exception as e:
            print(f"Error procesando imagen {ruta_imagen}: {e}")
            return "error", 0.0, 0.0
    
    def predecir_batch(self, lista_rutas):
        """
        Predice múltiples imágenes.
        
        Args:
            lista_rutas (list): Lista de rutas de imágenes
            
        Returns:
            list: Lista de tuplas (ruta, clase, confianza, probabilidad)
        """
        resultados = []
        
        print(f"Procesando {len(lista_rutas)} imágenes...")
        
        for i, ruta in enumerate(lista_rutas, 1):
            clase, confianza, prob = self.predecir_imagen(ruta)
            resultados.append((ruta, clase, confianza, prob))
            
            if i % 10 == 0:
                print(f"   Procesadas: {i}/{len(lista_rutas)}")
        
        return resultados
    
    def obtener_estadisticas(self, resultados):
        """
        Calcula estadísticas de las predicciones.
        
        Args:
            resultados (list): Lista de resultados de predecir_batch
            
        Returns:
            dict: Diccionario con estadísticas
        """
        cats_count = sum(1 for r in resultados if r[1] == 'cats')
        dogs_count = sum(1 for r in resultados if r[1] == 'dogs')
        confianzas = [r[2] for r in resultados if r[1] != 'error']
        
        stats = {
            'total_imagenes': len(resultados),
            'predicciones_cats': cats_count,
            'predicciones_dogs': dogs_count,
            'porcentaje_cats': (cats_count / len(resultados)) * 100,
            'porcentaje_dogs': (dogs_count / len(resultados)) * 100,
            'confianza_promedio': np.mean(confianzas) if confianzas else 0,
            'confianza_minima': np.min(confianzas) if confianzas else 0,
            'confianza_maxima': np.max(confianzas) if confianzas else 0,
            'confianza_std': np.std(confianzas) if confianzas else 0
        }
        
        return stats


def obtener_imagenes_directorio(directorio, extensiones=('.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG')):
    """
    Obtiene todas las rutas de imágenes en un directorio.
    
    Args:
        directorio (str): Ruta al directorio
        extensiones (tuple): Tupla de extensiones válidas
        
    Returns:
        list: Lista de rutas completas de imágenes
    """
    if not os.path.exists(directorio):
        raise FileNotFoundError(f"Directorio no encontrado: {directorio}")
    
    imagenes = []
    for archivo in os.listdir(directorio):
        if archivo.lower().endswith(extensiones):
            imagenes.append(os.path.join(directorio, archivo))
    
    return imagenes