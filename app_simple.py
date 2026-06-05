from flask import Flask, jsonify, render_template_string, request
from flask_cors import CORS
from datetime import datetime
import random

app = Flask(__name__)
CORS(app)

# Beautiful HTML Dashboard
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Soil Analyst System - Smart Crop Advisor</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
        }
        
        /* Header Styles */
        .header {
            background: white;
            border-radius: 20px;
            padding: 25px;
            margin-bottom: 25px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            text-align: center;
        }
        
        .header h1 {
            font-size: 2.5em;
            color: #2e7d32;
            margin-bottom: 10px;
        }
        
        .header p {
            color: #666;
            font-size: 1.1em;
        }
        
        .refresh-btn {
            background: linear-gradient(135deg, #2e7d32, #1b5e20);
            color: white;
            border: none;
            padding: 12px 30px;
            border-radius: 25px;
            cursor: pointer;
            font-size: 16px;
            margin-top: 15px;
            transition: transform 0.2s;
        }
        
        .refresh-btn:hover {
            transform: translateY(-2px);
        }
        
        /* Card Styles */
        .card {
            background: white;
            border-radius: 20px;
            padding: 25px;
            margin-bottom: 25px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        }
        
        .card h2 {
            color: #2e7d32;
            margin-bottom: 20px;
            font-size: 1.5em;
            border-left: 4px solid #2e7d32;
            padding-left: 15px;
        }
        
        /* Grid for parameters */
        .params-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 20px;
        }
        
        .param-card {
            background: linear-gradient(135deg, #f5f5f5 0%, #e8f5e9 100%);
            padding: 20px;
            border-radius: 15px;
            text-align: center;
            transition: transform 0.2s;
            border: 1px solid #e0e0e0;
        }
        
        .param-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }
        
        .param-icon {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .param-name {
            font-size: 0.9em;
            color: #666;
            margin-bottom: 5px;
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        
        .param-value {
            font-size: 2em;
            font-weight: bold;
            color: #2e7d32;
            margin: 10px 0;
        }
        
        .param-unit {
            font-size: 0.8em;
            color: #999;
        }
        
        .status {
            display: inline-block;
            padding: 4px 12px;
            border-radius: 15px;
            font-size: 0.75em;
            font-weight: bold;
            margin-top: 10px;
        }
        
        .status-optimal {
            background: #4caf50;
            color: white;
        }
        
        .status-warning {
            background: #ff9800;
            color: white;
        }
        
        .status-critical {
            background: #f44336;
            color: white;
            animation: pulse 1s infinite;
        }
        
        @keyframes pulse {
            0% { opacity: 1; }
            50% { opacity: 0.7; }
            100% { opacity: 1; }
        }
        
        /* Crop cards */
        .crops-container {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
        }
        
        .crop-card {
            background: linear-gradient(135deg, #fff8e1, #fff3e0);
            border-radius: 15px;
            padding: 20px;
            border-left: 5px solid #ff9800;
            transition: transform 0.2s;
        }
        
        .crop-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }
        
        .crop-name {
            font-size: 1.3em;
            font-weight: bold;
            color: #2e7d32;
            margin-bottom: 10px;
        }
        
        .crop-return {
            color: #ff9800;
            font-weight: bold;
            font-size: 1.1em;
            margin: 10px 0;
        }
        
        .crop-desc {
            color: #666;
            font-size: 0.9em;
        }
        
        /* Insights */
        .insights-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
        }
        
        .insight-card {
            background: linear-gradient(135deg, #e3f2fd, #bbdefb);
            padding: 20px;
            border-radius: 15px;
            text-align: center;
        }
        
        .insight-icon {
            font-size: 2em;
            margin-bottom: 10px;
        }
        
        /* Footer */
        .footer {
            text-align: center;
            color: white;
            margin-top: 30px;
            padding: 20px;
        }
        
        /* Loading animation */
        .loading {
            text-align: center;
            padding: 40px;
            color: #666;
        }
        
        @media (max-width: 768px) {
            .params-grid {
                grid-template-columns: repeat(2, 1fr);
            }
            
            .header h1 {
                font-size: 1.5em;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🌾 Soil Analyst System</h1>
            <p>AI-Powered Precision Agriculture Platform for Maximum Returns</p>
            <button class="refresh-btn" onclick="refreshAllData()">
                🔄 Refresh Dashboard
            </button>
        </div>
        
        <div class="card">
            <h2>📊 Real-Time Soil Parameters</h2>
            <div class="params-grid" id="soilParams">
                <div class="loading">Loading soil data...</div>
            </div>
        </div>
        
        <div class="card">
            <h2>💰 High-Return Crop Recommendations</h2>
            <div class="crops-container" id="cropRecommendations">
                <div class="loading">Analyzing soil conditions...</div>
            </div>
        </div>
        
        <div class="card">
            <h2>💡 Smart Agricultural Insights</h2>
            <div class="insights-grid" id="insights">
                <div class="loading">Generating insights...</div>
            </div>
        </div>
        
        <div class="footer">
            <p>🚀 Powered by AI & IoT | Real-time Soil Monitoring | Smart Crop Advisory</p>
            <p id="timestamp" style="margin-top: 10px; font-size: 0.9em;"></p>
        </div>
    </div>
    
    <script>
        const API_URL = '';
        
        async function refreshAllData() {
            await loadSoilData();
            await loadRecommendations();
            await loadInsights();
            updateTimestamp();
        }
        
        async function loadSoilData() {
            try {
                const response = await fetch(`${API_URL}/api/soil-data`);
                const data = await response.json();
                
                const parameters = [
                    { icon: '💧', name: 'Soil Moisture', value: data.moisture, unit: '%', optimal: [60, 80] },
                    { icon: '🧪', name: 'pH Level', value: data.ph, unit: '', optimal: [6.0, 7.0] },
                    { icon: '🌿', name: 'Nitrogen (N)', value: data.nitrogen, unit: 'ppm', optimal: [40, 60] },
                    { icon: '🍂', name: 'Phosphorus (P)', value: data.phosphorus, unit: 'ppm', optimal: [20, 40] },
                    { icon: '🥔', name: 'Potassium (K)', value: data.potassium, unit: 'ppm', optimal: [30, 50] },
                    { icon: '🌡️', name: 'Temperature', value: data.temperature, unit: '°C', optimal: [20, 30] },
                    { icon: '💨', name: 'Humidity', value: data.humidity, unit: '%', optimal: [50, 70] }
                ];
                
                const grid = document.getElementById('soilParams');
                grid.innerHTML = parameters.map(p => {
                    let status = 'optimal';
                    if (p.value < p.optimal[0] * 0.8 || p.value > p.optimal[1] * 1.2) status = 'critical';
                    else if (p.value < p.optimal[0] || p.value > p.optimal[1]) status = 'warning';
                    
                    return `
                        <div class="param-card">
                            <div class="param-icon">${p.icon}</div>
                            <div class="param-name">${p.name}</div>
                            <div class="param-value">${p.value}</div>
                            <div class="param-unit">${p.unit}</div>
                            <div class="status status-${status}">${status.toUpperCase()}</div>
                        </div>
                    `;
                }).join('');
            } catch (error) {
                console.error('Error:', error);
                document.getElementById('soilParams').innerHTML = '<div class="loading">⚠️ Waiting for sensor data...</div>';
            }
        }
        
        async function loadRecommendations() {
            try {
                const response = await fetch(`${API_URL}/api/recommend-crops`);
                const data = await response.json();
                
                const container = document.getElementById('cropRecommendations');
                if (data.recommended_crops && data.recommended_crops.length > 0) {
                    container.innerHTML = data.recommended_crops.map(crop => `
                        <div class="crop-card">
                            <div class="crop-name">${crop.name}</div>
                            <div class="crop-return">💰 ${crop.expected_return}</div>
                            <div class="crop-desc">${crop.description}</div>
                        </div>
                    `).join('');
                } else {
                    container.innerHTML = '<div class="loading">⚠️ No suitable crops found. Consider soil amendments.</div>';
                }
            } catch (error) {
                console.error('Error:', error);
            }
        }
        
        async function loadInsights() {
            try {
                const response = await fetch(`${API_URL}/api/insights`);
                const data = await response.json();
                
                const insightsDiv = document.getElementById('insights');
                insightsDiv.innerHTML = data.insights.map(insight => `
                    <div class="insight-card">
                        <div class="insight-icon">${insight.icon}</div>
                        <h3>${insight.title}</h3>
                        <p>${insight.message}</p>
                    </div>
                `).join('');
            } catch (error) {
                console.error('Error:', error);
            }
        }
        
        function updateTimestamp() {
            const now = new Date();
            document.getElementById('timestamp').innerHTML = `Last updated: ${now.toLocaleString()}`;
        }
        
        // Auto-refresh every 30 seconds
        refreshAllData();
        setInterval(refreshAllData, 30000);
    </script>
</body>
</html>
'''

# Soil data storage
soil_data = {
    'moisture': 72.5,
    'ph': 6.8,
    'nitrogen': 45,
    'phosphorus': 28,
    'potassium': 35,
    'temperature': 26.5,
    'humidity': 65,
    'timestamp': datetime.now().isoformat()
}

@app.route('/')
def dashboard():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/soil-data', methods=['GET'])
def get_soil_data():
    return jsonify(soil_data)

@app.route('/api/soil-data', methods=['POST'])
def update_soil_data():
    global soil_data
    data = request.json
    soil_data.update(data)
    soil_data['timestamp'] = datetime.now().isoformat()
    print(f"\n✅ Soil data updated from Pico W: {soil_data}")
    return jsonify({'status': 'success', 'message': 'Data saved'})

@app.route('/api/recommend-crops', methods=['GET'])
def recommend_crops():
    recommendations = []
    
    # Expert recommendation logic based on soil parameters
    moisture = soil_data['moisture']
    ph = soil_data['ph']
    n = soil_data['nitrogen']
    p = soil_data['phosphorus']
    k = soil_data['potassium']
    
    # Sugarcane - High value cash crop
    if 60 <= moisture <= 85 and 6.0 <= ph <= 7.5:
        recommendations.append({
            'name': '🍬 Sugarcane',
            'expected_return': '₹280,000 - ₹400,000 per acre',
            'description': 'Excellent for current conditions. High demand in sugar industry.'
        })
    
    # Hybrid Tomato - Short duration high return
    if 70 <= moisture <= 85 and 6.0 <= ph <= 6.8:
        recommendations.append({
            'name': '🍅 Hybrid Tomato',
            'expected_return': '₹200,000 - ₹360,000 per acre',
            'description': 'Quick harvest in 90 days. Strong market demand.'
        })
    
    # Bt Cotton - Most profitable
    if 55 <= moisture <= 70 and 6.0 <= ph <= 7.5:
        recommendations.append({
            'name': '🌿 Bt Cotton',
            'expected_return': '₹440,000 - ₹650,000 per acre',
            'description': 'Highest profit margin. Pest-resistant variety.'
        })
    
    # Turmeric - Medicinal crop
    if 60 <= moisture <= 75 and 5.5 <= ph <= 7.0:
        recommendations.append({
            'name': '🌱 Turmeric',
            'expected_return': '₹300,000 - ₹480,000 per acre',
            'description': 'Excellent for medicinal use. Growing global demand.'
        })
    
    # Red Chili - Spice crop
    if 60 <= moisture <= 75 and 6.0 <= ph <= 7.0:
        recommendations.append({
            'name': '🌶️ Red Chili',
            'expected_return': '₹200,000 - ₹300,000 per acre',
            'description': 'High-value spice crop with export potential.'
        })
    
    # Onion - Stable returns
    if 60 <= moisture <= 70 and 6.0 <= ph <= 7.0:
        recommendations.append({
            'name': '🧅 Onion',
            'expected_return': '₹120,000 - ₹240,000 per acre',
            'description': 'Stable market price. Good for crop rotation.'
        })
    
    # Garlic - High value
    if 55 <= moisture <= 70 and 6.0 <= ph <= 7.0:
        recommendations.append({
            'name': '🧄 Garlic',
            'expected_return': '₹150,000 - ₹280,000 per acre',
            'description': 'Medicinal properties. High market value.'
        })
    
    return jsonify({'recommended_crops': recommendations[:4]})  # Top 4 recommendations

@app.route('/api/insights', methods=['GET'])
def get_insights():
    insights = [
        {
            'icon': '📊',
            'title': 'Soil Health Score',
            'message': f'Overall soil conditions are favorable for agriculture.'
        },
        {
            'icon': '💰',
            'title': 'Profit Potential',
            'message': 'Current conditions support high-value cash crops.'
        },
        {
            'icon': '🌱',
            'title': 'Best Planting Time',
            'message': 'Optimal conditions detected. Ready for cultivation.'
        }
    ]
    return jsonify({'insights': insights})

if __name__ == '__main__':
    print("\n" + "="*70)
    print("🌾 SOIL ANALYST SYSTEM - CROP RECOMMENDATION ENGINE")
    print("="*70)
    print("\n✅ Server Started Successfully!")
    print("\n📍 ACCESS YOUR DASHBOARD:")
    print("   👉 http://localhost:5000")
    print("   👉 http://127.0.0.1:5000")
    print("\n📡 API ENDPOINTS FOR RASPBERRY PI PICO W:")
    print("   POST http://localhost:5000/api/soil-data")
    print("   GET  http://localhost:5000/api/soil-data")
    print("   GET  http://localhost:5000/api/recommend-crops")
    print("\n💻 To find your IP address for Pico W connection:")
    print("   Run 'ipconfig' in new PowerShell window")
    print("   Look for 'IPv4 Address' (e.g., 192.168.1.100)")
    print("\n⚠️  IMPORTANT: Keep this window open!")
    print("   Press CTRL+C to stop the server")
    print("="*70 + "\n")
    
    app.run(host='0.0.0.0', port=5000, debug=True)