// Configuración de la aplicación
const API_URL = 'http://localhost:5000/api';
const IMAGES_PER_PAGE = 10;

// Estado de la aplicación
let allPredictions = [];
let currentPage = 1;
let totalPages = 1;

// Elementos del DOM
const imageInput = document.getElementById('imageInput');
const predictBtn = document.getElementById('predictBtn');
const loadingSection = document.getElementById('loadingSection');
const resultsSection = document.getElementById('resultsSection');
const imagesGrid = document.getElementById('imagesGrid');
const statusBadge = document.getElementById('statusBadge');
const carouselControls = document.getElementById('carouselControls');
const prevBtn = document.getElementById('prevBtn');
const nextBtn = document.getElementById('nextBtn');
const pageInfo = document.getElementById('pageInfo');

// Event Listeners
imageInput.addEventListener('change', handleFileSelect);
predictBtn.addEventListener('click', handlePredict);
prevBtn.addEventListener('click', () => changePage(-1));
nextBtn.addEventListener('click', () => changePage(1));

// Verificar estado del servidor al cargar
window.addEventListener('load', checkServerStatus);

/**
 * Verifica si el servidor backend está activo
 */
async function checkServerStatus() {
    try {
        const response = await fetch(`${API_URL}/health`);
        if (response.ok) {
            updateStatus('success', 'Listo');
        } else {
            updateStatus('danger', 'Error en servidor');
        }
    } catch (error) {
        updateStatus('danger', 'Servidor desconectado');
        console.error('Error al conectar con el servidor:', error);
    }
}

/**
 * Actualiza el badge de estado
 */
function updateStatus(type, message) {
    statusBadge.className = `badge bg-${type}`;
    statusBadge.innerHTML = `<i class="bi bi-circle-fill"></i> ${message}`;
}

/**
 * Maneja la selección de archivos
 */
function handleFileSelect(event) {
    const files = event.target.files;
    if (files.length > 0) {
        predictBtn.disabled = false;
        predictBtn.innerHTML = `<i class="bi bi-magic"></i> Clasificar ${files.length} imagen${files.length > 1 ? 'es' : ''}`;
    } else {
        predictBtn.disabled = true;
        predictBtn.innerHTML = '<i class="bi bi-magic"></i> Clasificar Imágenes';
    }
}

/**
 * Maneja la predicción de imágenes
 */
