"""
Script para testear el modelo preentrenado con imágenes de prueba.
Coloca este archivo en la carpeta 'test' y ejecuta desde ahí.
"""

import sys
import os
import matplotlib.pyplot as plt
from PIL import Image
import random

# Agregar la ruta del directorio padre al path para importar predictor
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Importar desde la carpeta service (ajustar si tu predictor.py está en otro lugar)
from service.predictor import ModeloPredictor, obtener_imagenes_directorio


def mostrar_predicciones_visuales(resultados, num_mostrar=15):
    """
    Muestra las predicciones en una cuadrícula de imágenes.
    
    Args:
        resultados (list): Lista de tuplas (ruta, clase, confianza, prob)
        num_mostrar (int): Número máximo de imágenes a mostrar
    """
    num_mostrar = min(num_mostrar, len(resultados))
    
    # Calcular filas y columnas
    cols = 5
    rows = (num_mostrar + cols - 1) // cols
    
    plt.figure(figsize=(20, rows * 4))
    
    for i, (ruta, clase, confianza, prob) in enumerate(resultados[:num_mostrar], 1):
        try:
            img = Image.open(ruta)
            
            plt.subplot(rows, cols, i)
            plt.imshow(img)
            plt.axis('off')
            
            # Color del título basado en confianza
            if confianza > 80:
                color = 'green'
            elif confianza > 60:
                color = 'orange'
            else:
                color = 'red'
            
            # Título con información
            nombre_archivo = os.path.basename(ruta)
            titulo = f"{clase.upper()}\n{confianza:.1f}%\n{nombre_archivo[:15]}..."
            plt.title(titulo, fontsize=10, color=color, fontweight='bold')
            
        except Exception as e:
            print(f"⚠️  Error mostrando imagen {ruta}: {e}")
    
    plt.tight_layout()
    plt.suptitle('🤖 PREDICCIONES DEL MODELO - MobileNetV2',
                 fontsize=16, fontweight='bold', y=1.02)
    plt.savefig('resultados_predicciones.png', dpi=150, bbox_inches='tight')
    print("💾 Gráfico guardado como: resultados_predicciones.png")
    plt.show()


def mostrar_estadisticas(stats):
    """
    Muestra las estadísticas de las predicciones de forma visual.
    
    Args:
        stats (dict): Diccionario con estadísticas
    """
    plt.figure(figsize=(14, 5))
    
    # Gráfico de distribución de predicciones
    plt.subplot(1, 2, 1)
    labels = ['🐱 Cats', '🐶 Dogs']
    sizes = [stats['predicciones_cats'], stats['predicciones_dogs']]
    colors = ['#FF6B6B', '#4ECDC4']
    explode = (0.05, 0.05)
    
    plt.pie(sizes, explode=explode, labels=labels, colors=colors,
            autopct='%1.1f%%', shadow=True, startangle=90,
            textprops={'fontsize': 12, 'fontweight': 'bold'})
    plt.title('Distribución de Predicciones', fontsize=14, fontweight='bold')
    
    # Gráfico de barras de confianza
    plt.subplot(1, 2, 2)
    metricas = ['Promedio', 'Mínima', 'Máxima']
    valores = [
        stats['confianza_promedio'],
        stats['confianza_minima'],
        stats['confianza_maxima']
    ]
    colores = ['#45B7D1', '#FFA07A', '#98D8C8']
    
    bars = plt.bar(metricas, valores, color=colores, alpha=0.8, edgecolor='black')
    plt.title('Niveles de Confianza (%)', fontsize=14, fontweight='bold')
    plt.ylabel('Confianza (%)', fontsize=11)
    plt.ylim(0, 100)
    plt.grid(axis='y', alpha=0.3)
    
    # Agregar valores en las barras
    for bar, valor in zip(bars, valores):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                 f'{valor:.1f}%', ha='center', va='bottom',
                 fontweight='bold', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('estadisticas_predicciones.png', dpi=150, bbox_inches='tight')
    print("💾 Gráfico guardado como: estadisticas_predicciones.png")
    plt.show()


