from django.shortcuts import render
import os
from django.conf import settings
product_details_data = {
    "Akiko Men Slippers": {
        "price": 699, "brand": "Akiko", "model": "Casual Slippers",
        "specs": "Synthetic sole, slip-on style",
        "features": "Lightweight, Comfortable, Durable",
        "rating": 4.1, "reviews": 250,
        "offers": "Flat 20% off", "availability": "In Stock",
        "delivery": "Delivery in 2-3 days",
        "description": "Comfortable everyday slippers designed for men."
    },
    "Apple Laptop": {
        "price": 95990, "brand": "Apple", "model": "MacBook Air M2, 13-inch",
        "specs": "8GB RAM, 256GB SSD, Liquid Retina Display",
        "features": "Lightweight, 18-hour battery, Touch ID",
        "rating": 4.8, "reviews": 1200,
        "offers": "No-cost EMI, Free delivery", "availability": "In Stock",
        "delivery": "Delivery in 2-3 days",
        "description": "Apple’s thinnest and lightest laptop."
    },
    "Apple Phone": {
        "price": 82900, "brand": "Apple", "model": "iPhone 16, 128GB",
        "specs": "6.1-inch OLED, A18 chip",
        "features": "Face ID, 5G, Dual Camera",
        "rating": 4.7, "reviews": 2500,
        "offers": "Exchange offer, Free delivery", "availability": "In Stock",
        "delivery": "Delivery in 1-2 days",
        "description": "Latest iPhone with advanced camera system."
    },
    "Apple Watch": {
        "price": 24900, "brand": "Apple", "model": "Watch SE 3",
        "specs": "44mm, GPS", "features": "Heart rate monitor, Waterproof",
        "rating": 4.6, "reviews": 1800,
        "offers": "Flat 5% off", "availability": "In Stock",
        "delivery": "Delivery in 2 days",
        "description": "Smartwatch with fitness tracking."
    },
    "Asus Laptop": {
        "price": 39990, "brand": "Asus", "model": "Vivobook 15",
        "specs": "Intel i5, 8GB RAM, 512GB SSD",
        "features": "Lightweight, Full HD Display",
        "rating": 4.5, "reviews": 800,
        "offers": "Bank offers available", "availability": "In Stock",
        "delivery": "Delivery in 3-4 days",
        "description": "Reliable laptop for students and professionals."
    },
    "Banarasi Pattu Lehenga": {
        "price": 3942, "brand": "Ethnic Wear", "model": "Banarasi Silk Lehenga",
        "specs": "Semi-stitched, Silk fabric",
        "features": "Traditional design, Embroidery work",
        "rating": 4.4, "reviews": 300,
        "offers": "Free blouse stitching", "availability": "In Stock",
        "delivery": "Delivery in 5-7 days",
        "description": "Elegant Banarasi silk lehenga."
    },
    "Cetaphil Facewash": {
        "price": 599, "brand": "Cetaphil", "model": "Gentle Skin Cleanser 250ml",
        "specs": "Suitable for sensitive skin",
        "features": "Soap-free, Dermatologist recommended",
        "rating": 4.6, "reviews": 1500,
        "offers": "Flat 5% off", "availability": "In Stock",
        "delivery": "Delivery in 2 days",
        "description": "Gentle cleanser that hydrates and soothes."
    },
    "Chanderi Cotton Saree": {
        "price": 3500, "brand": "Ethnic Wear", "model": "Chanderi Cotton Saree",
        "specs": "Cotton blend, 6.3m",
        "features": "Lightweight, Comfortable",
        "rating": 4.3, "reviews": 400,
        "offers": "Free shipping", "availability": "In Stock",
        "delivery": "Delivery in 4-5 days",
        "description": "Traditional Chanderi cotton saree."
    },
    "Himalaya Cream": {
        "price": 292, "brand": "Himalaya", "model": "Natural Glow Cream 100g",
        "specs": "Herbal ingredients",
        "features": "Brightens skin, Paraben-free",
        "rating": 4.3, "reviews": 700,
        "offers": "Buy 2 get 1 free", "availability": "In Stock",
        "delivery": "Delivery in 2-3 days",
        "description": "Herbal cream that nourishes skin."
    },
    "FacesCanada Makeup Kit": {
        "price": 927, "brand": "FacesCanada", "model": "Complete Makeup Kit",
        "specs": "Includes foundation, lipstick, eyeliner",
        "features": "Dermatologically tested, Long-lasting",
        "rating": 4.2, "reviews": 600,
        "offers": "Flat 15% off", "availability": "In Stock",
        "delivery": "Delivery in 2-3 days",
        "description": "All-in-one makeup kit."
    },
    "Fastrack Watch": {
        "price": 2499, "brand": "Fastrack", "model": "Analog Watch",
        "specs": "Leather strap, Quartz movement",
        "features": "Water resistant",
        "rating": 4.2, "reviews": 500,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 2 days",
        "description": "Trendy and stylish watch."
    },
    "Frock": {
        "price": 989, "brand": "Fashion Wear", "model": "Girls Party Frock",
        "specs": "Polyester blend",
        "features": "Lightweight, Stylish",
        "rating": 4.1, "reviews": 350,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 3 days",
        "description": "Cute frock for girls."
    },
    "Glass Bangles": {
        "price": 199, "brand": "Traditional", "model": "Glass Bangles Set",
        "specs": "24 pieces",
        "features": "Colorful, Durable",
        "rating": 4.0, "reviews": 200,
        "offers": "Buy 1 get 1 free", "availability": "In Stock",
        "delivery": "Delivery in 2 days",
        "description": "Traditional glass bangles."
    },
    "Gold Bangles": {
        "price": 65000, "brand": "Jewellery", "model": "22K Gold Bangles",
        "specs": "22K gold, 2 pieces",
        "features": "Elegant design",
        "rating": 4.9, "reviews": 150,
        "offers": "Exchange offer", "availability": "In Stock",
        "delivery": "Delivery in 7 days",
        "description": "Premium gold bangles."
    },
    "Gold Jewellery": {
        "price": 85000, "brand": "Jewellery", "model": "Gold Necklace Set",
        "specs": "22K gold",
        "features": "Traditional design",
        "rating": 4.9, "reviews": 200,
        "offers": "Exchange offer", "availability": "In Stock",
        "delivery": "Delivery in 7 days",
        "description": "Elegant gold jewellery set."
    },
    "Wishcare Hair Serum": {
        "price": 499, "brand": "Wishcare", "model": "Hair Growth Serum",
        "specs": "100ml bottle",
        "features": "Strengthens hair, Paraben-free",
        "rating": 4.3, "reviews": 500,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 2 days",
        "description": "Nourishing hair serum."
    },
    "Half Lehenge Saree": {
        "price": 4200, "brand": "Ethnic Wear", "model": "Half Saree Lehenga",
        "specs": "Silk blend",
        "features": "Traditional design",
        "rating": 4.4, "reviews": 300,
        "offers": "Free blouse stitching", "availability": "In Stock",
        "delivery": "Delivery in 5-7 days",
        "description": "Elegant half lehenga saree."
    },
        "Heels": {
        "price": 1299, "brand": "Fashion Wear", "model": "Women’s High Heels",
        "specs": "Synthetic leather",
        "features": "Stylish, Comfortable",
        "rating": 4.2, "reviews": 500,
        "offers": "Flat 15% off", "availability": "In Stock",
        "delivery": "Delivery in 3 days",
        "description": "Trendy high heels for women."
    },
    "Hp Laptop": {
        "price": 65990, "brand": "HP", "model": "Pavilion 14",
        "specs": "Intel i7, 16GB RAM, 512GB SSD",
        "features": "Lightweight, Full HD Display",
        "rating": 4.6, "reviews": 900,
        "offers": "No-cost EMI", "availability": "In Stock",
        "delivery": "Delivery in 3-4 days",
        "description": "Powerful HP laptop for professionals."
    },
    "Hyphen Serum": {
        "price": 599, "brand": "Hyphen", "model": "Vitamin C Serum",
        "specs": "30ml bottle",
        "features": "Brightens skin, Paraben-free",
        "rating": 4.4, "reviews": 600,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 2 days",
        "description": "Skin serum for glowing complexion."
    },
    "JBL Buds": {
        "price": 3999, "brand": "JBL", "model": "Wireless Earbuds",
        "specs": "Bluetooth 5.2, 20hr battery",
        "features": "Noise cancellation, Waterproof",
        "rating": 4.5, "reviews": 1200,
        "offers": "Flat 5% off", "availability": "In Stock",
        "delivery": "Delivery in 2 days",
        "description": "Premium wireless earbuds."
    },
    "Kanjivaram Silk Saree": {
        "price": 9500, "brand": "Ethnic Wear", "model": "Kanjivaram Silk Saree",
        "specs": "Silk, 6.3m",
        "features": "Traditional design",
        "rating": 4.7, "reviews": 400,
        "offers": "Free blouse stitching", "availability": "In Stock",
        "delivery": "Delivery in 5-7 days",
        "description": "Elegant Kanjivaram silk saree."
    },
    "Long Dress": {
        "price": 1999, "brand": "Fashion Wear", "model": "Women’s Long Dress",
        "specs": "Polyester blend",
        "features": "Stylish, Comfortable",
        "rating": 4.3, "reviews": 500,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 3 days",
        "description": "Trendy long dress for women."
    },
    "Men Dress": {
        "price": 1499, "brand": "Fashion Wear", "model": "Men’s Formal Dress",
        "specs": "Cotton blend",
        "features": "Comfortable, Stylish",
        "rating": 4.2, "reviews": 400,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 3 days",
        "description": "Formal dress for men."
    },
    "Men Hoodie": {
        "price": 1699, "brand": "Fashion Wear", "model": "Men’s Hoodie",
        "specs": "Cotton blend",
        "features": "Warm, Comfortable",
        "rating": 4.4, "reviews": 600,
        "offers": "Flat 15% off", "availability": "In Stock",
        "delivery": "Delivery in 3 days",
        "description": "Casual hoodie for men."
    },
    "Men Pant": {
        "price": 1299, "brand": "Fashion Wear", "model": "Men’s Formal Pants",
        "specs": "Cotton blend",
        "features": "Comfortable, Stylish",
        "rating": 4.2, "reviews": 500,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 3 days",
        "description": "Formal pants for men."
    },
    "Men Shirt": {
        "price": 999, "brand": "Fashion Wear", "model": "Men’s Shirt",
        "specs": "Cotton blend",
        "features": "Comfortable, Stylish",
        "rating": 4.3, "reviews": 600,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 3 days",
        "description": "Casual shirt for men."
    },
    "Men Sneakers": {
        "price": 2499, "brand": "Fashion Wear", "model": "Men’s Sneakers",
        "specs": "Rubber sole",
        "features": "Lightweight, Comfortable",
        "rating": 4.4, "reviews": 700,
        "offers": "Flat 15% off", "availability": "In Stock",
        "delivery": "Delivery in 3 days",
        "description": "Trendy sneakers for men."
    },
    "Men Tshirt": {
        "price": 699, "brand": "Fashion Wear", "model": "Men’s T-shirt",
        "specs": "Cotton blend",
        "features": "Comfortable, Stylish",
        "rating": 4.2, "reviews": 500,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 3 days",
        "description": "Casual T-shirt for men."
    },
    "MidNight Eye Makeup": {
        "price": 899, "brand": "Cosmetics", "model": "Eye Makeup Kit",
        "specs": "Includes eyeliner, eyeshadow",
        "features": "Long-lasting, Dermatologically tested",
        "rating": 4.3, "reviews": 400,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 2 days",
        "description": "Eye makeup kit for parties."
    },
    "Noise Watch": {
        "price": 2999, "brand": "Noise", "model": "Smartwatch",
        "specs": "Bluetooth, Heart rate monitor",
        "features": "Waterproof, Fitness tracking",
        "rating": 4.4, "reviews": 800,
        "offers": "Flat 5% off", "availability": "In Stock",
        "delivery": "Delivery in 2 days",
        "description": "Smartwatch with fitness features."
    },
    "Oppo Phone": {
        "price": 22990, "brand": "Oppo", "model": "Oppo Reno 11",
        "specs": "6.5-inch AMOLED, 128GB storage",
        "features": "Fast charging, Dual camera",
        "rating": 4.3, "reviews": 1000,
        "offers": "Exchange offer", "availability": "In Stock",
        "delivery": "Delivery in 2-3 days",
        "description": "Stylish Oppo smartphone."
    },
    "Oxidized Jewellery": {
        "price": 799, "brand": "Jewellery", "model": "Oxidized Necklace Set",
        "specs": "Metal alloy",
        "features": "Traditional design",
        "rating": 4.2, "reviews": 300,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 3 days",
        "description": "Oxidized jewellery set."
    },
    "Plum BodyLotion": {
        "price": 499, "brand": "Plum", "model": "Moisturizing Body Lotion",
        "specs": "200ml bottle",
        "features": "Hydrating, Paraben-free",
        "rating": 4.4, "reviews": 500,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 2 days",
        "description": "Moisturizing body lotion."
    },
        "Samsung Phone": {
        "price": 28990, "brand": "Samsung", "model": "Galaxy A55",
        "specs": "6.6-inch AMOLED, 128GB storage",
        "features": "Fast charging, Triple camera",
        "rating": 4.4, "reviews": 1200,
        "offers": "Exchange offer", "availability": "In Stock",
        "delivery": "Delivery in 2-3 days",
        "description": "Affordable Samsung smartphone with premium features."
    },
    "Samsung Tv": {
        "price": 54990, "brand": "Samsung", "model": "Smart LED TV 55-inch",
        "specs": "4K UHD, HDR",
        "features": "Smart apps, Voice control",
        "rating": 4.5, "reviews": 900,
        "offers": "No-cost EMI", "availability": "In Stock",
        "delivery": "Delivery in 5 days",
        "description": "Smart 4K TV with vibrant display."
    },
    "Silver Bangles": {
        "price": 4500, "brand": "Jewellery", "model": "Sterling Silver Bangles",
        "specs": "92.5 silver, 2 pieces",
        "features": "Elegant design",
        "rating": 4.6, "reviews": 300,
        "offers": "Flat 5% off", "availability": "In Stock",
        "delivery": "Delivery in 5 days",
        "description": "Beautiful sterling silver bangles."
    },
    "Silver Jewellery": {
        "price": 6500, "brand": "Jewellery", "model": "Silver Necklace Set",
        "specs": "92.5 silver",
        "features": "Traditional design",
        "rating": 4.5, "reviews": 400,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 5 days",
        "description": "Elegant silver jewellery set."
    },
    "Sony Tv": {
        "price": 60990, "brand": "Sony", "model": "Bravia 55-inch Smart TV",
        "specs": "4K UHD, HDR",
        "features": "Smart apps, Dolby Audio",
        "rating": 4.6, "reviews": 800,
        "offers": "No-cost EMI", "availability": "In Stock",
        "delivery": "Delivery in 5 days",
        "description": "Premium Sony Bravia smart TV."
    },
    "Straight Kurta Set": {
        "price": 2200, "brand": "Ethnic Wear", "model": "Women’s Kurta Set",
        "specs": "Cotton blend",
        "features": "Comfortable, Stylish",
        "rating": 4.3, "reviews": 500,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 3 days",
        "description": "Elegant kurta set for women."
    },
    "Tissue Silk Saree": {
        "price": 4800, "brand": "Ethnic Wear", "model": "Tissue Silk Saree",
        "specs": "Silk blend, 6.3m",
        "features": "Traditional design",
        "rating": 4.4, "reviews": 400,
        "offers": "Free blouse stitching", "availability": "In Stock",
        "delivery": "Delivery in 5-7 days",
        "description": "Elegant tissue silk saree."
    },
    "Titan Watch": {
        "price": 5500, "brand": "Titan", "model": "Analog Watch",
        "specs": "Leather strap, Quartz movement",
        "features": "Water resistant",
        "rating": 4.5, "reviews": 600,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 2 days",
        "description": "Premium Titan watch."
    },
    "Women Western Dress": {
        "price": 1899, "brand": "Fashion Wear", "model": "Western Dress",
        "specs": "Polyester blend",
        "features": "Stylish, Comfortable",
        "rating": 4.3, "reviews": 500,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 3 days",
        "description": "Trendy western dress for women."
    },
    "Women Adidas Shoe": {
        "price": 3299, "brand": "Adidas", "model": "Women’s Running Shoes",
        "specs": "Rubber sole",
        "features": "Lightweight, Comfortable",
        "rating": 4.5, "reviews": 700,
        "offers": "Flat 15% off", "availability": "In Stock",
        "delivery": "Delivery in 3 days",
        "description": "Adidas running shoes for women."
    },
    "Women Pant": {
        "price": 1199, "brand": "Fashion Wear", "model": "Women’s Pants",
        "specs": "Cotton blend",
        "features": "Comfortable, Stylish",
        "rating": 4.2, "reviews": 400,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 3 days",
        "description": "Casual pants for women."
    },
    "Women Shirt": {
        "price": 999, "brand": "Fashion Wear", "model": "Women’s Shirt",
        "specs": "Cotton blend",
        "features": "Comfortable, Stylish",
        "rating": 4.3, "reviews": 500,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 3 days",
        "description": "Casual shirt for women."
    },
    "Women Slippers": {
        "price": 799, "brand": "Fashion Wear", "model": "Women’s Slippers",
        "specs": "Synthetic sole",
        "features": "Lightweight, Comfortable",
        "rating": 4.2, "reviews": 400,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 3 days",
        "description": "Casual slippers for women."
    },
    "Women Top": {
        "price": 899, "brand": "Fashion Wear", "model": "Women’s Top",
        "specs": "Cotton blend",
        "features": "Comfortable, Stylish",
        "rating": 4.3, "reviews": 500,
        "offers": "Flat 10% off", "availability": "In Stock",
        "delivery": "Delivery in 3 days",
        "description": "Casual top for women."
    },
}
from django.shortcuts import render
import os
from django.conf import settings