async function handlePredict() {
    const files = imageInput.files;
    
    if (files.length === 0) {
        alert('Por favor selecciona al menos una imagen');
        return;
    }

    // Mostrar loading
    loadingSection.style.display = 'block';
    resultsSection.style.display = 'none';
    predictBtn.disabled = true;
    updateStatus('warning', 'Procesando...');

    // Crear FormData
    const formData = new FormData();
    for (let i = 0; i < files.length; i++) {
        formData.append('images', files[i]);
    }

    try {
        const response = await fetch(`${API_URL}/predict`, {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            throw new Error(`Error del servidor: ${response.status}`);
        }

        const data = await response.json();
        
        if (data.success) {
            allPredictions = data.predictions;
            currentPage = 1;
            totalPages = Math.ceil(allPredictions.length / IMAGES_PER_PAGE);
            
            displayResults();
            updateStatus('success', 'Completado');
        } else {
            throw new Error(data.error || 'Error desconocido');
        }

    } catch (error) {
        console.error('Error:', error);
        alert(`Error al procesar las imágenes: ${error.message}`);
        updateStatus('danger', 'Error');
    } finally {
        loadingSection.style.display = 'none';
        predictBtn.disabled = false;
    }
}

/**
 * Muestra los resultados de las predicciones
 */
function displayResults() {
    // Mostrar sección de resultados
    resultsSection.style.display = 'block';

    // Calcular estadísticas
    const totalImages = allPredictions.length;
    const totalCats = allPredictions.filter(p => p.clase === 'cats').length;
    const totalDogs = allPredictions.filter(p => p.clase === 'dogs').length;

    // Actualizar estadísticas
    document.getElementById('totalImages').textContent = totalImages;
    document.getElementById('totalCats').textContent = totalCats;
    document.getElementById('totalDogs').textContent = totalDogs;

    // Mostrar controles de carousel si hay más de 10 imágenes
    if (totalPages > 1) {
        carouselControls.style.display = 'flex !important';
        carouselControls.classList.remove('d-none');
        carouselControls.style.cssText = 'display: flex !important;';
    } else {
        carouselControls.style.display = 'none';
    }

    // Mostrar página actual
    displayPage(currentPage);
}

/**
 * Muestra una página específica de resultados
 */
function displayPage(page) {
    currentPage = page;
    
    // Calcular índices
    const startIdx = (page - 1) * IMAGES_PER_PAGE;
    const endIdx = Math.min(startIdx + IMAGES_PER_PAGE, allPredictions.length);
    const pageData = allPredictions.slice(startIdx, endIdx);

    // Limpiar grid
    imagesGrid.innerHTML = '';

    // Crear cards para cada imagen
    pageData.forEach((prediction, idx) => {
        const card = createImageCard(prediction, startIdx + idx + 1);
        imagesGrid.appendChild(card);
    });

    // Actualizar controles
    updateCarouselControls();
}

/**
 * Crea una card para mostrar una imagen con su predicción
 */
function createImageCard(prediction, index) {
    const col = document.createElement('div');
    col.className = 'col-12 col-sm-6 col-md-4 col-lg-3';

    const badgeClass = prediction.clase === 'cats' ? 'badge-cat' : 'badge-dog';
    const emoji = prediction.clase === 'cats' ? '🐱' : '🐶';
    const label = prediction.clase === 'cats' ? 'Gato' : 'Perro';
    
    // Determinar clase de confianza
    let confidenceClass = 'confidence-low';
    if (prediction.confianza >= 80) {
        confidenceClass = 'confidence-high';
    } else if (prediction.confianza >= 60) {
        confidenceClass = 'confidence-medium';
    }

    col.innerHTML = `
        <div class="image-card">
            <img src="${prediction.image_data}" alt="${prediction.filename}">
            <div class="image-card-body">
                <div class="d-flex justify-content-between align-items-center mb-2">
                    <span class="prediction-badge ${badgeClass}">
                        ${emoji} ${label}
                    </span>
                    <span class="badge bg-secondary">#${index}</span>
                </div>
                <div class="mb-2">
                    <small class="text-muted d-block text-truncate" title="${prediction.filename}">
                        ${prediction.filename}
                    </small>
                </div>
                <div class="d-flex justify-content-between align-items-center">
                    <small class="text-muted">Confianza:</small>
                    <strong class="text-primary">${prediction.confianza}%</strong>
                </div>
                <div class="confidence-bar">
                    <div class="confidence-fill ${confidenceClass}" 
                         style="width: ${prediction.confianza}%">
                    </div>
                </div>
            </div>
        </div>
    `;

    return col;
}

/**
 * Actualiza los controles del carousel
 */
function updateCarouselControls() {
    pageInfo.textContent = `Página ${currentPage} de ${totalPages}`;
    prevBtn.disabled = currentPage === 1;
    nextBtn.disabled = currentPage === totalPages;
}

/**
 * Cambia de página en el carousel
 */
function changePage(direction) {
    const newPage = currentPage + direction;
    if (newPage >= 1 && newPage <= totalPages) {
        displayPage(newPage);
        // Scroll suave hacia arriba
        resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
}

/**
 * Formatea el tamaño de archivo
 */
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}

// Log de inicialización
console.log('🚀 Aplicación de clasificación de gatos y perros iniciada');
console.log(`📡 API URL: ${API_URL}`);
console.log(`📊 Imágenes por página: ${IMAGES_PER_PAGE}`);
