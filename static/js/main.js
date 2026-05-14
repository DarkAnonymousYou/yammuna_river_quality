document.addEventListener('DOMContentLoaded', () => {
    
    // 1. Prediction Form AJAX Handling
    const predictForm = document.getElementById('predict-form');
    const resultReport = document.getElementById('result-report');
    const finalResultText = document.getElementById('final-result-text');
    const reportDate = document.getElementById('report-date');
    const reportIcon = document.getElementById('report-icon');
    const submitBtn = document.getElementById('submit-btn');

    if(predictForm) {
        predictForm.addEventListener('submit', async (e) => {
            e.preventDefault(); // Prevent page reload!
            
            // Show loading state
            const originalBtnHtml = submitBtn.innerHTML;
            submitBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Analyzing...';
            submitBtn.disabled = true;

            const formData = new FormData(predictForm);
            
            try {
                const response = await fetch('/predict', {
                    method: 'POST',
                    body: formData
                });
                
                const data = await response.json();
                
                // Populate Report Card Data Summary
                const placeSelect = document.getElementById('place');
                const placeText = placeSelect.options[placeSelect.selectedIndex].text;
                
                const date = new Date();
                reportDate.textContent = date.toLocaleString();
                
                document.getElementById('rep-loc').textContent = placeText;
                document.getElementById('rep-ph').textContent = formData.get('ph');
                document.getElementById('rep-do').textContent = formData.get('do');
                document.getElementById('rep-bod').textContent = formData.get('bod');
                document.getElementById('rep-cod').textContent = formData.get('cod');
                document.getElementById('rep-tc').textContent = formData.get('tc');
                document.getElementById('rep-fc').textContent = formData.get('fc');

                finalResultText.textContent = data.result;

                // Handle error colors
                if(data.result.includes('Wrong Input') || data.result.includes('Error')) {
                    resultReport.classList.add('error');
                    reportIcon.innerHTML = '<i class="fa-solid fa-triangle-exclamation"></i>';
                } else {
                    resultReport.classList.remove('error');
                    reportIcon.innerHTML = '<i class="fa-solid fa-check-circle"></i>';
                }

                // Show report and scroll
                resultReport.style.display = 'block';
                resultReport.classList.add('active');
                
                setTimeout(() => {
                    resultReport.scrollIntoView({ behavior: 'smooth', block: 'center' });
                }, 100);

            } catch (error) {
                console.error("Error predicting:", error);
                alert("An error occurred while generating the report. Please check your connection.");
            } finally {
                // Restore button
                submitBtn.innerHTML = originalBtnHtml;
                submitBtn.disabled = false;
            }
        });
    }

    // Reset Form & Report globally accessible
    window.resetReport = function() {
        if(resultReport) {
            resultReport.style.display = 'none';
            resultReport.classList.remove('active');
            resultReport.classList.remove('error');
        }
    };

    // Share Report function
    window.shareReport = function() {
        const textToShare = "Just analyzed Yamuna water quality using the AquaPredict ML Model! Result: " + finalResultText.textContent;
        if (navigator.share) {
            navigator.share({
                title: 'Water Quality Report',
                text: textToShare,
                url: window.location.href,
            }).catch(console.error);
        } else {
            // Fallback to clipboard
            navigator.clipboard.writeText(textToShare).then(() => {
                alert("Report result copied to clipboard! You can paste it on LinkedIn or Twitter.");
            });
        }
    };

    // 2. Testimonial Slider Logic
    let slideIndex = 0;
    const slides = document.querySelectorAll('.slide');
    const dots = document.querySelectorAll('.dot');
    let slideInterval;

    function showSlides(n) {
        if (!slides.length) return;
        
        slides.forEach(slide => slide.classList.remove('active'));
        dots.forEach(dot => dot.classList.remove('active'));
        
        slideIndex = n;
        if (slideIndex >= slides.length) slideIndex = 0;
        if (slideIndex < 0) slideIndex = slides.length - 1;
        
        slides[slideIndex].classList.add('active');
        dots[slideIndex].classList.add('active');
    }

    window.currentSlide = function(n) {
        clearInterval(slideInterval);
        showSlides(n);
        startSlideShow();
    }

    window.plusSlides = function(n) {
        clearInterval(slideInterval);
        showSlides(slideIndex + n);
        startSlideShow();
    }

    function nextSlide() {
        showSlides(slideIndex + 1);
    }

    function startSlideShow() {
        if (slides.length > 0) {
            slideInterval = setInterval(nextSlide, 5000); // Change slide every 5 seconds
        }
    }

    // Initialize Slider
    if (slides.length > 0) {
        showSlides(0);
        startSlideShow();
    }
});
