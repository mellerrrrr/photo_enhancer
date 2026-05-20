const UPLOAD_URL = 'http://127.0.0.1:8000/enhance-photo/';
const BASE_URL = 'http://127.0.0.1:8000';

const uploadSection = document.getElementById('upload-section');
const loadingSection = document.getElementById('loading-section');
const resultSection = document.getElementById('result-section');
const errorSection = document.getElementById('error-section');

const dropZone = document.getElementById('drop-zone');
const fileInput = document.getElementById('file-input');
const errorMessage = document.getElementById('error-message');

const imgBefore = document.getElementById('image-before');
const imgAfter = document.getElementById('image-after');
const slider = document.getElementById('slider');
const sliderHandle = document.getElementById('slider-handle');

const btnReset = document.getElementById('btn-reset');
const btnErrorReset = document.getElementById('btn-error-reset');
const btnDownload = document.getElementById('btn-download');
const processTimeDisplay = document.getElementById('processing-time');

dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('drag-over');
});

dropZone.addEventListener('dragleave', () => {
    dropZone.classList.remove('drag-over');
});

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('drag-over');
    
    if (e.dataTransfer.files.length > 0) {
        handleFile(e.dataTransfer.files[0]);
    }
});

fileInput.addEventListener('change', (e) => {
    if (e.target.files.length > 0) {
        handleFile(e.target.files[0]);
    }
});

function handleFile(file) {
    if (!file.type.startsWith('image/')) {
        showError('Пожалуйста, загрузите изображение (JPEG, PNG).');
        return;
    }

    const reader = new FileReader();
    reader.onload = (e) => {
        imgBefore.src = e.target.result;
    };
    reader.readAsDataURL(file);

    uploadImage(file);
}

async function uploadImage(file) {
    switchSection(loadingSection);

    const formData = new FormData();
    formData.append('file', file);

    try {
        const response = await fetch(UPLOAD_URL, {
            method: 'POST',
            body: formData,
        });

        if (!response.ok) {
            throw new Error(`Ошибка сервера: ${response.status}`);
        }

        const data = await response.json();

        if (data.status === 'success') {
            const finalImageUrl = BASE_URL + data.download_url;
            
            const img = new Image();
            img.onload = () => {
                imgAfter.src = finalImageUrl;
                
                fetch(finalImageUrl)
                    .then(res => res.blob())
                    .then(blob => {
                        const blobUrl = URL.createObjectURL(blob);
                        btnDownload.href = blobUrl;
                        btnDownload.download = `enhanced_${file.name}`;
                    })
                    .catch(e => console.error("Blob download error", e));

                processTimeDisplay.textContent = `Обработано за ${data.processing_time}`;
                
                slider.value = 50;
                updateSliderPosition(50);
                
                switchSection(resultSection);
            };
            img.onerror = () => {
                showError('Не удалось загрузить улучшенное изображение.');
            };
            img.src = finalImageUrl;
            
        } else {
            showError(data.message || 'Произошла неизвестная ошибка.');
        }

    } catch (err) {
        console.error('Upload Error:', err);
        showError('Не удалось подключиться к серверу. Убедитесь, что backend запущен.');
    }
}

function updateSliderPosition(value) {
    document.querySelector('.image-comparison').style.setProperty('--position', `${value}%`);
    sliderHandle.style.left = `${value}%`;
}

slider.addEventListener('input', (e) => {
    updateSliderPosition(e.target.value);
});

function switchSection(sectionToShow) {
    [uploadSection, loadingSection, resultSection, errorSection].forEach(sec => {
        sec.classList.add('hidden');
        sec.classList.remove('fade-in');
    });
    
    sectionToShow.classList.remove('hidden');
    setTimeout(() => {
        sectionToShow.classList.add('fade-in');
    }, 10);
}

function showError(message) {
    errorMessage.textContent = message;
    switchSection(errorSection);
}

btnReset.addEventListener('click', () => {
    fileInput.value = '';
    switchSection(uploadSection);
});

btnErrorReset.addEventListener('click', () => {
    fileInput.value = '';
    switchSection(uploadSection);
});

updateSliderPosition(50);
switchSection(uploadSection);
