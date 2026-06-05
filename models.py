from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class SoilReading(db.Model):
    __tablename__ = 'soil_readings'
    
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    moisture = db.Column(db.Float)  # percentage
    ph = db.Column(db.Float)
    nitrogen = db.Column(db.Float)  # ppm
    phosphorus = db.Column(db.Float)  # ppm
    potassium = db.Column(db.Float)  # ppm
    temperature = db.Column(db.Float)  # celsius
    humidity = db.Column(db.Float)  # percentage
    
    def to_dict(self):
        return {
            'id': self.id,
            'timestamp': self.timestamp.isoformat(),
            'moisture': self.moisture,
            'ph': self.ph,
            'nitrogen': self.nitrogen,
            'phosphorus': self.phosphorus,
            'potassium': self.potassium,
            'temperature': self.temperature,
            'humidity': self.humidity
        }

class Crop(db.Model):
    __tablename__ = 'crops'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    scientific_name = db.Column(db.String(100))
    
    # Optimal ranges
    min_moisture = db.Column(db.Float)
    max_moisture = db.Column(db.Float)
    min_ph = db.Column(db.Float)
    max_ph = db.Column(db.Float)
    min_nitrogen = db.Column(db.Float)
    max_nitrogen = db.Column(db.Float)
    min_phosphorus = db.Column(db.Float)
    max_phosphorus = db.Column(db.Float)
    min_potassium = db.Column(db.Float)
    max_potassium = db.Column(db.Float)
    
    # Economic data
    expected_yield = db.Column(db.String(100))  # tons per acre
    market_price = db.Column(db.String(100))  # per ton
    expected_return = db.Column(db.String(100))  # profit per acre
    growing_period = db.Column(db.Integer)  # days
    difficulty = db.Column(db.String(50))  # Easy/Medium/Hard
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'scientific_name': self.scientific_name,
            'expected_return': self.expected_return,
            'expected_yield': self.expected_yield,
            'growing_period': self.growing_period,
            'difficulty': self.difficulty
        }