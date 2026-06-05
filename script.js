const API_BASE = 'http://localhost:5000/api';
let currentChart = null;
let currentChartType = 'moisture';

// Initialize dashboard
async function initializeDashboard() {
    await refreshAllData();
    setInterval(refreshAllData, 60000); // Refresh every minute
}

// Refresh all data
async function refreshAllData() {
    await Promise.all([
        loadLatestSoilData(),
        loadRecommendations(),
        loadHistoricalData(currentChartType),
        loadInsights()
    ]);
    updateTimestamp();
}

// Load latest soil data
async function loadLatestSoilData() {
    try {
        const response = await fetch(`${API_BASE}/latest-reading`);
        const data = await response.json();
        
        if (!data.error) {
            displaySoilParameters(data);
        } else {
            displayMockSoilData();
        }
    } catch (error) {
        console.error('Error loading soil data:', error);
        displayMockSoilData();
    }
}

// Display soil parameters
function displaySoilParameters(data) {
    const grid = document.getElementById('soil-parameters');
    
    const parameters = [
        { name: 'Soil Moisture', value: data.moisture, unit: '%', icon: '💧', optimal: [60, 80] },
        { name: 'pH Level', value: data.ph, unit: '', icon: '🧪', optimal: [6.0, 7.0] },
        { name: 'Nitrogen (N)', value: data.nitrogen, unit: 'ppm', icon: '🌿', optimal: [40, 60] },
        { name: 'Phosphorus (P)', value: data.phosphorus, unit: 'ppm', icon: '🌱', optimal: [20, 40] },
        { name: 'Potassium (K)', value: data.potassium, unit: 'ppm', icon: '🍂', optimal: [30, 50] },
        { name: 'Temperature', value: data.temperature, unit: '°C', icon: '🌡️', optimal: [20, 30] },
        { name: 'Humidity', value: data.humidity, unit: '%', icon: '💨', optimal: [50, 70] }
    ];
    
    grid.innerHTML = parameters.map(param => {
        const status = getStatus(param.value, param.optimal);
        return `
            <div class="parameter-card">
                <div class="parameter-icon">${param.icon}</div>
                <div class="parameter-name">${param.name}</div>
                <div class="parameter-value">${param.value}</div>
                <div class="parameter-unit">${param.unit}</div>
                <div class="status-badge status-${status}">${status.toUpperCase()}</div>
            </div>
        `;
    }).join('');
}

// Get status based on optimal range
function getStatus(value, optimal) {
    if (value >= optimal[0] && value <= optimal[1]) return 'optimal';
    if (value < optimal[0] * 0.8 || value > optimal[1] * 1.2) return 'critical';
    return 'warning';
}

// Load crop recommendations
async function loadRecommendations() {
    try {
        const response = await fetch(`${API_BASE}/recommend-crops`);
        const data = await response.json();
        
        if (!data.error && data.recommended_crops.length > 0) {
            displayRecommendations(data.recommended_crops);
        } else {
            displayMockRecommendations();
        }
    } catch (error) {
        console.error('Error loading recommendations:', error);
        displayMockRecommendations();
    }
}

// Display recommendations
function displayRecommendations(crops) {
    const container = document.getElementById('crop-recommendations');
    
    container.innerHTML = crops.map(crop => `
        <div class="crop-card">
            <div class="crop-name">${crop.name}</div>
            <div class="crop-details">
                <p>📈 Expected Return: ${crop.expected_return}</p>
                <p>🌾 Expected Yield: ${crop.expected_yield || 'N/A'}</p>
                <p>⏱️ Growing Period: ${crop.growing_period || 'N/A'} days</p>
                <p>⭐ Difficulty: ${crop.difficulty || 'Medium'}</p>
                <div class="return-badge">💰 High Profit Potential</div>
            </div>
        </div>
    `).join('');
}

// Load historical data for charts
async function loadHistoricalData(chartType) {
    try {
        const response = await fetch(`${API_BASE}/soil-history?limit=30`);
        const data = await response.json();
        
        if (!data.error && data.length > 0) {
            createChart(data, chartType);
        } else {
            createMockChart(chartType);
        }
    } catch (error) {
        console.error('Error loading historical data:', error);
        createMockChart(chartType);
    }
}

