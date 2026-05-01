import os

def update_website():
    print("\033[1;33m--- Chulbul Car Bazar: Admin Portal --- \033[0m")
    car_name = input("Car का नाम (e.g. Fortuner Sigma 4): ")
    car_year = input("Model Year (e.g. 2024): ")
    car_km = input("कितने KM चली है: ")
    car_price = input("क्या Rate रखना है (e.g. 42,00,000): ")

    # प्रीमियम HTML टेम्पलेट (Hacker-Luxury Style)
    html_content = f"""
    <div class="input-box">
        <div class="premium-badge">PREMIUM STOCK</div>
        <h2>🚗 {car_name}</h2>
        <div class="car-details">
            <p><b>Model:</b> {car_year} | <b>Driven:</b> {car_km} KM</p>
            <p><b>Owner:</b> Single | <b>Location:</b> Ayodhya</p>
        </div>
        <div class="price-manual">RATE: ₹ {car_price}/-</div>
        <div class="contact-grid">
            <a href="tel:+918655799952" class="btn btn-call">Call Dharmendra Ji</a>
            <a href="https://wa.me/919881152063" class="btn btn-wa">WhatsApp</a>
        </div>
    </div>
    """
    
    # यहाँ यह कोड पुरानी फाइल में डेटा जोड़ देगा
    with open("index.html", "a") as f:
        f.write(html_content)
    
    print("\033[1;32m[SUCCESS]: Website Updated with Premium Entry!\033[0m")

update_website()
