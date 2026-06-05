from models import Crop

# Comprehensive crop database with high-return options
CROPS_DATA = [
    {
        'name': 'Sugarcane',
        'scientific_name': 'Saccharum officinarum',
        'min_moisture': 60, 'max_moisture': 85,
        'min_ph': 6.0, 'max_ph': 7.5,
        'min_nitrogen': 40, 'max_nitrogen': 60,
        'min_phosphorus': 20, 'max_phosphorus': 40,
        'min_potassium': 30, 'max_potassium': 50,
        'expected_yield': '80-100 tons/acre',
        'market_price': '₹3,500-4,000/ton',
        'expected_return': '₹280,000-400,000/acre',
        'growing_period': 365,
        'difficulty': 'Medium'
    },
    {
        'name': 'Basmati Rice',
        'scientific_name': 'Oryza sativa',
        'min_moisture': 70, 'max_moisture': 90,
        'min_ph': 5.5, 'max_ph': 6.5,
        'min_nitrogen': 50, 'max_nitrogen': 70,
        'min_phosphorus': 10, 'max_phosphorus': 20,
        'min_potassium': 30, 'max_potassium': 50,
        'expected_yield': '3-4 tons/acre',
        'market_price': '₹60,000-75,000/ton',
        'expected_return': '₹180,000-300,000/acre',
        'growing_period': 150,
        'difficulty': 'Hard'
    },
    {
        'name': 'Tomato (Hybrid)',
        'scientific_name': 'Solanum lycopersicum',
        'min_moisture': 70, 'max_moisture': 85,
        'min_ph': 6.0, 'max_ph': 6.8,
        'min_nitrogen': 30, 'max_nitrogen': 50,
        'min_phosphorus': 15, 'max_phosphorus': 25,
        'min_potassium': 30, 'max_potassium': 50,
        'expected_yield': '25-30 tons/acre',
        'market_price': '₹8,000-12,000/ton',
        'expected_return': '₹200,000-360,000/acre',
        'growing_period': 90,
        'difficulty': 'Medium'
    },
    {
        'name': 'Turmeric',
        'scientific_name': 'Curcuma longa',
        'min_moisture': 60, 'max_moisture': 75,
        'min_ph': 5.5, 'max_ph': 7.0,
        'min_nitrogen': 30, 'max_nitrogen': 50,
        'min_phosphorus': 20, 'max_phosphorus': 40,
        'min_potassium': 30, 'max_potassium': 50,
        'expected_yield': '5-6 tons/acre',
        'market_price': '₹60,000-80,000/ton',
        'expected_return': '₹300,000-480,000/acre',
        'growing_period': 240,
        'difficulty': 'Hard'
    },
    {
        'name': 'Cotton (Bt)',
        'scientific_name': 'Gossypium hirsutum',
        'min_moisture': 55, 'max_moisture': 70,
        'min_ph': 6.0, 'max_ph': 7.5,
        'min_nitrogen': 40, 'max_nitrogen': 60,
        'min_phosphorus': 15, 'max_phosphorus': 25,
        'min_potassium': 30, 'max_potassium': 50,
        'expected_yield': '8-10 quintals/acre',
        'market_price': '₹55,000-65,000/quintal',
        'expected_return': '₹440,000-650,000/acre',
        'growing_period': 180,
        'difficulty': 'Medium'
    },
    {
        'name': 'Chili (Red)',
        'scientific_name': 'Capsicum annuum',
        'min_moisture': 60, 'max_moisture': 75,
        'min_ph': 6.0, 'max_ph': 7.0,
        'min_nitrogen': 30, 'max_nitrogen': 50,
        'min_phosphorus': 20, 'max_phosphorus': 30,
        'min_potassium': 30, 'max_potassium': 50,
        'expected_yield': '10-12 tons/acre',
        'market_price': '₹20,000-25,000/ton',
        'expected_return': '₹200,000-300,000/acre',
        'growing_period': 120,
        'difficulty': 'Medium'
    },
    {
        'name': 'Onion',
        'scientific_name': 'Allium cepa',
        'min_moisture': 60, 'max_moisture': 70,
        'min_ph': 6.0, 'max_ph': 7.0,
        'min_nitrogen': 30, 'max_nitrogen': 40,
        'min_phosphorus': 20, 'max_phosphorus': 30,
        'min_potassium': 30, 'max_potassium': 40,
        'expected_yield': '15-20 tons/acre',
        'market_price': '₹8,000-12,000/ton',
        'expected_return': '₹120,000-240,000/acre',
        'growing_period': 120,
        'difficulty': 'Easy'
    },
    {
        'name': 'Garlic',
        'scientific_name': 'Allium sativum',
        'min_moisture': 55, 'max_moisture': 70,
        'min_ph': 6.0, 'max_ph': 7.0,
        'min_nitrogen': 30, 'max_nitrogen': 40,
        'min_phosphorus': 20, 'max_phosphorus': 30,
        'min_potassium': 30, 'max_potassium': 40,
        'expected_yield': '6-8 tons/acre',
        'market_price': '₹25,000-35,000/ton',
        'expected_return': '₹150,000-280,000/acre',
        'growing_period': 150,
        'difficulty': 'Easy'
    },
    {
        'name': 'Strawberry',
        'scientific_name': 'Fragaria x ananassa',
        'min_moisture': 65, 'max_moisture': 80,
        'min_ph': 5.5, 'max_ph': 6.5,
        'min_nitrogen': 30, 'max_nitrogen': 50,
        'min_phosphorus': 20, 'max_phosphorus': 40,
        'min_potassium': 30, 'max_potassium': 60,
        'expected_yield': '8-10 tons/acre',
        'market_price': '₹80,000-100,000/ton',
        'expected_return': '₹640,000-1,000,000/acre',
        'growing_period': 90,
        'difficulty': 'Hard'
    },
    {
        'name': 'Tea',
        'scientific_name': 'Camellia sinensis',
        'min_moisture': 70, 'max_moisture': 85,
        'min_ph': 4.5, 'max_ph': 5.5,
        'min_nitrogen': 40, 'max_nitrogen': 60,
        'min_phosphorus': 20, 'max_phosphorus': 40,
        'min_potassium': 30, 'max_potassium': 50,
        'expected_yield': '2-3 tons/acre',
        'market_price': '₹150,000-200,000/ton',
        'expected_return': '₹300,000-600,000/acre',
        'growing_period': 365,
        'difficulty': 'Hard'
    }
]

def populate_crops(db):
    for crop_data in CROPS_DATA:
        crop = Crop(**crop_data)
        db.session.add(crop)
    db.session.commit()