def imprimir_reporte_detallado(resultados, stats):
    """
    Imprime un reporte detallado en consola.
    
    Args:
        resultados (list): Lista de resultados
        stats (dict): Estadísticas
    """
    print("\n" + "="*70)
    print("📊 REPORTE DETALLADO DE PREDICCIONES")
    print("="*70)
    
    print(f"\n📈 ESTADÍSTICAS GENERALES:")
    print(f"   • Total de imágenes analizadas: {stats['total_imagenes']}")
    print(f"   • 🐱 Gatos predichos: {stats['predicciones_cats']} ({stats['porcentaje_cats']:.1f}%)")
    print(f"   • 🐶 Perros predichos: {stats['predicciones_dogs']} ({stats['porcentaje_dogs']:.1f}%)")
    
    print(f"\n🎯 MÉTRICAS DE CONFIANZA:")
    print(f"   • Confianza promedio: {stats['confianza_promedio']:.2f}%")
    print(f"   • Confianza mínima: {stats['confianza_minima']:.2f}%")
    print(f"   • Confianza máxima: {stats['confianza_maxima']:.2f}%")
    print(f"   • Desviación estándar: {stats['confianza_std']:.2f}%")
    
    # Mostrar predicciones con baja confianza
    print(f"\n⚠️  PREDICCIONES CON BAJA CONFIANZA (< 70%):")
    bajas_confianzas = [(r[0], r[1], r[2]) for r in resultados if r[2] < 70 and r[1] != 'error']
    
    if bajas_confianzas:
        for ruta, clase, conf in bajas_confianzas[:10]:
            nombre = os.path.basename(ruta)
            print(f"   • {nombre}: {clase} ({conf:.1f}%)")
        if len(bajas_confianzas) > 10:
            print(f"   ... y {len(bajas_confianzas) - 10} más")
    else:
        print("   ✅ Todas las predicciones tienen confianza >= 70%")
    
    # Mostrar predicciones con alta confianza
    print(f"\n✅ PREDICCIONES CON ALTA CONFIANZA (> 90%):")
    altas_confianzas = [(r[0], r[1], r[2]) for r in resultados if r[2] > 90]
    print(f"   • Total: {len(altas_confianzas)} imágenes ({len(altas_confianzas)/len(resultados)*100:.1f}%)")
    
    print("\n" + "="*70)


def main():
    """
    Función principal para ejecutar el test del modelo.
    """
    print("🚀 INICIANDO TEST DEL MODELO PREENTRENADO")
    print("="*70)
    
    # Configuración de rutas
    directorio_actual = os.path.dirname(os.path.abspath(__file__))
    directorio_imagenes = os.path.join(directorio_actual, "images")
    ruta_modelo = os.path.join(directorio_actual, "..", "modelo", "modelo.weights.h5")
    
    print(f"📁 Directorio de imágenes: {directorio_imagenes}")
    print(f"🤖 Ruta del modelo: {ruta_modelo}")
    
    # Validar que existe el directorio de imágenes
    if not os.path.exists(directorio_imagenes):
        print(f"\n❌ Error: No se encontró el directorio 'images'")
        print(f"   Por favor, crea la carpeta: {directorio_imagenes}")
        return
    
    # Validar que existe el modelo
    if not os.path.exists(ruta_modelo):
        print(f"\n❌ Error: No se encontró el modelo")
        print(f"   Por favor, verifica la ruta: {ruta_modelo}")
        return
    
    try:
        # Cargar el predictor
        print("\n🔄 Cargando modelo...")
        predictor = ModeloPredictor(ruta_modelo)
        
        # Obtener imágenes del directorio
        print(f"\n🔍 Buscando imágenes en: {directorio_imagenes}")
        imagenes = obtener_imagenes_directorio(directorio_imagenes)
        
        if len(imagenes) == 0:
            print("❌ No se encontraron imágenes en el directorio")
            return
        
        print(f"✅ Encontradas {len(imagenes)} imágenes")
        
        # Realizar predicciones
        print(f"\n🤖 Realizando predicciones...")
        resultados = predictor.predecir_batch(imagenes)
        
        # Calcular estadísticas
        stats = predictor.obtener_estadisticas(resultados)
        
        # Mostrar reporte en consola
        imprimir_reporte_detallado(resultados, stats)
        
        # Mostrar visualizaciones
        print(f"\n📊 Generando visualizaciones...")
        
        # Seleccionar imágenes aleatorias para mostrar
        num_mostrar = min(15, len(resultados))
        resultados_muestra = random.sample(resultados, num_mostrar)
        
        mostrar_predicciones_visuales(resultados_muestra, num_mostrar)
        mostrar_estadisticas(stats)
        
        print(f"\n✅ TEST COMPLETADO EXITOSAMENTE!")
        print(f"   Los resultados visuales fueron guardados en el directorio actual")
        
    except Exception as e:
        print(f"\n❌ Error durante el test: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()