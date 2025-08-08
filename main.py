# main.py - Railway Deployment Version
"""
Food Delivery Comparison - Railway Cloud Deployment
"""

from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
import os
import time
import json

app = Flask(__name__)
CORS(app)

# Sample restaurant data for demo
RESTAURANT_DATA = {
    "toronto": [
        {
            'name': "McDonald's",
            'platform': 'skip_the_dishes',
            'delivery_time_min': '15',
            'delivery_time_max': '25',
            'delivery_fee': '$2.99',
            'rating': '8.5',
            'id': 'skip_mcdonalds',
            'menu': [
                {'name': 'Big Mac', 'description': 'Two all-beef patties, special sauce, lettuce, cheese', 'price': 6.99},
                {'name': 'Quarter Pounder', 'description': '1/4 lb of 100% fresh beef', 'price': 7.99},
                {'name': 'Chicken McNuggets (10 pc)', 'description': 'Made with white meat chicken', 'price': 5.99},
                {'name': 'Large Fries', 'description': 'World famous fries', 'price': 3.49},
                {'name': 'McCafe Coffee', 'description': 'Premium roast coffee', 'price': 1.99}
            ]
        },
        {
            'name': "McDonald's",
            'platform': 'doordash',
            'delivery_time': '18-28',
            'delivery_fee': '$3.49',
            'rating': '8.2',
            'id': 'doordash_mcdonalds',
            'menu': [
                {'name': 'Big Mac', 'description': 'Two all-beef patties, special sauce, lettuce, cheese', 'price': 7.49},
                {'name': 'Quarter Pounder', 'description': '1/4 lb of 100% fresh beef', 'price': 8.49},
                {'name': 'Chicken McNuggets (10 pc)', 'description': 'Made with white meat chicken', 'price': 6.49},
                {'name': 'Large Fries', 'description': 'World famous fries', 'price': 3.99},
                {'name': 'McCafe Coffee', 'description': 'Premium roast coffee', 'price': 2.49}
            ]
        },
        {
            'name': "Tim Hortons",
            'platform': 'skip_the_dishes',
            'delivery_time_min': '20',
            'delivery_time_max': '30',
            'delivery_fee': '$1.99',
            'rating': '8.8',
            'id': 'skip_timhortons',
            'menu': [
                {'name': 'Double Double', 'description': 'Coffee with 2 cream, 2 sugar', 'price': 1.85},
                {'name': 'Chicken Wrap', 'description': 'Grilled chicken wrap with vegetables', 'price': 6.49},
                {'name': 'Boston Cream Donut', 'description': 'Classic boston cream filled donut', 'price': 1.29},
                {'name': 'Breakfast Sandwich', 'description': 'Egg, cheese and your choice of meat', 'price': 4.99},
                {'name': 'Tim Bits (10 pack)', 'description': 'Assorted donut holes', 'price': 2.99}
            ]
        },
        {
            'name': "Tim Hortons",
            'platform': 'doordash',
            'delivery_time': '22-32',
            'delivery_fee': '$2.49',
            'rating': '8.6',
            'id': 'doordash_timhortons',
            'menu': [
                {'name': 'Double Double', 'description': 'Coffee with 2 cream, 2 sugar', 'price': 2.15},
                {'name': 'Chicken Wrap', 'description': 'Grilled chicken wrap with vegetables', 'price': 6.99},
                {'name': 'Boston Cream Donut', 'description': 'Classic boston cream filled donut', 'price': 1.49},
                {'name': 'Breakfast Sandwich', 'description': 'Egg, cheese and your choice of meat', 'price': 5.49},
                {'name': 'Tim Bits (10 pack)', 'description': 'Assorted donut holes', 'price': 3.49}
            ]
        },
        {
            'name': "Pizza Nova",
            'platform': 'skip_the_dishes',
            'delivery_time_min': '25',
            'delivery_time_max': '35',
            'delivery_fee': '$3.99',
            'rating': '8.3',
            'id': 'skip_pizzanova',
            'menu': [
                {'name': 'Medium Pepperoni Pizza', 'description': 'Classic pepperoni with mozzarella', 'price': 14.99},
                {'name': 'Large Margherita Pizza', 'description': 'Fresh basil, tomato, mozzarella', 'price': 18.99},
                {'name': 'Chicken Wings (12 pc)', 'description': 'Your choice of sauce', 'price': 12.99},
                {'name': 'Caesar Salad', 'description': 'Romaine lettuce with caesar dressing', 'price': 8.99},
                {'name': 'Garlic Bread', 'description': 'Fresh baked with garlic butter', 'price': 5.99}
            ]
        },
        {
            'name': "Subway",
            'platform': 'doordash',
            'delivery_time': '25-35',
            'delivery_fee': '$2.99',
            'rating': '8.1',
            'id': 'doordash_subway',
            'menu': [
                {'name': 'Italian B.M.T.', 'description': 'Pepperoni, salami, and ham', 'price': 8.49},
                {'name': 'Turkey Breast', 'description': 'Oven roasted turkey breast', 'price': 7.99},
                {'name': 'Chicken Teriyaki', 'description': 'Chicken strips with teriyaki sauce', 'price': 8.99},
                {'name': 'Veggie Delite', 'description': 'Fresh vegetables and cheese', 'price': 6.49},
                {'name': 'Cookies (3 pack)', 'description': 'Freshly baked cookies', 'price': 2.49}
            ]
        }
    ]
}

