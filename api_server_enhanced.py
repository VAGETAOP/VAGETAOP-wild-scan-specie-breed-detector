"""
Enhanced Animal Detection API Server
Supports both Species and Breed Detection with Two-Stage Pipeline

Usage:
    python api_server_enhanced.py

Endpoints:
    GET  /                    - API information
    GET  /health              - Health check
    POST /detect              - Detect species only (original endpoint)
    POST /detect_breed        - Detect species and breeds (NEW)
    POST /detect_base64       - Detect species from base64 image
"""

import os
import sys
from pathlib import Path
from flask import Flask, request, jsonify
from flask_cors import CORS
import cv2
import numpy as np
import base64
from typing import Dict, List, Tuple, Optional

# Add project root to path for imports
PROJECT_ROOT = Path(__file__).parent.absolute()
sys.path.insert(0, str(PROJECT_ROOT))

# Import breed information
from breed_info import get_breed_info

app = Flask(__name__)
CORS(app)  # Enable CORS for Flutter app

# ============================================================================
# Configuration
# ============================================================================

# Model paths (relative to project root)
MODEL_PATHS = {
    'species': 'assets/classification/detect/train/weights/best.pt',
    'cattle_breed': 'assets/cattle/detect/train2/weights/best.pt',
    'horse_breed': 'assets/horse/detect/train/weights/best.pt',
    'hen_breed': 'assets/Hen/detect/train2/weights/best.pt',
}

# Label file paths
LABEL_PATHS = {
    'cattle': 'assets/labels/cattle_breeds.txt',
    'horse': 'assets/labels/horse_breeds.txt',
    'hen': 'assets/labels/hen_breeds.txt',
}

# Detection confidence threshold
CONFIDENCE_THRESHOLD = 0.30

# ============================================================================
# Global Model Instances
# ============================================================================

species_model = None
breed_models = {
    'cattle': None,
    'horse': None,
    'hen': None
}

species_class_names = []
breed_labels = {
    'cattle': [],
    'horse': [],
    'hen': []
}

# ============================================================================
# Helper Functions
# ============================================================================

def get_absolute_path(relative_path: str) -> Path:
    """Convert relative path to absolute path from project root."""
    return PROJECT_ROOT / relative_path


def load_label_file(label_path: str) -> List[str]:
    """Load breed labels from text file."""
    abs_path = get_absolute_path(label_path)
    if not abs_path.exists():
        print(f"Warning: Label file not found: {abs_path}")
        return []
    
    with open(abs_path, 'r', encoding='utf-8') as f:
        labels = [line.strip() for line in f if line.strip()]
    return labels


def initialize_models():
    """Initialize all detection models."""
    global species_model, breed_models, species_class_names, breed_labels
    
    try:
        from ultralytics import YOLO
        
        # Load species model
        species_path = get_absolute_path(MODEL_PATHS['species'])
        if species_path.exists():
            print(f"Loading species model from: {species_path}")
            species_model = YOLO(str(species_path))
            species_class_names = list(species_model.names.values())
            print(f"Species model loaded. Classes: {species_class_names}")
        else:
            print(f"Warning: Species model not found at {species_path}")
        
        # Load breed models
        breed_model_map = {
            'cattle': MODEL_PATHS['cattle_breed'],
            'horse': MODEL_PATHS['horse_breed'],
            'hen': MODEL_PATHS['hen_breed'],
        }
        
        for breed_type, model_path in breed_model_map.items():
            abs_path = get_absolute_path(model_path)
            if abs_path.exists():
                print(f"Loading {breed_type} breed model from: {abs_path}")
                breed_models[breed_type] = YOLO(str(abs_path))
                breed_labels[breed_type] = load_label_file(LABEL_PATHS[breed_type])
                print(f"{breed_type.capitalize()} breed model loaded. Breeds: {breed_labels[breed_type]}")
            else:
                print(f"Warning: {breed_type} breed model not found at {abs_path}")
        
        print("✅ All models initialized successfully!")
        
    except ImportError:
        print("❌ Error: ultralytics not installed. Run: pip install ultralytics")
        raise
    except Exception as e:
        print(f"❌ Error initializing models: {e}")
        raise


def detect_species(image: np.ndarray) -> List[Dict]:
    """
    Stage 1: Detect animal species in image.
    
    Returns list of detections with:
    - class_name: species name (e.g., 'horse', 'cattle', 'hen')
    - confidence: detection confidence (0-1)
    - bbox: bounding box [x1, y1, x2, y2]
    """
    if species_model is None:
        raise Exception("Species model not loaded")
    
    detections = []
    results = species_model(image, stream=True)
    
    for r in results:
        boxes = r.boxes
        for box in boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])
            name = species_class_names[cls] if cls < len(species_class_names) else "Unknown"
            
            if conf > CONFIDENCE_THRESHOLD:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                detections.append({
                    'class_name': name.lower(),
                    'confidence': round(conf, 3),
                    'bbox': [x1, y1, x2, y2]
                })
    
    return detections


