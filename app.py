from flask import Flask, render_template_string
import datetime

app = Flask(__name__)

# HTML template with external CSS link
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My Custom Hello World App</title>
    <!-- Google Fonts -->
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&family=Dancing+Script:wght@700&display=swap" rel="stylesheet">
    <!-- Font Awesome Icons -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    <!-- External CSS -->
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>
<body>
    <div class="container">
        <div class="header">
            <div class="logo">🚀</div>
            <h1>Hello, World!</h1>
            <p class="subtitle">Welcome to Danai's first Flask application</p>
        </div>
        
        
        
        <div class="center-image">
            <img src="{{ url_for('static', filename='images/car2.jfif') }}" alt="Car 2" class="main-car-image">
        </div>
        
        <div class="features">
            <div class="feature-card" onclick="showCodingSlideshow()">
                <div class="feature-icon">
                    <i class="fas fa-code"></i>
                </div>
                <h3>Coding</h3>
                <p>coding is cool</p>
            </div>
            <div class="feature-card">
                <div class="feature-icon">
                    <i class="fas fa-palette"></i>
                </div>
                <h3>Beautiful</h3>
                <p>Hit me for Modern design & animations</p>
            </div>
            <div class="feature-card">
                <div class="feature-icon">
                    <i class="fas fa-mobile-alt"></i>
                </div>
                <h3>Responsive</h3>
                <p>We make it work on all devices</p>
            </div>
        </div>
        
        <!-- Coding Slideshow Modal -->
        <div id="codingSlideshow" class="slideshow-modal">
            <div class="slideshow-content">
                <div class="slideshow-container">
                    <div class="slide active">
                        <img src="{{ url_for('static', filename='images/code1.jpeg') }}" alt="Code 1">
                        <div class="slide-text" id="slideText1">We develop webpages</div>
                    </div>
                    <div class="slide">
                        <img src="{{ url_for('static', filename='images/code2.jpeg') }}" alt="Code 2">
                        <div class="slide-text" id="slideText2">Cool applications</div>
                    </div>
                    <div class="slide">
                        <img src="{{ url_for('static', filename='images/code3.jpeg') }}" alt="Code 3">
                        <div class="slide-text" id="slideText3">Anything related to computers</div>
                    </div>
                </div>
                <div class="contact-info" id="contactInfo">
                    <h2>Contact me on +263774424330</h2>
                </div>
                <button class="back-btn" onclick="hideCodingSlideshow()">
                    <i class="fas fa-arrow-left"></i> Back to Home
                </button>
            </div>
        </div>
        
        <div class="counter">
            <div class="counter-value" id="counter">0</div>
            <p>Click the buttons to interact</p>
        </div>
        
        <div class="button-group">
            <button onclick="incrementCounter()">➕ Increment</button>
            <button class="secondary-btn" onclick="decrementCounter()">➖ Decrement</button>
            <button class="danger-btn" onclick="resetCounter()">🔄 Reset</button>
        </div>
        
        <div class="footer">
            <p>Built with ❤️ using Flask and Python</p>
            <div class="social-links">
                <a href="#" title="GitHub">📦</a>
                <a href="#" title="LinkedIn">💼</a>
                <a href="#" title="Twitter">🐦</a>
            </div>
        </div>
    </div>
    
    <script>
        let count = 0;
        
        function incrementCounter() {
            count++;
            updateCounter();
        }
        
        function decrementCounter() {
            count--;
            updateCounter();
        }
        
        function resetCounter() {
            count = 0;
            updateCounter();
        }
        
        function updateCounter() {
            const counterElement = document.getElementById('counter');
            counterElement.textContent = count;
            
            // Add animation effect
            counterElement.style.transform = 'scale(1.2)';
            setTimeout(() => {
                counterElement.style.transform = 'scale(1)';
            }, 200);
        }
        
        // Add some interactive effects
        document.addEventListener('DOMContentLoaded', function() {
            const cards = document.querySelectorAll('.feature-card');
            cards.forEach(card => {
                card.addEventListener('mouseenter', function() {
                    this.style.boxShadow = '0 10px 25px rgba(0, 0, 0, 0.15)';
                });
                card.addEventListener('mouseleave', function() {
                    this.style.boxShadow = 'none';
                });
            });
        });
        
        // Coding Slideshow Functions
        function showCodingSlideshow() {
            const slideshow = document.getElementById('codingSlideshow');
            slideshow.style.display = 'flex';
            startSlideshow();
        }
        
        function hideCodingSlideshow() {
            const slideshow = document.getElementById('codingSlideshow');
            slideshow.style.display = 'none';
            resetSlideshow();
        }
        
        function startSlideshow() {
            const slides = document.querySelectorAll('.slide');
            const contactInfo = document.getElementById('contactInfo');
            let currentSlide = 0;
            
            // Hide contact info initially
            contactInfo.style.display = 'none';
            
            function showSlide(index) {
                slides.forEach((slide, i) => {
                    slide.classList.remove('active');
                    if (i === index) {
                        slide.classList.add('active');
                    }
                });
                
                // Show text with animation
                const slideText = document.getElementById(`slideText${index + 1}`);
                slideText.style.display = 'block';
                slideText.classList.add('fade-in');
                
                // Hide text after 4 seconds
                setTimeout(() => {
                    slideText.classList.remove('fade-in');
                    slideText.style.display = 'none';
                }, 4000);
            }
            
            // Show first slide
            showSlide(0);
            
            // Show second slide after 4 seconds
            setTimeout(() => {
                showSlide(1);
            }, 4000);
            
            // Show third slide after 8 seconds
            setTimeout(() => {
                showSlide(2);
            }, 8000);
            
            // Show contact info after 12 seconds
            setTimeout(() => {
                contactInfo.style.display = 'block';
                contactInfo.classList.add('fade-in');
            }, 12000);
        }
        
        function resetSlideshow() {
            const slides = document.querySelectorAll('.slide');
            const contactInfo = document.getElementById('contactInfo');
            const slideTexts = document.querySelectorAll('.slide-text');
            
            slides.forEach(slide => slide.classList.remove('active'));
            slides[0].classList.add('active');
            
            contactInfo.style.display = 'none';
            contactInfo.classList.remove('fade-in');
            
            slideTexts.forEach(text => {
                text.style.display = 'none';
                text.classList.remove('fade-in');
            });
        }
    </script>
</body>
</html>
"""

@app.route('/')
def hello_world():
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return render_template_string(HTML_TEMPLATE, current_time=current_time)

@app.route('/api/hello')
def api_hello():
    return {"message": "Hello, World!", "timestamp": datetime.datetime.now().isoformat()}

# For Vercel deployment
app.debug = True

if __name__ == '__main__':
    print("🚀 Starting Enhanced Hello World App...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("🔗 API endpoint available at: http://localhost:5000/api/hello")
    app.run(debug=True, host='0.0.0.0', port=5000)
