// ============================================
// VIDEO CONVERTER - JAVASCRIPT
// ============================================

const API_URL = 'http://127.0.0.1:5000';
const uploadArea = document.getElementById('uploadArea');
const fileInput = document.getElementById('fileInput');
const presetSelect = document.getElementById('presetSelect');
const qualitySelect = document.getElementById('qualitySelect');
const formatSelect = document.getElementById('formatSelect');
const statusText = document.getElementById('statusText');
const statusDot = document.getElementById('statusDot');

// ============================================
// INICIALIZAÇÃO
// ============================================

document.addEventListener('DOMContentLoaded', () => {
    setupEventListeners();
    checkStatus();
    refreshVideos();
    setInterval(refreshVideos, 5000); // Atualizar a cada 5 segundos
    setInterval(checkStatus, 10000); // Verificar status a cada 10 segundos
});

// ============================================
// EVENT LISTENERS
// ============================================

function setupEventListeners() {
    // Upload area
    uploadArea.addEventListener('click', () => fileInput.click());
    uploadArea.addEventListener('dragover', handleDragOver);
    uploadArea.addEventListener('dragleave', handleDragLeave);
    uploadArea.addEventListener('drop', handleDrop);

    // File input
    fileInput.addEventListener('change', handleFileSelect);

    // Quality slider
    qualitySelect.addEventListener('input', (e) => {
        qualityValue.textContent = e.target.value;
    });
}

// ============================================
// UPLOAD HANDLING
// ============================================

function handleDragOver(e) {
    e.preventDefault();
    uploadArea.classList.add('dragover');
}

function handleDragLeave(e) {
    e.preventDefault();
    uploadArea.classList.remove('dragover');
}

function handleDrop(e) {
    e.preventDefault();
    uploadArea.classList.remove('dragover');
    const files = e.dataTransfer.files;
    handleFiles(files);
}

function handleFileSelect(e) {
    const files = e.target.files;
    handleFiles(files);
}

async function handleFiles(files) {
    if (files.length === 0) return;

    // Validar extensões
    const supportedExtensions = ['.mkv', '.avi', '.mov', '.flv', '.webm', '.wmv', '.m4v', '.3gp', '.ts', '.mts', '.mp4'];
    const validFiles = Array.from(files).filter(file => {
        const ext = '.' + file.name.split('.').pop().toLowerCase();
        if (!supportedExtensions.includes(ext)) {
            showToast(`Arquivo não suportado: ${file.name}`, 'error');
            return false;
        }
        if (file.size > 5 * 1024 * 1024 * 1024) { // 5GB
            showToast(`Arquivo muito grande: ${file.name}`, 'error');
            return false;
        }
        return true;
    });

    if (validFiles.length === 0) return;

    // Upload de arquivos
    for (let file of validFiles) {
        await uploadFile(file);
    }

    // Limpar input
    fileInput.value = '';
    refreshVideos();
}

async function uploadFile(file) {
    const formData = new FormData();
    formData.append('file', file);

    try {
        const xhr = new XMLHttpRequest();

        // Mostrar progresso
        xhr.upload.addEventListener('progress', (e) => {
            if (e.lengthComputable) {
                const percentComplete = (e.loaded / e.total) * 100;
                updateUploadProgress(percentComplete);
            }
        });

        xhr.addEventListener('load', () => {
            if (xhr.status === 200) {
                showToast(`Arquivo enviado: ${file.name}`, 'success');
                hideUploadProgress();
            } else {
                showToast(`Erro ao enviar: ${file.name}`, 'error');
            }
        });

        xhr.addEventListener('error', () => {
            showToast(`Erro de conexão ao enviar: ${file.name}`, 'error');
        });

        xhr.open('POST', `${API_URL}/api/upload`, true);
        xhr.send(formData);

        showUploadProgress();
    } catch (error) {
        showToast(`Erro ao enviar arquivo: ${error.message}`, 'error');
    }
}

function showUploadProgress() {
    document.getElementById('uploadProgress').style.display = 'block';
}

function hideUploadProgress() {
    document.getElementById('uploadProgress').style.display = 'none';
    document.getElementById('progressFill').style.width = '0%';
    document.getElementById('progressText').textContent = '0%';
}

function updateUploadProgress(percent) {
    document.getElementById('progressFill').style.width = percent + '%';
    document.getElementById('progressText').textContent = Math.round(percent) + '%';
}

// ============================================
// VIDEO MANAGEMENT
// ============================================

async function refreshVideos() {
    try {
        const response = await fetch(`${API_URL}/api/videos`);
        
        if (!response.ok) {
            console.error('Erro ao buscar vídeos:', response.status);
            return;
        }

        const data = await response.json();

        if (data.success) {
            displayVideos(data.videos);
        }
    } catch (error) {
        console.error('Erro ao atualizar vídeos:', error);
    }
}

function displayVideos(videos) {
    const inputVideos = videos.filter(v => v.type === 'input');
    const outputVideos = videos.filter(v => v.type === 'output');

    displayVideoGrid('inputVideos', inputVideos, 'input');
    displayVideoGrid('outputVideos', outputVideos, 'output');
}

function displayVideoGrid(elementId, videos, type) {
    const grid = document.getElementById(elementId);

    if (videos.length === 0) {
        grid.innerHTML = '<p class="empty-message">Nenhum vídeo ' + (type === 'input' ? 'para converter' : 'convertido ainda') + '</p>';
        return;
    }

    grid.innerHTML = videos.map(video => createVideoCard(video, type)).join('');
}