def detect_breed(image: np.ndarray, species: str, bbox: List[int]) -> Optional[Dict]:
    """
    Detect breed for a specific animal within its bounding box.
    
    Args:
        image: Full image
        species: Species name (e.g., 'horse', 'cattle', 'hen')
        bbox: Bounding box [x1, y1, x2, y2]
    
    Returns:
        Dict with 'breed' and 'confidence' or None if no breed detected
    """
    print(f"DEBUG: Detecting breed for species: {species}, bbox: {bbox}")
    
    # Map species to breed model type
    species_map = {
        'horse': 'horse',
        'horses': 'horse',
        'cattle': 'cattle',
        'cow': 'cattle',
        'cows': 'cattle',
        'chicken': 'hen',
        'hen': 'hen',
        'hens': 'hen',
        'rooster': 'hen'
    }
    
    breed_type = species_map.get(species.lower())
    if not breed_type:
        print(f"DEBUG: No breed model for species: {species}")
        return None
    
    model = breed_models.get(breed_type)
    if model is None:
        print(f"DEBUG: Breed model not loaded for: {breed_type}")
        return None
    
    print(f"DEBUG: Using breed model for: {breed_type}")
    
    # Extract region of interest
    x1, y1, x2, y2 = bbox
    # Add padding
    padding = 20
    x1 = max(0, x1 - padding)
    y1 = max(0, y1 - padding)
    x2 = min(image.shape[1], x2 + padding)
    y2 = min(image.shape[0], y2 + padding)
    
    roi = image[y1:y2, x1:x2]
    if roi.size == 0:
        print(f"DEBUG: Empty ROI")
        return None
    
    print(f"DEBUG: ROI shape: {roi.shape}")
    
    # Run breed detection on ROI
    results = model(roi, stream=True)
    
    best_breed = None
    best_conf = 0.0
    
    for r in results:
        boxes = r.boxes
        print(f"DEBUG: Found {len(boxes)} boxes in breed detection")
        for box in boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])
            
            print(f"DEBUG: Breed class: {cls}, conf: {conf}")
            
            if conf > best_conf and conf > CONFIDENCE_THRESHOLD:
                if cls < len(breed_labels[breed_type]):
                    best_breed = breed_labels[breed_type][cls]
                    best_conf = conf
                    print(f"DEBUG: New best breed: {best_breed}, conf: {best_conf}")
    
    if best_breed:
        print(f"DEBUG: Final breed result: {best_breed} ({best_conf})")
        return {
            'breed': best_breed,
            'confidence': round(best_conf, 3)
        }
    
    print(f"DEBUG: No breed detected above threshold")
    return None


def detect_species_and_breeds(image: np.ndarray) -> Dict:
    """
    Two-stage detection: Species first, then breeds for each detected animal.
    
    Returns comprehensive detection results with breed information.
    """
    # Stage 1: Detect species
    species_detections = detect_species(image)
    
    results = {
        'species_detections': [],
        'total_animals': len(species_detections),
        'summary': {}
    }
    
    # Stage 2: Detect breeds for each animal
    for detection in species_detections:
        species_name = detection['class_name']
        breed_result = detect_breed(image, species_name, detection['bbox'])
        
        # Get breed information if breed is detected
        breed_info = {}
        if breed_result:
            breed_info = get_breed_info(species_name, breed_result['breed'])
        
        result_item = {
            'species': species_name,
            'species_confidence': detection['confidence'],
            'bbox': detection['bbox'],
            'breed': breed_result['breed'] if breed_result else None,
            'breed_confidence': breed_result['confidence'] if breed_result else None,
            'breed_info': breed_info if breed_result else {}
        }
        
        results['species_detections'].append(result_item)
        
        # Update summary counts
        if species_name not in results['summary']:
            results['summary'][species_name] = {
                'count': 0,
                'breeds': {}
            }
        
        results['summary'][species_name]['count'] += 1
        
        if breed_result:
            breed_name = breed_result['breed']
            if breed_name not in results['summary'][species_name]['breeds']:
                results['summary'][species_name]['breeds'][breed_name] = {
                    'count': 0,
                    'info': breed_info
                }
            results['summary'][species_name]['breeds'][breed_name]['count'] += 1
    
    return results


# ============================================================================
# API Routes
# ============================================================================

@app.route('/')
def home():
    """API information endpoint"""
    return jsonify({
        'status': 'running',
        'message': 'Enhanced Animal Detection API - Species & Breed Detection',
        'version': '2.0.0',
        'endpoints': {
            'GET /health': 'Health check',
            'POST /detect': 'Detect species only (original)',
            'POST /detect_breed': 'Detect species and breeds (NEW)',
            'POST /detect_base64': 'Detect species from base64 image',
        },
        'models_loaded': {
            'species': species_model is not None,
            'cattle_breed': breed_models['cattle'] is not None,
            'horse_breed': breed_models['horse'] is not None,
            'hen_breed': breed_models['hen'] is not None,
        }
    })


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'models_loaded': species_model is not None
    })


