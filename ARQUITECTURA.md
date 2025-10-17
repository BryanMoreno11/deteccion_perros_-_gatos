# 🏗️ Arquitectura del Sistema

## Diagrama de Componentes

```
┌─────────────────────────────────────────────────────────────┐
│                         USUARIO                              │
│                      (Navegador Web)                         │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           │ HTTP Requests
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                    FRONTEND (Puerto 3000)                    │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  index.html                                          │   │
│  │  - Interfaz de usuario                              │   │
│  │  - Selección de imágenes                            │   │
│  │  - Visualización de resultados                      │   │
│  └─────────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  app.js                                              │   │
│  │  - Lógica de negocio del cliente                    │   │
│  │  - Comunicación con API                             │   │
│  │  - Paginación (10 imágenes/página)                  │   │
│  └─────────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  styles.css                                          │   │
│  │  - Estilos personalizados                           │   │
│  │  - Responsive design (Bootstrap 5)                  │   │
│  └─────────────────────────────────────────────────────┘   │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           │ API Calls (Fetch)
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                    BACKEND (Puerto 5000)                     │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  routes.py (API Endpoints)                           │   │
│  │  ┌───────────────────────────────────────────────┐  │   │
│  │  │  GET  /api/health                             │  │   │
│  │  │  POST /api/predict                            │  │   │
│  │  │  GET  /api/model-info                         │  │   │
│  │  └───────────────────────────────────────────────┘  │   │
│  └─────────────────────────┬───────────────────────────┘   │
│                             │                               │
│                             │ Llama a                       │
│                             ▼                               │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  SERVICE LAYER                                       │   │
│  │  ┌───────────────────────────────────────────────┐  │   │
│  │  │  predictor.py                                 │  │   │
│  │  │  - ModeloPredictor (Clase)                    │  │   │
│  │  │  - predecir_imagen()                          │  │   │
│  │  │  - predecir_batch()                           │  │   │
│  │  └───────────────────────────────────────────────┘  │   │
│  └─────────────────────────┬───────────────────────────┘   │
│                             │                               │
│                             │ Usa                           │
│                             ▼                               │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  MODELO DE IA                                        │   │
│  │  ┌───────────────────────────────────────────────┐  │   │
│  │  │  modelo.weights.h5                            │  │   │
│  │  │  - MobileNetV2 (Transfer Learning)            │  │   │
│  │  │  - Input: 224x224 RGB                         │  │   │
│  │  │  - Output: Sigmoid (cats/dogs)                │  │   │
│  │  └───────────────────────────────────────────────┘  │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## Flujo de Datos

### 1. Carga de Imágenes
```
Usuario → Selecciona imágenes → Frontend valida → Crea FormData
```

### 2. Envío al Backend
```
Frontend → POST /api/predict → Backend recibe archivos → Guarda temporalmente
```

### 3. Procesamiento
```
Backend → Llama a ModeloPredictor → Carga modelo (lazy) → Procesa imagen
       → Normaliza (224x224) → Predicción → Retorna (clase, confianza)
```

### 4. Respuesta
```
Backend → Convierte imagen a base64 → JSON response → Frontend recibe
       → Actualiza UI → Muestra resultados con paginación
```

### 5. Limpieza
```
Backend → Elimina archivos temporales → Libera recursos
```

## Separación de Responsabilidades

### Frontend (`frontend/`)
- **Responsabilidad**: Interfaz de usuario y experiencia
- **Tecnologías**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Funciones**:
  - Captura de entrada del usuario
  - Validación de archivos
  - Comunicación con API
  - Renderizado de resultados
  - Paginación de imágenes

### Backend (`backend/`)
- **Responsabilidad**: API REST y lógica de negocio
- **Tecnologías**: Flask, Flask-CORS
- **Funciones**:
  - Endpoints HTTP
  - Validación de requests
  - Manejo de archivos
  - Orquestación de servicios
  - Manejo de errores

### Service Layer (`service/`)
- **Responsabilidad**: Lógica de predicción
- **Tecnologías**: TensorFlow, Keras, NumPy
- **Funciones**:
  - Carga del modelo
  - Preprocesamiento de imágenes
  - Inferencia
  - Post-procesamiento de resultados

### Modelo (`modelo/`)
- **Responsabilidad**: Pesos del modelo entrenado
- **Contenido**: `modelo.weights.h5`
- **Arquitectura**: MobileNetV2 + capas personalizadas

## Endpoints del API

### `GET /api/health`
**Descripción**: Verifica que el servicio está activo

**Response**:
```json
{
  "status": "ok",
  "message": "Servicio de predicción activo"
}
```

### `POST /api/predict`
**Descripción**: Predice la clase de una o más imágenes

**Request**:
- Content-Type: `multipart/form-data`
- Body: `images` (uno o más archivos)

**Response**:
```json
{
  "success": true,
  "total_images": 3,
  "predictions": [
    {
      "filename": "gato1.jpg",
      "clase": "cats",
      "confianza": 95.67,
      "probabilidad_raw": 0.0433,
      "image_data": "data:image/jpeg;base64,..."
    },
    ...
  ]
}
```

### `GET /api/model-info`
**Descripción**: Información sobre el modelo cargado

**Response**:
```json
{
  "input_shape": "(None, 224, 224, 3)",
  "output_shape": "(None, 1)",
  "clases": ["cats", "dogs"],
  "tamaño_imagen": [224, 224]
}
```

## Características Técnicas

### Seguridad
- ✅ CORS configurado
- ✅ Validación de tipos de archivo
- ✅ Límite de tamaño (16MB)
- ✅ Sanitización de nombres de archivo
- ✅ Limpieza automática de archivos temporales

### Performance
- ✅ Lazy loading del modelo
- ✅ Singleton pattern para el predictor
- ✅ Paginación en frontend (10 imágenes)
- ✅ Predicción en batch

### Escalabilidad
- ✅ Arquitectura modular
- ✅ Separación frontend/backend
- ✅ API RESTful
- ✅ Fácil de dockerizar

### UX/UI
- ✅ Responsive design
- ✅ Feedback visual (loading, badges)
- ✅ Estadísticas en tiempo real
- ✅ Navegación por páginas
- ✅ Indicadores de confianza

## Tecnologías Utilizadas

### Backend
| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| Python | 3.x | Lenguaje base |
| Flask | 3.0.0 | Framework web |
| TensorFlow | 2.16.1 | Deep Learning |
| Flask-CORS | 4.0.0 | CORS handling |
| Pillow | 10.2.0 | Procesamiento de imágenes |
| NumPy | 1.26.3 | Operaciones numéricas |

### Frontend
| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| HTML5 | - | Estructura |
| CSS3 | - | Estilos |
| JavaScript | ES6+ | Lógica |
| Bootstrap | 5.3.0 | Framework CSS |
| Bootstrap Icons | 1.11.0 | Iconografía |
| Fetch API | - | HTTP requests |

## Mejoras Futuras

### Funcionalidades
- [ ] Historial de predicciones
- [ ] Exportar resultados a CSV/PDF
- [ ] Comparación de múltiples modelos
- [ ] Modo batch con carpetas
- [ ] Drag & drop de imágenes

### Técnicas
- [ ] Containerización con Docker
- [ ] CI/CD pipeline
- [ ] Tests unitarios y de integración
- [ ] Logging estructurado
- [ ] Métricas y monitoreo

### UI/UX
- [ ] Modo oscuro
- [ ] Animaciones mejoradas
- [ ] Zoom en imágenes
- [ ] Filtros y búsqueda
- [ ] Internacionalización (i18n)

---

**Última actualización**: 2025-09-30