# HTML Template
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🚀 Food Delivery Price Comparison</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: rgba(255, 255, 255, 0.95);
            border-radius: 20px;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
            backdrop-filter: blur(10px);
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(135deg, #ff6b6b, #feca57);
            color: white;
            padding: 30px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
        }
        
        .railway-badge {
            display: inline-flex;
            align-items: center;
            background: rgba(46, 204, 113, 0.2);
            padding: 8px 15px;
            border-radius: 20px;
            margin-top: 10px;
        }
        
        .railway-dot {
            width: 8px;
            height: 8px;
            background: #2ecc71;
            border-radius: 50%;
            margin-right: 8px;
            animation: pulse 1.5s infinite;
        }
        
        @keyframes pulse {
            0% { opacity: 1; }
            50% { opacity: 0.5; }
            100% { opacity: 1; }
        }
        
        .content { padding: 40px; }
        
        .step {
            margin-bottom: 40px;
            padding: 30px;
            background: #f8f9fa;
            border-radius: 15px;
            border-left: 5px solid #667eea;
            transition: all 0.3s ease;
        }
        
        .step h3 {
            color: #2c3e50;
            margin-bottom: 20px;
            font-size: 1.4em;
            display: flex;
            align-items: center;
        }
        
        .step-number {
            background: #667eea;
            color: white;
            width: 30px;
            height: 30px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-right: 15px;
            font-weight: bold;
        }
        
        input, button {
            width: 100%;
            padding: 12px 15px;
            border: 2px solid #e1e5e9;
            border-radius: 10px;
            font-size: 16px;
            transition: all 0.3s ease;
            margin-bottom: 10px;
        }
        
        input:focus {
            outline: none;
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }
        
        .btn {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            border: none;
            cursor: pointer;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        
        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
        }
        
        .btn:disabled {
            opacity: 0.6;
            cursor: not-allowed;
            transform: none;
        }
        
        .restaurants-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }
        
        .restaurant-card {
            background: white;
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 5px 20px rgba(0, 0, 0, 0.1);
            cursor: pointer;
            border: 2px solid transparent;
            position: relative;
            transition: all 0.3s ease;
        }
        
        .restaurant-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(0, 0, 0, 0.15);
        }
        
        .restaurant-card.selected {
            border-color: #667eea;
            background: linear-gradient(135deg, #f8f9ff, #fff);
        }
        
        .platform-badge {
            position: absolute;
            top: 10px;
            right: 10px;
            padding: 4px 10px;
            border-radius: 15px;
            font-size: 0.8em;
            font-weight: bold;
            color: white;
        }
        
        .platform-skip { background: #e74c3c; }
        .platform-doordash { background: #ff6b6b; }
        
        .restaurant-name {
            font-weight: bold;
            font-size: 1.2em;
            color: #2c3e50;
            margin-bottom: 8px;
            margin-right: 80px;
        }
        
        .restaurant-details {
            display: flex;
            justify-content: space-between;
            font-size: 0.9em;
            color: #7f8c8d;
            margin-bottom: 5px;
        }
        
        .rating {
            background: #27ae60;
            color: white;
            padding: 3px 8px;
            border-radius: 15px;
            font-size: 0.8em;
        }
        
        .menu-section {
            background: white;
            border-radius: 15px;
            padding: 30px;
            margin-top: 20px;
            box-shadow: 0 5px 20px rgba(0, 0, 0, 0.1);
        }
        
        .menu-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 15px;
            border: 2px solid #f1f2f6;
            border-radius: 10px;
            margin-bottom: 10px;
            transition: all 0.3s ease;
        }
        
        .menu-item:hover {
            border-color: #667eea;
            background: #f8f9ff;
        }
        
        .menu-item-info { flex: 1; }
        
        .menu-item-name {
            font-weight: 600;
            color: #2c3e50;
            margin-bottom: 5px;
        }
        
        .menu-item-desc {
            font-size: 0.9em;
            color: #7f8c8d;
            margin-bottom: 8px;
        }
        
        .menu-item-price {
            font-weight: bold;
            color: #27ae60;
            font-size: 1.1em;
        }
        
        .quantity-controls {
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .qty-btn {
            width: 35px;
            height: 35px;
            border-radius: 50%;
            border: 2px solid #667eea;
            background: white;
            color: #667eea;
            font-weight: bold;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 18px;
        }
        
        .qty-btn:hover {
            background: #667eea;
            color: white;
        }
        
        .qty-display {
            min-width: 30px;
            text-align: center;
            font-weight: bold;
        }
        
        .cart-summary {
            background: linear-gradient(135deg, #2c3e50, #34495e);
            color: white;
            padding: 30px;
            border-radius: 15px;
            margin-top: 30px;
        }
        
        .comparison-result {
            background: linear-gradient(135deg, #27ae60, #2ecc71);
            color: white;
            padding: 30px;
            border-radius: 15px;
            margin-top: 20px;
            text-align: center;
        }
        
        .price-comparison {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin-top: 20px;
        }
        
        .platform-price {
            background: rgba(255, 255, 255, 0.1);
            padding: 20px;
            border-radius: 10px;
            text-align: center;
        }
        
        .platform-price.cheaper {
            background: rgba(46, 204, 113, 0.3);
            border: 2px solid rgba(46, 204, 113, 0.5);
        }
        
        .savings-badge {
            background: #f39c12;
            color: white;
            padding: 10px 20px;
            border-radius: 25px;
            font-weight: bold;
            margin: 15px 0;
            display: inline-block;
        }
        
        .hidden { display: none; }
        
        .alert {
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 20px;
        }
        
        .alert-info {
            background: #d1ecf1;
            border: 1px solid #74c0fc;
            color: #0c5460;
        }
        
        .loading {
            text-align: center;
            padding: 20px;
        }
        
        .spinner {
            border: 4px solid #f3f3f3;
            border-top: 4px solid #667eea;
            border-radius: 50%;
            width: 40px;
            height: 40px;
            animation: spin 1s linear infinite;
            margin: 0 auto 10px;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        @media (max-width: 768px) {
            .price-comparison {
                grid-template-columns: 1fr;
            }
            .restaurants-grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🚀 Food Delivery Price Comparison</h1>
            <p>Live price comparison between DoorDash and Skip the Dishes</p>
            <div class="railway-badge">
                <div class="railway-dot"></div>
                <span>DEPLOYED ON RAILWAY</span>
            </div>
        </div>

        <div class="content">
            <!-- Step 1: Address -->
            <div class="step" id="step1">
                <h3><span class="step-number">1</span>Enter Your Address</h3>
                <input type="text" id="address" placeholder="Enter your delivery address" 
                       value="123 Main St Toronto ON">
                <button class="btn" onclick="searchRestaurants()">🔍 Find Restaurants</button>
            </div>

            <!-- Step 2: Restaurant Selection -->
            <div class="step hidden" id="step2">
                <h3><span class="step-number">2</span>Choose Restaurant</h3>
                <div id="restaurantsContainer"></div>
            </div>

            <!-- Step 3: Menu Selection -->
            <div class="step hidden" id="step3">
                <h3><span class="step-number">3</span>Select Items</h3>
                <div id="selectedRestaurant"></div>
                <div class="menu-section" id="menuContainer"></div>
            </div>

            <!-- Step 4: Price Comparison -->
            <div class="step hidden" id="step4">
                <h3><span class="step-number">4</span>Price Comparison</h3>
                <div class="cart-summary" id="cartSummary">
                    <h4>🛒 Your Order</h4>
                    <div id="cartItems"></div>
                    <div id="cartTotal"></div>
                </div>
                <button class="btn" onclick="compareaPrices()">💰 Compare Prices</button>
                <div id="comparisonResult" class="hidden"></div>
            </div>
        </div>
    </div>

    <script>
        let selectedRestaurant = null;
        let cart = {};
        let currentMenu = [];

        async function searchRestaurants() {
            const address = document.getElementById('address').value.trim();
            if (!address) {
                alert('Please enter an address');
                return;
            }

            document.getElementById('step2').classList.remove('hidden');
            document.getElementById('restaurantsContainer').innerHTML = '<div class="loading"><div class="spinner"></div><p>Searching restaurants...</p></div>';

            try {
                const response = await fetch('/api/restaurants?address=' + encodeURIComponent(address));
                const data = await response.json();
                
                displayRestaurants(data.restaurants || []);
            } catch (error) {
                document.getElementById('restaurantsContainer').innerHTML = '<div class="alert alert-info">Error loading restaurants: ' + error.message + '</div>';
            }
        }

        function displayRestaurants(restaurants) {
            const container = document.getElementById('restaurantsContainer');
            
            if (restaurants.length === 0) {
                container.innerHTML = '<div class="alert alert-info">No restaurants found for this address.</div>';
                return;
            }

            const grid = document.createElement('div');
            grid.className = 'restaurants-grid';

            restaurants.forEach(restaurant => {
                const card = document.createElement('div');
                card.className = 'restaurant-card';
                card.onclick = () => selectRestaurant(restaurant);
                
                const platformClass = restaurant.platform === 'skip_the_dishes' ? 'platform-skip' : 'platform-doordash';
                const platformName = restaurant.platform === 'skip_the_dishes' ? 'Skip the Dishes' : 'DoorDash';
                
                card.innerHTML = `
                    <div class="platform-badge ${platformClass}">${platformName}</div>
                    <div class="restaurant-name">${restaurant.name}</div>
                    <div class="restaurant-details">
                        <span>⏱️ ${restaurant.delivery_time_min || restaurant.delivery_time || 'N/A'} min</span>
                        <span class="rating">⭐ ${restaurant.rating}</span>
                    </div>
                    <div class="restaurant-details">
                        <span>🚚 ${restaurant.delivery_fee}</span>
                        <span>📱 ${platformName}</span>
                    </div>
                `;
                
                grid.appendChild(card);
            });

            container.appendChild(grid);
        }

        async function selectRestaurant(restaurant) {
            selectedRestaurant = restaurant;
            
            document.querySelectorAll('.restaurant-card').forEach(card => {
                card.classList.remove('selected');
            });
            event.currentTarget.classList.add('selected');

            document.getElementById('step3').classList.remove('hidden');
            
            const platformName = restaurant.platform === 'skip_the_dishes' ? 'Skip the Dishes' : 'DoorDash';
            document.getElementById('selectedRestaurant').innerHTML = `
                <div class="alert alert-info">
                    <strong>Selected:</strong> ${restaurant.name} from ${platformName}
                </div>
            `;

            await loadMenu(restaurant);
        }

        async function loadMenu(restaurant) {
            const container = document.getElementById('menuContainer');
            container.innerHTML = '<div class="loading"><div class="spinner"></div><p>Loading menu...</p></div>';
            
            try {
                const response = await fetch('/api/menu?restaurant_id=' + encodeURIComponent(restaurant.id));
                const data = await response.json();
                
                currentMenu = data.menu_items || [];
                displayMenu(currentMenu);
            } catch (error) {
                container.innerHTML = '<div class="alert alert-info">Error loading menu: ' + error.message + '</div>';
            }
        }

        function displayMenu(menu) {
            const container = document.getElementById('menuContainer');
            
            if (menu.length === 0) {
                container.innerHTML = '<div class="alert alert-info">No menu items found.</div>';
                return;
            }

            container.innerHTML = '<h4>📋 Menu Items</h4>';
            
            menu.forEach(item => {
                const menuItem = document.createElement('div');
                menuItem.className = 'menu-item';
                
                const itemId = item.name.replace(/[^a-zA-Z0-9]/g, '_');
                
                menuItem.innerHTML = `
                    <div class="menu-item-info">
                        <div class="menu-item-name">${item.name}</div>
                        <div class="menu-item-desc">${item.description}</div>
                        <div class="menu-item-price">$${item.price.toFixed(2)}</div>
                    </div>
                    <div class="quantity-controls">
                        <button class="qty-btn" onclick="updateQuantity('${item.name}', -1)">−</button>
                        <span class="qty-display" id="qty-${itemId}">${cart[item.name] || 0}</span>
                        <button class="qty-btn" onclick="updateQuantity('${item.name}', 1)">+</button>
                    </div>
                `;
                
                container.appendChild(menuItem);
            });

            updateCartDisplay();
        }

        function updateQuantity(itemName, change) {
            const currentQty = cart[itemName] || 0;
            const newQty = Math.max(0, currentQty + change);
            
            if (newQty === 0) {
                delete cart[itemName];
            } else {
                cart[itemName] = newQty;
            }
            
            const itemId = itemName.replace(/[^a-zA-Z0-9]/g, '_');
            const qtyElement = document.getElementById(`qty-${itemId}`);
            if (qtyElement) {
                qtyElement.textContent = newQty;
            }
            
            updateCartDisplay();
        }

        function updateCartDisplay() {
            const hasItems = Object.keys(cart).length > 0;
            
            if (hasItems) {
                document.getElementById('step4').classList.remove('hidden');
                
                const cartItems = document.getElementById('cartItems');
                const cartTotal = document.getElementById('cartTotal');
                
                let itemsHtml = '';
                let total = 0;
                
                Object.entries(cart).forEach(([itemName, quantity]) => {
                    const menuItem = currentMenu.find(item => item.name === itemName);
                    if (menuItem) {
                        const itemTotal = menuItem.price * quantity;
                        total += itemTotal;
                        
                        itemsHtml += `
                            <div style="display: flex; justify-content: space-between; margin-bottom: 10px;">
                                <span>${quantity}x ${itemName}</span>
                                <span>$${itemTotal.toFixed(2)}</span>
                            </div>
                        `;
                    }
                });
                
                cartItems.innerHTML = itemsHtml;
                cartTotal.innerHTML = `
                    <hr style="margin: 15px 0; border-color: rgba(255,255,255,0.3);">
                    <div style="display: flex; justify-content: space-between; font-size: 1.2em; font-weight: bold;">
                        <span>Subtotal:</span>
                        <span>$${total.toFixed(2)}</span>
                    </div>
                `;
            } else {
                document.getElementById('step4').classList.add('hidden');
            }
        }

        async function compareaPrices() {
            const resultContainer = document.getElementById('comparisonResult');
            resultContainer.innerHTML = '<div class="loading"><div class="spinner"></div><p>Comparing prices...</p></div>';
            resultContainer.classList.remove('hidden');
            
            try {
                const response = await fetch('/api/compare-prices', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ 
                        restaurant_name: selectedRestaurant.name,
                        cart_items: cart 
                    })
                });
                
                const data = await response.json();
                displayComparisonResults(data);
            } catch (error) {
                resultContainer.innerHTML = '<div class="alert alert-info">Error comparing prices: ' + error.message + '</div>';
            }
        }

        function displayComparisonResults(data) {
            const resultContainer = document.getElementById('comparisonResult');
            
            const skipData = data.platforms.skip_the_dishes;
            const doordashData = data.platforms.doordash;
            
            const platformName = data.cheaper_platform === 'skip_the_dishes' ? 'Skip the Dishes' : 'DoorDash';
            
            resultContainer.innerHTML = `
                <div class="comparison-result">
                    <h3>💰 Price Comparison Results</h3>
                    <p><strong>${platformName}</strong> is cheaper!</p>
                    <div class="savings-badge">Save $${data.savings.toFixed(2)}</div>
                    
                    <div class="price-comparison">
                        <div class="platform-price ${data.cheaper_platform === 'skip_the_dishes' ? 'cheaper' : ''}">
                            <h4>🛒 Skip the Dishes</h4>
                            <p>Delivery: ${skipData.delivery_fee}</p>
                            <p>Time: ${skipData.delivery_time} min</p>
                            <p>Rating: ⭐ ${skipData.rating}</p>
                            <hr style="margin: 10px 0; border-color: rgba(255,255,255,0.3);">
                            <p><strong>Total: $${skipData.total.toFixed(2)}</strong></p>
                        </div>
                        <div class="platform-price ${data.cheaper_platform === 'doordash' ? 'cheaper' : ''}">
                            <h4>🚗 DoorDash</h4>
                            <p>Delivery: ${doordashData.delivery_fee}</p>
                            <p>Time: ${doordashData.delivery_time} min</p>
                            <p>Rating: ⭐ ${doordashData.rating}</p>
                            <hr style="margin: 10px 0; border-color: rgba(255,255,255,0.3);">
                            <p><strong>Total: $${doordashData.total.toFixed(2)}</strong></p>
                        </div>
                    </div>
                </div>
            `;
        }
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    """Serve the main application"""
    return render_template_string(HTML_TEMPLATE)

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'Food Delivery Comparison API is running on Railway!',
        'deployment': 'railway',
        'version': '1.0.0'
    })

@app.route('/api/restaurants')
def get_restaurants():
    """Get restaurants based on address"""
    try:
        address = request.args.get('address', '').strip().lower()
        
        # Simulate loading delay
        time.sleep(1.5)
        
        # Return Toronto restaurants for demo
        restaurants = RESTAURANT_DATA['toronto']
        
        return jsonify({
            'restaurants': restaurants,
            'count': len(restaurants),
            'skip_count': len([r for r in restaurants if r['platform'] == 'skip_the_dishes']),
            'doordash_count': len([r for r in restaurants if r['platform'] == 'doordash']),
            'address': address
        })
        
    except Exception as e:
        return jsonify({'error': str(e), 'restaurants': []}), 500

@app.route('/api/menu')
def get_menu():
    """Get menu for restaurant"""
    try:
        restaurant_id = request.args.get('restaurant_id', '').strip()
        
        # Find restaurant by ID
        for restaurant in RESTAURANT_DATA['toronto']:
            if restaurant['id'] == restaurant_id:
                time.sleep(1)  # Simulate loading
                return jsonify({
                    'menu_items': restaurant['menu'],
                    'count': len(restaurant['menu']),
                    'restaurant_id': restaurant_id
                })
        
        return jsonify({'error': 'Restaurant not found', 'menu_items': []}), 404
        
    except Exception as e:
        return jsonify({'error': str(e), 'menu_items': []}), 500

@app.route('/api/compare-prices', methods=['POST'])
def compare_prices():
    """Compare prices between platforms"""
    try:
        data = request.get_json()
        restaurant_name = data.get('restaurant_name', '')
        cart_items = data.get('cart_items', {})
        
        if not cart_items:
            return jsonify({'error': 'No items in cart'}), 400
        
        # Find both platform versions
        skip_restaurant = None
        doordash_restaurant = None
        
        for restaurant in RESTAURANT_DATA['toronto']:
            if restaurant['name'] == restaurant_name:
                if restaurant['platform'] == 'skip_the_dishes':
                    skip_restaurant = restaurant
                elif restaurant['platform'] == 'doordash':
                    doordash_restaurant = restaurant
        
        # Calculate totals
        skip_total = 0
        doordash_total = 0
        
        if skip_restaurant:
            for item_name, quantity in cart_items.items():
                for menu_item in skip_restaurant['menu']:
                    if menu_item['name'] == item_name:
                        skip_total += menu_item['price'] * quantity
                        break
            skip_total += float(skip_restaurant['delivery_fee'].replace('$', ''))
            skip_total += skip_total * 0.13  # Tax
        
        if doordash_restaurant:
            for item_name, quantity in cart_items.items():
                for menu_item in doordash_restaurant['menu']:
                    if menu_item['name'] == item_name:
                        doordash_total += menu_item['price'] * quantity
                        break
            doordash_total += float(doordash_restaurant['delivery_fee'].replace('$', ''))
            doordash_total += doordash_total * 0.13  # Tax
        
        cheaper_platform = 'skip_the_dishes' if skip_total < doordash_total else 'doordash'
        savings = abs(skip_total - doordash_total)
        
        time.sleep(1.5)  # Simulate processing
        
        return jsonify({
            'platforms': {
                'skip_the_dishes': {
                    'total': skip_total,
                    'delivery_fee': skip_restaurant['delivery_fee'] if skip_restaurant else '$2.99',
                    'delivery_time': f"{skip_restaurant['delivery_time_min']}-{skip_restaurant['delivery_time_max']}" if skip_restaurant else '20-30',
                    'rating': skip_restaurant['rating'] if skip_restaurant else '8.5'
                },
                'doordash': {
                    'total': doordash_total,
                    'delivery_fee': doordash_restaurant['delivery_fee'] if doordash_restaurant else '$3.49',
                    'delivery_time': doordash_restaurant['delivery_time'] if doordash_restaurant else '25-35',
                    'rating': doordash_restaurant['rating'] if doordash_restaurant else '8.2'
                }
            },
            'cheaper_platform': cheaper_platform,
            'savings': savings
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("🚀 Starting Food Delivery Comparison on Railway...")
    print("🌐 App will be available at your Railway URL")
    
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