# your product_details_data dictionary with all 50 products goes here

def home(request):
    image_folder = os.path.join(settings.BASE_DIR, 'static/images')
    image_files = os.listdir(image_folder)

    products = []
    for i, image in enumerate(image_files):
        name = image.split('.')[0].title()
        details = product_details_data.get(name, {"price": 1000, "description": "No details available"})
        products.append({
            "id": i+1,
            "name": name,
            "price": details["price"],
            "image": "images/" + image,
            "description": details.get("description", ""),
        })

    return render(request, 'home.html', {'products': products})


def product_details(request, id):
    image_folder = os.path.join(settings.BASE_DIR, 'static/images')
    image_files = os.listdir(image_folder)

    products = []
    for i, image in enumerate(image_files):
        name = image.split('.')[0].title()
        details = product_details_data.get(name, {"price": 1000, "description": "No details available"})
        products.append({
            "id": i+1,
            "name": name,
            "price": details["price"],
            "image": "images/" + image,
            "description": details.get("description", ""),
            "brand": details.get("brand", ""),
            "model": details.get("model", ""),
            "specs": details.get("specs", ""),
            "features": details.get("features", ""),
            "rating": details.get("rating", ""),
            "reviews": details.get("reviews", ""),
            "offers": details.get("offers", ""),
            "availability": details.get("availability", ""),
            "delivery": details.get("delivery", "")
        })
# Extra pages
def contact(request):
    return render(request, 'contact.html')

def about(request):
    return render(request, 'about.html')

def signup(request):
    return render(request, 'signup.html')

def login_view(request):
    return render(request, 'login.html')

# Dashboards (all use one template with role context)
def vendor_login(request):
    return render(request, 'dashboard.html', {'role': 'Vendor'})

def customer_login(request):
    return render(request, 'dashboard.html', {'role': 'Customer'})

def admin_login(request):
    return render(request, 'dashboard.html', {'role': 'Admin'})
    