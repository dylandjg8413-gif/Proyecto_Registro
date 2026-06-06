// JavaScript principal para SisReg

document.addEventListener('DOMContentLoaded', function() {
    // Inicializar tooltips de Bootstrap
    initializeTooltips();
    
    // Validar formularios
    validateForms();
    
    // Activar sidebar responsivo
    activateSidebar();
    
    // Confirmar acciones destructivas
    confirmDestructive();
});

/**
 * Inicializar tooltips de Bootstrap
 */
function initializeTooltips() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

/**
 * Validar formularios del lado del cliente
 */
function validateForms() {
    const forms = document.querySelectorAll('form[novalidate]');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            if (!form.checkValidity()) {
                e.preventDefault();
                e.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });
}

/**
 * Activar sidebar responsivo
 */
function activateSidebar() {
    const sidebarToggle = document.querySelector('[data-bs-toggle="collapse"][data-bs-target="#sidebar"]');
    if (sidebarToggle) {
        sidebarToggle.addEventListener('click', function() {
            const sidebar = document.getElementById('sidebar');
            if (sidebar) {
                sidebar.classList.toggle('show');
            }
        });
    }
}

/**
 * Confirmar acciones destructivas
 */
function confirmDestructive() {
    const confirmButtons = document.querySelectorAll('[onclick*="confirm"]');
    
    confirmButtons.forEach(btn => {
        btn.addEventListener('click', function(e) {
            const message = this.getAttribute('onclick').match(/'([^']*)'/)?.[1] || '¿Estás seguro?';
            if (!confirm(message)) {
                e.preventDefault();
            }
        });
    });
}

/**
 * Mostrar notificación
 */