@app.route('/detect', methods=['POST'])
def detect_animals():
    """
    Original endpoint: Detect species only (backward compatible)
    """
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image file provided'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No image selected'}), 400
        
        # Read image
        file_bytes = file.read()
        nparr = np.frombuffer(file_bytes, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if image is None:
            return jsonify({'error': 'Could not decode image'}), 400
        
        # Detect species
        detections = detect_species(image)
        
        # Count by type (for backward compatibility)
        counts = {'horses': 0, 'cattle': 0, 'hens': 0}
        for det in detections:
            name = det['class_name']
            if name in ['horse', 'horses']:
                counts['horses'] += 1
            elif name in ['cow', 'cattle', 'bull', 'ox']:
                counts['cattle'] += 1
            elif name in ['chicken', 'hen', 'hens', 'rooster']:
                counts['hens'] += 1
        
        # Create regions format (for backward compatibility)
        regions = {'horses': [], 'cattle': [], 'hens': []}
        for det in detections:
            x1, y1, x2, y2 = det['bbox']
            w, h = x2 - x1, y2 - y1
            name = det['class_name']
            if name in ['horse', 'horses']:
                regions['horses'].append([x1, y1, w, h])
            elif name in ['cow', 'cattle', 'bull', 'ox']:
                regions['cattle'].append([x1, y1, w, h])
            elif name in ['chicken', 'hen', 'hens', 'rooster']:
                regions['hens'].append([x1, y1, w, h])
        
        return jsonify({
            'success': True,
            'detections': {
                'horses': counts['horses'],
                'cattle': counts['cattle'],
                'hens': counts['hens'],
                'total': sum(counts.values())
            },
            'regions': regions
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/detect_breed', methods=['POST'])
def detect_species_and_breed():
    """
    NEW endpoint: Two-stage detection (species + breeds)
    """
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image file provided'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No image selected'}), 400
        
        # Read image
        file_bytes = file.read()
        nparr = np.frombuffer(file_bytes, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if image is None:
            return jsonify({'error': 'Could not decode image'}), 400
        
        # Run two-stage detection
        results = detect_species_and_breeds(image)
        
        return jsonify({
            'success': True,
            **results
        })
        
    except Exception as e:
        import traceback
        return jsonify({
            'error': str(e),
            'traceback': traceback.format_exc()
        }), 500


@app.route('/detect_base64', methods=['POST'])
def detect_animals_base64():
    """Detect species from base64 encoded image (original endpoint)"""
    try:
        data = request.get_json()
        if 'image' not in data:
            return jsonify({'error': 'No image data provided'}), 400
        
        # Decode base64 image
        image_data = data['image']
        if ',' in image_data:
            image_data = image_data.split(',')[1]  # Remove data:image/jpeg;base64, prefix
        
        image_bytes = base64.b64decode(image_data)
        nparr = np.frombuffer(image_bytes, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if image is None:
            return jsonify({'error': 'Could not decode image'}), 400
        
        # Detect species
        detections = detect_species(image)
        
        # Count by type
        counts = {'horses': 0, 'cattle': 0, 'hens': 0}
        for det in detections:
            name = det['class_name']
            if name in ['horse', 'horses']:
                counts['horses'] += 1
            elif name in ['cow', 'cattle', 'bull', 'ox']:
                counts['cattle'] += 1
            elif name in ['chicken', 'hen', 'hens', 'rooster']:
                counts['hens'] += 1
        
        return jsonify({
            'success': True,
            'detections': {
                'horses': counts['horses'],
                'cattle': counts['cattle'],
                'hens': counts['hens'],
                'total': sum(counts.values())
            }
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================================================
# Main
# ============================================================================

if __name__ == '__main__':
    try:
        print("=" * 60)
        print("Enhanced Animal Detection API Server")
        print("Species & Breed Detection")
        print("=" * 60)
        print(f"Project Root: {PROJECT_ROOT}")
        print()
        
        # Initialize models
        print("Initializing models...")
        initialize_models()
        print()
        
        print("=" * 60)
        print("API Server Starting...")
        print("=" * 60)
        
        print("Available endpoints:")
        print("  GET  /              - API information")
        print("  GET  /health        - Health check")
        print("  POST /detect        - Detect species only (original)")
        print("  POST /detect_breed  - Detect species AND breeds (NEW)")
        print("  POST /detect_base64 - Detect species from base64")
        print()
        
        # Use Render's port
        port = int(os.environ.get('PORT', 5000))
        print(f"Server running on http://localhost:{port}")
        print("Press CTRL+C to stop\n")
        
        app.run(host='0.0.0.0', port=port, debug=False)
        
    except Exception as e:
        print(f"\n❌ Failed to start server: {e}")
        import traceback
        traceback.print_exc()

