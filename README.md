# 🐱🐶 Clasificador de Gatos y Perros

Aplicación web para clasificación de imágenes de gatos y perros usando Deep Learning con MobileNetV2 y TensorFlow.

## 📋 Características

- ✅ Clasificación de imágenes en tiempo real
- ✅ Soporte para múltiples imágenes simultáneas
- ✅ Interfaz responsive con Bootstrap 5
- ✅ Sistema de paginación (máximo 10 imágenes por vista)
- ✅ Visualización de confianza de predicción
- ✅ Arquitectura modular (Backend/Frontend separados)
- ✅ API RESTful con Flask

## 🏗️ Estructura del Proyecto

```
proyectoDeteccionPerrosGatos/
├── backend/                    # Backend Flask
│   ├── __init__.py            # Inicialización de la app
│   └── routes.py              # Endpoints del API
├── frontend/                   # Frontend web
│   ├── static/
│   │   ├── css/
│   │   │   └── styles.css     # Estilos personalizados
│   │   └── js/
│   │       └── app.js         # Lógica del frontend
│   ├── index.html             # Página principal
│   └── app.py                 # Servidor frontend
├── service/                    # Servicios de predicción
│   └── predictor.py           # Clase ModeloPredictor
├── modelo/                     # Modelo entrenado
│   └── modelo.weights.h5      # Pesos del modelo
├── uploads/                    # Carpeta temporal (auto-creada)
├── backend_run.py             # Iniciar backend
├── frontend_run.py            # Iniciar frontend
├── requirements.txt           # Dependencias
└── README.md                  # Este archivo
```

## 🚀 Instalación

### 1. Clonar o descargar el proyecto

```bash
cd proyectoDeteccionPerrosGatos
```

### 2. Crear entorno virtual (recomendado)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

## 🎮 Uso

### Opción 1: Iniciar Backend y Frontend por separado

#### Terminal 1 - Backend:
```bash
python backend_run.py
```
El backend estará disponible en: `http://localhost:5000`

#### Terminal 2 - Frontend:
```bash
python frontend_run.py
```
El frontend estará disponible en: `http://localhost:3000`

### Opción 2: Usar el navegador directamente

Una vez que el backend esté corriendo, abre tu navegador en:
```
http://localhost:3000
```

## 📡 Endpoints del API

### Health Check
```http
GET /api/health
```
Verifica que el servicio está activo.

### Predicción
```http
POST /api/predict
Content-Type: multipart/form-data

Body:
- images: archivo(s) de imagen
```
Retorna las predicciones para las imágenes enviadas.

### Información del Modelo
```http
GET /api/model-info
```
Retorna información sobre el modelo cargado.

## 🎨 Interfaz de Usuario

1. **Seleccionar Imágenes**: Haz clic en el input de archivos y selecciona una o varias imágenes
2. **Clasificar**: Presiona el botón "Clasificar Imágenes"
3. **Ver Resultados**: 
   - Estadísticas generales (total, gatos, perros)
   - Grid de imágenes con predicciones
   - Barra de confianza para cada predicción
   - Controles de navegación (si hay más de 10 imágenes)

## 🔧 Tecnologías Utilizadas

### Backend
- **Flask**: Framework web
- **TensorFlow**: Deep Learning
- **MobileNetV2**: Arquitectura del modelo
- **Flask-CORS**: Manejo de CORS

### Frontend
- **HTML5/CSS3/JavaScript**: Base del frontend
- **Bootstrap 5**: Framework CSS
- **Bootstrap Icons**: Iconografía
- **Fetch API**: Comunicación con el backend

## 📊 Modelo

- **Arquitectura**: MobileNetV2 (Transfer Learning)
- **Input**: Imágenes 224x224 RGB
- **Output**: Clasificación binaria (cats/dogs)
- **Activación**: Sigmoid
- **Clases**: 
  - `cats` (gatos) - probabilidad < 0.5
  - `dogs` (perros) - probabilidad > 0.5

## 🐛 Troubleshooting

### El backend no inicia
- Verifica que el archivo `modelo/modelo.weights.h5` existe
- Asegúrate de tener todas las dependencias instaladas
- Revisa que el puerto 5000 no esté ocupado

### El frontend no se conecta al backend
- Verifica que el backend esté corriendo en `http://localhost:5000`
- Revisa la consola del navegador para errores de CORS
- Asegúrate de que ambos servidores estén corriendo

### Error al cargar imágenes
- Verifica que las imágenes sean formatos válidos (jpg, jpeg, png)
- El tamaño máximo por archivo es 16MB
- Asegúrate de tener permisos de escritura en la carpeta `uploads/`

## 📝 Notas

- La carpeta `uploads/` se crea automáticamente y almacena temporalmente las imágenes
- Las imágenes temporales se eliminan después de cada predicción
- El modelo se carga una sola vez al iniciar el backend (lazy loading)
- Se recomienda usar imágenes de buena calidad para mejores resultados

## 👨‍💻 Desarrollo

Para modificar el proyecto:

1. **Backend**: Edita `backend/routes.py` para agregar endpoints
2. **Frontend**: Modifica `frontend/static/js/app.js` para cambiar la lógica
3. **Estilos**: Edita `frontend/static/css/styles.css`
4. **Servicio**: Modifica `service/predictor.py` para cambiar la predicción

## 📄 Licencia

Este proyecto es de uso educativo.

---

**Desarrollado con ❤️ usando Flask + TensorFlow + Bootstrap**