// Create chart
function createChart(data, chartType) {
    const ctx = document.getElementById('soil-history-chart').getContext('2d');
    
    if (currentChart) {
        currentChart.destroy();
    }
    
    const timestamps = data.map(d => new Date(d.timestamp).toLocaleDateString());
    
    let datasets = [];
    if (chartType === 'moisture') {
        datasets = [{
            label: 'Soil Moisture (%)',
            data: data.map(d => d.moisture),
            borderColor: '#2e7d32',
            backgroundColor: 'rgba(46, 125, 50, 0.1)',
            tension: 0.4,
            fill: true
        }];
    } else if (chartType === 'ph') {
        datasets = [{
            label: 'pH Level',
            data: data.map(d => d.ph),
            borderColor: '#ff9800',
            backgroundColor: 'rgba(255, 152, 0, 0.1)',
            tension: 0.4,
            fill: true
        }];
    } else if (chartType === 'npk') {
        datasets = [
            {
                label: 'Nitrogen (ppm)',
                data: data.map(d => d.nitrogen),
                borderColor: '#4caf50',
                tension: 0.4
            },
            {
                label: 'Phosphorus (ppm)',
                data: data.map(d => d.phosphorus),
                borderColor: '#2196f3',
                tension: 0.4
            },
            {
                label: 'Potassium (ppm)',
                data: data.map(d => d.potassium),
                borderColor: '#ffc107',
                tension: 0.4
            }
        ];
    }
    
    currentChart = new Chart(ctx, {
        type: 'line',
        data: { labels: timestamps, datasets: datasets },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: { position: 'top' },
                tooltip: { mode: 'index', intersect: false }
            },
            scales: { y: { beginAtZero: true } }
        }
    });
}

// Load insights
async function loadInsights() {
    try {
        const response = await fetch(`${API_BASE}/trend-analysis`);
        const data = await response.json();
        
        if (!data.error) {
            document.getElementById('trend-text').innerHTML = 
                `Moisture is ${data.moisture_trend} over ${data.period_days} days. pH is ${data.ph_trend}.`;
        }
        
        const cropsResponse = await fetch(`${API_BASE}/recommend-crops`);
        const cropsData = await cropsResponse.json();
        if (!cropsData.error && cropsData.recommended_crops.length > 0) {
            document.getElementById('top-profit-crop').innerHTML = 
                `${cropsData.recommended_crops[0].name} - ${cropsData.recommended_crops[0].expected_return}`;
        }
        
        const historyResponse = await fetch(`${API_BASE}/soil-history?limit=1`);
        const historyData = await historyResponse.json();
        if (!historyData.error) {
            document.getElementById('data-points').innerHTML = 
                `${historyData.length} recent readings`;
        }
    } catch (error) {
        console.error('Error loading insights:', error);
    }
}

// Change chart type
function changeChart(type) {
    currentChartType = type;
    loadHistoricalData(type);
    
    // Update active button styling
    document.querySelectorAll('.chart-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    event.target.classList.add('active');
}

// Update timestamp
function updateTimestamp() {
    const now = new Date();
    document.getElementById('last-update').innerHTML = 
        `<span>Last Update:</span> <strong>${now.toLocaleTimeString()}</strong>`;
}

// Mock data for demo (when no real data from Pico)
function displayMockSoilData() {
    const mockData = {
        moisture: 72.5,
        ph: 6.8,
        nitrogen: 45,
        phosphorus: 28,
        potassium: 35,
        temperature: 26.5,
        humidity: 65
    };
    displaySoilParameters(mockData);
}

function displayMockRecommendations() {
    const mockCrops = [
        { name: 'Sugarcane', expected_return: '₹280,000-400,000/acre', expected_yield: '80-100 tons/acre', growing_period: 365, difficulty: 'Medium' },
        { name: 'Tomato (Hybrid)', expected_return: '₹200,000-360,000/acre', expected_yield: '25-30 tons/acre', growing_period: 90, difficulty: 'Medium' },
        { name: 'Cotton', expected_return: '₹440,000-650,000/acre', expected_yield: '8-10 quintals/acre', growing_period: 180, difficulty: 'Medium' }
    ];
    displayRecommendations(mockCrops);
}

function createMockChart(chartType) {
    const mockData = [];
    for (let i = 30; i >= 0; i--) {
        mockData.push({
            timestamp: new Date(Date.now() - i * 24 * 60 * 60 * 1000),
            moisture: 65 + Math.random() * 15,
            ph: 6.5 + Math.random() * 0.5,
            nitrogen: 40 + Math.random() * 20,
            phosphorus: 25 + Math.random() * 15,
            potassium: 30 + Math.random() * 20
        });
    }
    createChart(mockData, chartType);
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', initializeDashboard);