function createVideoCard(video, type) {
    const icon = getFileIcon(video.name);
    const createdDate = new Date(video.created).toLocaleDateString('pt-BR');

    let actions = '';
    if (type === 'input' && !video.converted) {
        actions = `
            <button class="btn-small btn-small-primary" onclick="convertVideo('${video.path}')">
                🚀 Converter
            </button>
        `;
    } else if (type === 'output') {
        actions = `
            <button class="btn-small btn-small-secondary" onclick="downloadVideo('${video.path}')">
                ⬇️ Download
            </button>
        `;
    }

    actions += `
        <button class="btn-small btn-small-danger" onclick="deleteVideo('${type}', '${video.path}')">
            🗑️ Deletar
        </button>
    `;

    const badge = video.converted ? `<span class="video-badge">✓ ${video.format || 'MP4'}</span>` : '';

    return `
        <div class="video-card">
            <div class="video-thumbnail">
                ${icon}
                ${badge}
            </div>
            <div class="video-info">
                <div class="video-name" title="${video.name}">${video.name}</div>
                <div class="video-meta">
                    <span>${video.size}</span>
                    <span>${createdDate}</span>
                </div>
                <div class="video-actions">
                    ${actions}
                </div>
            </div>
        </div>
    `;
}

function getFileIcon(filename) {
    const ext = filename.split('.').pop().toLowerCase();
    const iconMap = {
        'mkv': '🎬',
        'avi': '🎥',
        'mov': '📹',
        'flv': '🎞️',
        'webm': '🌐',
        'wmv': '📺',
        'mp4': '▶️',
        'm4v': '📱',
        '3gp': '☎️',
        'ts': '📡',
        'mts': '🎦'
    };
    return iconMap[ext] || '🎬';
}

async function convertVideo(filename) {
    try {
        const preset = presetSelect.value;
        const quality = qualitySelect.value;
        const format = formatSelect.value;

        const response = await fetch(`${API_URL}/api/convert`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                filename: filename,
                preset: preset,
                quality: parseInt(quality),
                format: format
            })
        });

        const data = await response.json();

        if (data.success) {
            showToast(`Conversão iniciada para ${filename} (${format.toUpperCase()})`, 'success');
            refreshVideos();
        } else {
            showToast(`Erro: ${data.error}`, 'error');
        }
    } catch (error) {
        showToast(`Erro ao iniciar conversão: ${error.message}`, 'error');
    }
}

async function downloadVideo(filename) {
    try {
        window.location.href = `${API_URL}/api/download/${filename}`;
        showToast(`Download iniciado: ${filename}`, 'info');
    } catch (error) {
        showToast(`Erro ao fazer download: ${error.message}`, 'error');
    }
}

async function deleteVideo(type, filename) {
    if (!confirm(`Tem certeza que deseja deletar: ${filename}?`)) {
        return;
    }

    try {
        const response = await fetch(`${API_URL}/api/delete/${type}/${filename}`, {
            method: 'DELETE'
        });

        const data = await response.json();

        if (data.success) {
            showToast(`Arquivo deletado: ${filename}`, 'success');
            refreshVideos();
        } else {
            showToast(`Erro: ${data.error}`, 'error');
        }
    } catch (error) {
        showToast(`Erro ao deletar arquivo: ${error.message}`, 'error');
    }
}

// ============================================
// STATUS CHECK
// ============================================

async function checkStatus() {
    try {
        const response = await fetch(`${API_URL}/api/status`);

        if (!response.ok) {
            updateStatusBadge(false);
            return;
        }

        const data = await response.json();

        if (data.success && data.ffmpeg_available) {
            updateStatusBadge(true);
        } else {
            updateStatusBadge(false);
        }
    } catch (error) {
        console.error('Erro ao verificar status:', error);
        updateStatusBadge(false);
    }
}

function updateStatusBadge(isHealthy) {
    if (isHealthy) {
        statusDot.classList.remove('error');
        statusText.textContent = '🟢 Sistema OK';
    } else {
        statusDot.classList.add('error');
        statusText.textContent = '🔴 FFmpeg Indisponível';
    }
}

// ============================================
// NOTIFICATIONS
// ============================================

function showToast(message, type = 'info') {
    const toastContainer = document.getElementById('toastContainer');
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.innerHTML = `
        <span class="toast-message">${message}</span>
        <span class="toast-close" onclick="this.parentElement.remove()">✕</span>
    `;

    toastContainer.appendChild(toast);

    // Auto-remove após 5 segundos
    setTimeout(() => {
        toast.remove();
    }, 5000);
}

// ============================================
// MODAL
// ============================================

function closeModal() {
    document.getElementById('modal').style.display = 'none';
}

function showModal(title, message) {
    document.getElementById('modalTitle').textContent = title;
    document.getElementById('modalMessage').textContent = message;
    document.getElementById('modal').style.display = 'block';
}

// Fechar modal ao clicar fora
window.onclick = function(event) {
    const modal = document.getElementById('modal');
    if (event.target == modal) {
        modal.style.display = 'none';
    }
}

// ============================================
// UTILITY FUNCTIONS
// ============================================

function formatFileSize(bytes) {
    if (bytes === 0) return '0 B';
    const k = 1024;
    const sizes = ['B', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}

// ============================================
// ERROR HANDLING
// ============================================

window.addEventListener('error', (event) => {
    console.error('Erro:', event.error);
    showToast('Ocorreu um erro. Verifique o console.', 'error');
});

// Feedback visual de carregamento
document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'visible') {
        refreshVideos();
        checkStatus();
    }
});
