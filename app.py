from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from models import db, SoilReading, Crop
from crop_data import populate_crops
import numpy as np
from datetime import datetime, timedelta

app = Flask(__name__, static_folder='../frontend', template_folder='../frontend')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///farm_advisor.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
CORS(app)

db.init_app(app)

# Create tables and populate crops
with app.app_context():
    db.create_all()
    if Crop.query.count() == 0:
        populate_crops(db)

# ==================== API ENDPOINTS ====================

@app.route('/')
def index():
    """Serve the main dashboard"""
    return render_template('dashboard.html')

@app.route('/api/soil-data', methods=['POST'])
def receive_soil_data():
    """Endpoint for Raspberry Pi Pico W to send data"""
    try:
        data = request.json
        
        # Validate required fields
        required_fields = ['moisture', 'ph', 'nitrogen', 'phosphorus', 'potassium']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing field: {field}'}), 400
        
        reading = SoilReading(
            moisture=data['moisture'],
            ph=data['ph'],
            nitrogen=data['nitrogen'],
            phosphorus=data['phosphorus'],
            potassium=data['potassium'],
            temperature=data.get('temperature', 25.0),
            humidity=data.get('humidity', 60.0)
        )
        
        db.session.add(reading)
        db.session.commit()
        
        return jsonify({
            'status': 'success',
            'message': 'Soil data saved successfully',
            'id': reading.id
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/latest-reading', methods=['GET'])
def get_latest_reading():
    """Get the most recent soil reading"""
    reading = SoilReading.query.order_by(SoilReading.timestamp.desc()).first()
    if reading:
        return jsonify(reading.to_dict())
    return jsonify({'error': 'No data available'}), 404

@app.route('/api/recommend-crops', methods=['GET'])
def recommend_crops():
    """Recommend crops based on latest soil data"""
    latest = SoilReading.query.order_by(SoilReading.timestamp.desc()).first()
    
    if not latest:
        return jsonify({'error': 'No soil data available yet'}), 404
    
    # Find all suitable crops
    suitable_crops = Crop.query.filter(
        Crop.min_moisture <= latest.moisture,
        Crop.max_moisture >= latest.moisture,
        Crop.min_ph <= latest.ph,
        Crop.max_ph >= latest.ph,
        Crop.min_nitrogen <= latest.nitrogen,
        Crop.max_nitrogen >= latest.nitrogen,
        Crop.min_phosphorus <= latest.phosphorus,
        Crop.max_phosphorus >= latest.phosphorus,
        Crop.min_potassium <= latest.potassium,
        Crop.max_potassium >= latest.potassium
    ).all()
    
    # Sort by expected return (custom sorting based on value)
    def get_return_value(crop):
        # Extract numeric value from expected_return string
        import re
        numbers = re.findall(r'[\d,]+', crop.expected_return)
        if numbers:
            return int(numbers[0].replace(',', ''))
        return 0
    
    suitable_crops.sort(key=get_return_value, reverse=True)
    
    return jsonify({
        'soil_data': latest.to_dict(),
        'recommended_crops': [crop.to_dict() for crop in suitable_crops[:5]],  # Top 5
        'total_suitable': len(suitable_crops)
    })

@app.route('/api/crops/all', methods=['GET'])
def get_all_crops():
    """Get all crops in database"""
    crops = Crop.query.all()
    return jsonify([crop.to_dict() for crop in crops])

@app.route('/api/soil-history', methods=['GET'])
def get_soil_history():
    """Get historical soil data for charts"""
    limit = request.args.get('limit', 30, type=int)
    readings = SoilReading.query.order_by(SoilReading.timestamp.desc()).limit(limit).all()
    
    # Return in chronological order
    return jsonify([reading.to_dict() for reading in reversed(readings)])

@app.route('/api/health-check', methods=['GET'])
def health_check():
    """Simple health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'crops_count': Crop.query.count(),
        'readings_count': SoilReading.query.count()
    })

# ==================== ADVANCED FEATURES ====================

@app.route('/api/trend-analysis', methods=['GET'])
def trend_analysis():
    """Analyze soil parameter trends over time"""
    days = request.args.get('days', 7, type=int)
    start_date = datetime.now() - timedelta(days=days)
    
    readings = SoilReading.query.filter(
        SoilReading.timestamp >= start_date
    ).order_by(SoilReading.timestamp).all()
    
    if not readings:
        return jsonify({'error': 'Insufficient data'}), 404
    
    # Calculate trends
    def calculate_trend(values):
        if len(values) < 2:
            return 'stable'
        x = np.arange(len(values))
        slope = np.polyfit(x, values, 1)[0]
        if slope > 0.5:
            return 'increasing'
        elif slope < -0.5:
            return 'decreasing'
        return 'stable'
    
    moisture_values = [r.moisture for r in readings]
    ph_values = [r.ph for r in readings]
    
    return jsonify({
        'moisture_trend': calculate_trend(moisture_values),
        'ph_trend': calculate_trend(ph_values),
        'data_points': len(readings),
        'period_days': days
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)