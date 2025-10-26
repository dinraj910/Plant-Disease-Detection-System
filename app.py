"""
Plant Disease Detection Web Application
Flask-based web app for detecting plant diseases using deep learning
"""

from flask import Flask, render_template, request
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.efficientnet import preprocess_input
import numpy as np
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

print("\n" + "="*70)
print("🌿 PLANT DISEASE DETECTION SYSTEM")
print("="*70)

# Load model
model = None
try:
    model = load_model('models/plant_disease_model.keras')
    print("✅ Successfully loaded: plant_disease_model.keras")
    print(f"✅ Model ready for predictions")
except FileNotFoundError:
    print("❌ MODEL FILE NOT FOUND")
    print("\n📝 INSTRUCTIONS:")
    print("   1. Open 'Plant_Disease_Training_Professional.ipynb' in Google Colab")
    print("   2. Run all cells to train the model (2-3 hours)")
    print("   3. Download 'plant_disease_model.keras'")
    print("   4. Place it in this directory")
    print("   5. Run this app again")
    print("="*70 + "\n")
    raise RuntimeError("Cannot start app without model file")
except Exception as e:
    error_msg = str(e)
    print(f"❌ Error loading model: {error_msg[:150]}")
    
    if "225, 225, 1" in error_msg or "expected axis -1" in error_msg:
        print("\n" + "="*70)
        print("🚨 CORRUPTED KERAS CACHE DETECTED!")
        print("="*70)
        print("\n📝 YOUR MODEL WAS TRAINED WITH CORRUPTED IMAGENET WEIGHTS")
        print("\n✅ SOLUTION:")
        print("   1. Run: python fix_keras_cache.py  (already done!)")
        print("   2. Go to Google Colab")
        print("   3. Open Plant_Disease_Training_Professional.ipynb")
        print("   4. Runtime → Restart runtime")
        print("   5. Run all cells again")
        print("   6. Download the NEW plant_disease_model.keras")
        print("   7. Replace the model file and run this app again")
        print("\n💡 The corrupted cache has been cleaned.")
        print("   Next training will download fresh ImageNet weights!")
    else:
        print("\n📝 The model file may be corrupted. Please retrain using:")
        print("   Plant_Disease_Training_Professional.ipynb")
    
    print("="*70 + "\n")
    raise RuntimeError("Cannot start app with corrupted model")

print("="*70 + "\n")

# Class labels (must match your training order)
class_labels = [
    'Pepper__bell___Bacterial_spot', 'Pepper__bell___healthy',
    'Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy',
    'Tomato_Bacterial_spot', 'Tomato_Early_blight', 'Tomato_Late_blight',
    'Tomato_Leaf_Mold', 'Tomato_Septoria_leaf_spot',
    'Tomato_Spider_mites_Two_spotted_spider_mite', 'Tomato__Target_Spot',
    'Tomato__Tomato_YellowLeaf__Curl_Virus', 'Tomato__Tomato_mosaic_virus',
    'Tomato_healthy'
]

def predict_disease(img_path):
    """
    Predict plant disease from image
    
    Args:
        img_path: Path to the image file
        
    Returns:
        tuple: (disease_name, confidence_percentage)
    """
    # Load image with correct preprocessing
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    
    # Expand dimensions and apply EfficientNet preprocessing
    img_array = np.expand_dims(img_array, axis=0)
    img_array = preprocess_input(img_array)
    
    # Make prediction
    predictions = model.predict(img_array, verbose=0)
    index = np.argmax(predictions)
    confidence = np.max(predictions)
    
    return class_labels[index], confidence * 100

@app.route('/')
def home():
    """Render home page"""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Handle image upload and prediction"""
    # Validate file upload
    if 'file' not in request.files:
        return render_template('index.html', error="No file uploaded!")
    
    file = request.files['file']
    
    if file.filename == '':
        return render_template('index.html', error="No image selected!")
    
    # Save uploaded file
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)
    
    try:
        # Predict disease
        label, confidence = predict_disease(filepath)
        
        # Format label for display
        display_label = label.replace('_', ' ').replace('  ', ' - ')
        
        return render_template(
            'result.html',
            image=file.filename,
            label=display_label,
            confidence=confidence
        )
    except Exception as e:
        return render_template('index.html', error=f"Prediction error: {str(e)}")

if __name__ == "__main__":
    print("🚀 Starting Flask server...")
    print("📱 Open http://127.0.0.1:5000 in your browser")
    print("="*70 + "\n")
    app.run(debug=True, host='0.0.0.0', port=5000)