function showNotification(message, type = 'info') {
    const alertClass = `alert alert-${type}`;
    const alertHTML = `
        <div class="${alertClass} alert-dismissible fade show" role="alert">
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    const container = document.querySelector('.contenido-principal') || document.body;
    const alertElement = document.createElement('div');
    alertElement.innerHTML = alertHTML;
    container.insertBefore(alertElement.firstElementChild, container.firstChild);
}

/**
 * Funciones para manejo de fotografías
 */
function previewFoto(input, previewId) {
    if (input.files && input.files[0]) {
        const reader = new FileReader();
        
        reader.onload = function(e) {
            const preview = document.getElementById(previewId);
            if (preview) {
                preview.src = e.target.result;
                preview.style.display = 'block';
            }
        };
        
        reader.readAsDataURL(input.files[0]);
    }
}

/**
 * Validar tamaño de archivo
 */
function validateFileSize(input, maxSizeMB = 16) {
    if (input.files && input.files[0]) {
        const maxSizeBytes = maxSizeMB * 1024 * 1024;
        if (input.files[0].size > maxSizeBytes) {
            showNotification(`El archivo es demasiado grande. Máximo: ${maxSizeMB}MB`, 'danger');
            input.value = '';
            return false;
        }
    }
    return true;
}

/**
 * Validar tipo de archivo
 */
function validateFileType(input, allowedTypes = ['image/jpeg', 'image/png', 'image/gif']) {
    if (input.files && input.files[0]) {
        if (!allowedTypes.includes(input.files[0].type)) {
            showNotification('Tipo de archivo no permitido. Solo se aceptan: ' + allowedTypes.join(', '), 'danger');
            input.value = '';
            return false;
        }
    }
    return true;
}

/**
 * Capturar foto desde cámara web
 */
async function capturarFotoWebcam() {
    try {
        const stream = await navigator.mediaDevices.getUserMedia({
            video: {
                facingMode: 'user'
            }
        });
        
        const video = document.createElement('video');
        video.srcObject = stream;
        video.play();
        
        // Crear modal para la cámara
        const modal = new bootstrap.Modal(document.getElementById('cameraModal'));
        modal.show();
        
        // Capturar foto cuando se presione el botón
        document.getElementById('capturarBtn')?.addEventListener('click', function() {
            const canvas = document.createElement('canvas');
            canvas.width = video.videoWidth;
            canvas.height = video.videoHeight;
            
            const ctx = canvas.getContext('2d');
            ctx.drawImage(video, 0, 0);
            
            canvas.toBlob(function(blob) {
                const dataUrl = canvas.toDataURL('image/jpeg');
                document.getElementById('fotoPreview')?.setAttribute('src', dataUrl);
                
                // Detener el stream
                stream.getTracks().forEach(track => track.stop());
                modal.hide();
            }, 'image/jpeg', 0.95);
        });
    } catch (error) {
        showNotification('No se pudo acceder a la cámara: ' + error.message, 'danger');
    }
}

/**
 * Exportar tabla a CSV
 */
function exportTableToCSV(filename) {
    const table = document.querySelector('table');
    if (!table) {
        showNotification('No hay tabla para exportar', 'warning');
        return;
    }
    
    let csv = [];
    const rows = table.querySelectorAll('tr');
    
    rows.forEach(row => {
        const cols = row.querySelectorAll('td, th');
        const csvRow = [];
        
        cols.forEach(col => {
            csvRow.push('"' + col.innerText.replace(/"/g, '""') + '"');
        });
        
        csv.push(csvRow.join(','));
    });
    
    downloadCSV(csv.join('\n'), filename);
}

/**
 * Descargar archivo CSV
 */
function downloadCSV(csv, filename) {
    const csvFile = new Blob([csv], { type: 'text/csv' });
    const downloadLink = document.createElement('a');
    
    downloadLink.href = URL.createObjectURL(csvFile);
    downloadLink.download = filename || 'export.csv';
    document.body.appendChild(downloadLink);
    downloadLink.click();
    document.body.removeChild(downloadLink);
}

/**
 * Buscar con debounce
 */
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

/**
 * Búsqueda en tiempo real
 */
const liveSearch = debounce(function(query) {
    // Implementar búsqueda en tiempo real si es necesario
    console.log('Buscando:', query);
}, 300);

/**
 * Limpiar formulario
 */
function clearForm(formId) {
    const form = document.getElementById(formId);
    if (form) {
        form.reset();
        form.classList.remove('was-validated');
    }
}

/**
 * Habilitar/deshabilitar botón de envío
 */
function toggleSubmitButton(formId, enableOnChange = true) {
    const form = document.getElementById(formId);
    const submitBtn = form?.querySelector('button[type="submit"]');
    
    if (form && submitBtn) {
        if (enableOnChange) {
            form.addEventListener('change', function() {
                submitBtn.disabled = false;
            });
        }
    }
}

/**
 * Mostrar spinner de carga
 */
function showLoadingSpinner(element) {
    if (element) {
        element.innerHTML = '<span class="loading"></span> Cargando...';
        element.disabled = true;
    }
}

/**
 * Ocultar spinner de carga
 */
function hideLoadingSpinner(element, text) {
    if (element) {
        element.innerHTML = text;
        element.disabled = false;
    }
}

/**
 * Validar identificación (formato básico)
 */
function validateIdentification(idNumber) {
    // Validar que no esté vacío y tenga al menos 5 caracteres
    return idNumber && idNumber.length >= 5;
}

/**
 * Validar email
 */
function validateEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

/**
 * Lanzar notificación de error
 */
function showError(message) {
    showNotification(message, 'danger');
}

/**
 * Lanzar notificación de éxito
 */
function showSuccess(message) {
    showNotification(message, 'success');
}

/**
 * Lanzar notificación de advertencia
 */
function showWarning(message) {
    showNotification(message, 'warning');
}

// Exportar funciones para uso global
window.SisReg = {
    showNotification,
    previewFoto,
    validateFileSize,
    validateFileType,
    capturarFotoWebcam,
    exportTableToCSV,
    clearForm,
    toggleSubmitButton,
    showLoadingSpinner,
    hideLoadingSpinner,
    validateIdentification,
    validateEmail,
    showError,
    showSuccess,
    showWarning
};
