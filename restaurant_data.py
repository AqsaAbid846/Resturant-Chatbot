# =============================================================================
# restaurant_data.py — Knowledge base for Savory Spot
# =============================================================================

restaurant_chunks = [
    # Menu: Appetizers
    "APPETIZERS:\n- Garlic Bread: Toasted bread with garlic butter. Price: $5\n- Bruschetta: Grilled bread with tomato, basil, and olive oil. Price: $7\n- Stuffed Mushrooms: Mushrooms stuffed with cheese and herbs. Price: $8\n- Spring Rolls: Crispy vegetable rolls with sweet chili dip. Price: $7\n- Soup of the Day: Ask your server. Price: $6",

    # Menu: Main Courses
    "MAIN COURSES:\n- Grilled Salmon: Served with lemon butter sauce and veggies. Price: $18\n- Ribeye Steak: 10oz steak with mashed potatoes. Price: $22\n- Veggie Pasta: Penne pasta with seasonal vegetables in creamy sauce. Price: $15\n- BBQ Chicken: Grilled chicken with BBQ glaze and coleslaw. Price: $16\n- Lamb Chops: Herb-marinated lamb with roasted potatoes. Price: $24",

    # Menu: Desserts
    "DESSERTS:\n- Chocolate Lava Cake: Warm chocolate cake with molten center. Price: $8\n- Cheesecake: Classic New York style cheesecake. Price: $7\n- Fruit Tart: Seasonal fruits on a buttery crust. Price: $6\n- Ice Cream: Vanilla, Chocolate, Strawberry. Price: $5\n- Tiramisu: Classic Italian dessert with espresso. Price: $8",

    # Drinks
    "DRINKS:\n- Soft Drinks: Coke, Sprite, Fanta. Price: $2\n- Fresh Juices: Orange, Apple, Carrot. Price: $4\n- Coffee & Tea: Espresso, Latte, Cappuccino, Green Tea. Price: $3-$5\n- Mocktails: Virgin Mojito, Strawberry Lemonade. Price: $5\n- Wines: House Red/White. Price: $9 per glass\n- Mineral Water: Still or Sparkling. Price: $2",

    # Opening Hours and Location
    "OPENING HOURS & LOCATION:\n- Monday to Friday: 11:00 AM - 10:00 PM\n- Saturday & Sunday: 10:00 AM - 11:00 PM\n- Kitchen closes 30 minutes before closing time\n- Public Holidays: 12:00 PM - 9:00 PM\n- Address: 123 Gourmet Lane, Flavor Town\n- Phone: +1 (555) 310-9900\n- Email: hello@savoryspot.com",

    # Services
    "SERVICES:\n- Free WiFi available (Password: SavorySpot2024)\n- Outdoor seating and private dining rooms\n- Catering for events and parties\n- Online ordering & delivery within 5 miles\n- Loyalty program for frequent diners\n- Wheelchair accessible entrance\n- Free parking available nearby",

    # Special Offers
    "SPECIAL OFFERS & LOYALTY:\n- Happy Hour: 4 PM - 6 PM, 20% off all drinks\n- Weekend Brunch Combo: Main + Drink + Dessert for $25\n- Seasonal Menu: Pumpkin spice dishes available in October\n- Student Discount: 10% off with valid student ID\n- Loyalty Program: Earn 1 point per $1 spent, redeem 100 points for $10 off\n- Birthday Treat: Free dessert on your birthday",

    # Reservation & Ordering Policy
    "RESERVATIONS & ORDERING:\n- Reservations accepted via phone or website\n- Walk-ins welcome based on availability\n- Online orders processed within 30 minutes\n- Cancellations accepted up to 2 hours in advance\n- Large group bookings (8+) require a deposit\n- Takeaway orders available during all opening hours",

    # Delivery Info
    "DELIVERY INFORMATION:\n- Delivery available within 5 miles radius\n- Delivery fee: $3 for orders under $30, free above $30\n- Minimum order for delivery: $15\n- Estimated delivery time: 30-45 minutes\n- Delivery hours: Same as opening hours\n- Packaging: Eco-friendly containers used",

    # Dietary Info
    "DIETARY & ALLERGEN INFORMATION:\n- Vegetarian options available (marked with 🌱)\n- Vegan dishes: Veggie Pasta (request vegan sauce), Fruit Tart, Spring Rolls\n- Gluten-free options available on request\n- Halal-certified meat used\n- Nut-free dishes available — please inform staff\n- Full allergen menu available on request",

    # Private Events
    "PRIVATE EVENTS & CATERING:\n- Private dining room available for up to 30 guests\n- Corporate lunch/dinner packages available\n- Birthday party packages from $25 per person\n- Full venue hire available for up to 100 guests\n- Custom menus available for events\n- Contact: hello@savoryspot.com or call +1 (555) 310-9900",

    # Staff & Ambience
    "STAFF & AMBIENCE:\n- Friendly and professional staff\n- Cozy, modern interior with warm lighting\n- Background music: jazz and acoustic\n- Family-friendly environment\n- Pet-friendly outdoor seating\n- Head Chef: Chef Marco Rossi (15 years experience)\n- Pastry Chef: Chef Laila Ahmed",

    # Payment & Policies
    "PAYMENT & SERVICE:\n- Accepted payments: Cash, Visa, Mastercard, Apple Pay, Google Pay\n- Service charge: 10% added for groups of 6 or more\n- Bill splitting available\n- Tipping: Optional but appreciated\n- Receipts available via email on request",

    # Chef's Specials
    "CHEF'S SPECIALS:\n- Truffle Risotto: Creamy arborio rice with black truffle. Price: $26\n- Pan-Seared Duck Breast: With cherry jus and roasted beets. Price: $28\n- 5-Course Tasting Menu: Available Friday & Saturday evenings. Price: $65 per person\n- Must be pre-booked 24 hours in advance for tasting menu",

    # About Us
    "ABOUT SAVORY SPOT:\n- Founded in 2018 by Chef Marco Rossi and partner Laila Ahmed\n- Award-winning restaurant in Flavor Town\n- Philosophy: Fresh, locally-sourced ingredients cooked with passion\n- Instagram: @savoryspot\n- Website: savoryspot.com\n- We believe every meal should be a memorable experience 🍴",
]

# ── MENU ITEMS (Structured for Menu Explorer & Order Builder) ─────────────────
MENU_ITEMS = [
    # Appetizers
    {"id": 1, "category": "Appetizers", "name": "Garlic Bread", "price": 5, "veg": True, "vegan": False, "gf": False, "description": "Toasted bread with garlic butter"},
    {"id": 2, "category": "Appetizers", "name": "Bruschetta", "price": 7, "veg": True, "vegan": True, "gf": False, "description": "Grilled bread with tomato, basil, olive oil"},
    {"id": 3, "category": "Appetizers", "name": "Stuffed Mushrooms", "price": 8, "veg": True, "vegan": False, "gf": True, "description": "Mushrooms stuffed with cheese and herbs"},
    {"id": 4, "category": "Appetizers", "name": "Spring Rolls", "price": 7, "veg": True, "vegan": True, "gf": False, "description": "Crispy vegetable rolls with sweet chili dip"},
    {"id": 5, "category": "Appetizers", "name": "Soup of the Day", "price": 6, "veg": False, "vegan": False, "gf": True, "description": "Ask your server for today's soup"},

    # Main Courses
    {"id": 6, "category": "Main Course", "name": "Grilled Salmon", "price": 18, "veg": False, "vegan": False, "gf": True, "description": "With lemon butter sauce and veggies"},
    {"id": 7, "category": "Main Course", "name": "Ribeye Steak", "price": 22, "veg": False, "vegan": False, "gf": True, "description": "10oz steak with mashed potatoes"},
    {"id": 8, "category": "Main Course", "name": "Veggie Pasta", "price": 15, "veg": True, "vegan": False, "gf": False, "description": "Penne with seasonal vegetables, creamy sauce"},
    {"id": 9, "category": "Main Course", "name": "BBQ Chicken", "price": 16, "veg": False, "vegan": False, "gf": True, "description": "Grilled chicken with BBQ glaze and coleslaw"},
    {"id": 10, "category": "Main Course", "name": "Lamb Chops", "price": 24, "veg": False, "vegan": False, "gf": True, "description": "Herb-marinated lamb with roasted potatoes"},

    # Desserts
    {"id": 11, "category": "Desserts", "name": "Chocolate Lava Cake", "price": 8, "veg": True, "vegan": False, "gf": False, "description": "Warm chocolate cake with molten center"},
    {"id": 12, "category": "Desserts", "name": "Cheesecake", "price": 7, "veg": True, "vegan": False, "gf": False, "description": "Classic New York style cheesecake"},
    {"id": 13, "category": "Desserts", "name": "Fruit Tart", "price": 6, "veg": True, "vegan": True, "gf": False, "description": "Seasonal fruits on a buttery crust"},
    {"id": 14, "category": "Desserts", "name": "Ice Cream", "price": 5, "veg": True, "vegan": False, "gf": True, "description": "Vanilla, Chocolate, or Strawberry"},
    {"id": 15, "category": "Desserts", "name": "Tiramisu", "price": 8, "veg": True, "vegan": False, "gf": False, "description": "Classic Italian dessert with espresso"},

    # Drinks
    {"id": 16, "category": "Drinks", "name": "Soft Drink", "price": 2, "veg": True, "vegan": True, "gf": True, "description": "Coke, Sprite, or Fanta"},
    {"id": 17, "category": "Drinks", "name": "Fresh Juice", "price": 4, "veg": True, "vegan": True, "gf": True, "description": "Orange, Apple, or Carrot"},
    {"id": 18, "category": "Drinks", "name": "Coffee / Tea", "price": 4, "veg": True, "vegan": False, "gf": True, "description": "Espresso, Latte, Cappuccino, Green Tea"},
    {"id": 19, "category": "Drinks", "name": "Mocktail", "price": 5, "veg": True, "vegan": True, "gf": True, "description": "Virgin Mojito or Strawberry Lemonade"},
    {"id": 20, "category": "Drinks", "name": "House Wine", "price": 9, "veg": True, "vegan": False, "gf": True, "description": "Red or White per glass"},

    # Chef's Specials
    {"id": 21, "category": "Chef's Specials", "name": "Truffle Risotto", "price": 26, "veg": True, "vegan": False, "gf": True, "description": "Creamy arborio rice with black truffle"},
    {"id": 22, "category": "Chef's Specials", "name": "Pan-Seared Duck Breast", "price": 28, "veg": False, "vegan": False, "gf": True, "description": "With cherry jus and roasted beets"},
    {"id": 23, "category": "Chef's Specials", "name": "5-Course Tasting Menu", "price": 65, "veg": False, "vegan": False, "gf": False, "description": "Fri & Sat evenings only — pre-book required"},
]

# ── FAQ INSTANT ANSWERS ───────────────────────────────────────────────────────
FAQ_PAIRS = [
    (["wifi", "wi-fi", "password", "internet"], "📶 WiFi Network: **SavorySpot_Guest** | Password: **SavorySpot2024** — Enjoy free WiFi! 😊"),
    (["hours", "opening", "open", "close", "timing"], "🕐 We're open **Mon–Fri: 11AM–10PM** | **Sat–Sun: 10AM–11PM** | Kitchen closes 30 min before. Public holidays: 12PM–9PM."),
    (["address", "location", "where", "find you"], "📍 We're at **123 Gourmet Lane, Flavor Town** | 📞 +1 (555) 310-9900 | 📧 hello@savoryspot.com"),
    (["delivery", "deliver", "home delivery"], "🚗 Delivery within **5 miles** | Fee: $3 under $30, FREE above $30 | Min order: $15 | ETA: 30–45 mins"),
    (["happy hour", "discount drinks", "offer on drinks"], "🍷 Happy Hour: **4 PM – 6 PM daily** | 20% OFF all drinks! Come early! 🎉"),
    (["student", "student discount"], "🎓 Student Discount: **10% off** with a valid student ID — just show it to your server!"),
    (["parking", "car park", "park"], "🚗 **Free parking** available nearby. Ask staff for directions to the nearest lot."),
    (["dress code", "dress", "what to wear"], "👔 We have a **smart casual dress code**. No sportswear please. Come comfortable and stylish!"),
    (["halal", "halal food"], "✅ Yes! We use **Halal-certified meat** in all our dishes. Enjoy with confidence! 🌙"),
    (["vegan", "plant based", "vegan options"], "🌱 Vegan options: Bruschetta, Spring Rolls, Veggie Pasta (vegan sauce on request), Fruit Tart"),
    (["vegetarian", "veg", "no meat"], "🥗 Vegetarian dishes include: Garlic Bread, Bruschetta, Stuffed Mushrooms, Veggie Pasta, all Desserts, and more!"),
    (["gluten", "gluten free", "gf"], "🌾 Gluten-free options available! Items marked GF on our menu. Please inform your server about allergies."),
    (["reservation", "book", "booking", "table"], "📋 Reservations via phone or website. Walk-ins welcome! Groups of 8+ require a deposit. Cancel 2 hours before."),
    (["loyalty", "points", "rewards"], "⭐ Loyalty Program: Earn **1 point per $1** spent. Redeem **100 points = $10 off**. Ask staff to sign up!"),
    (["birthday", "bday", "celebration"], "🎂 Free dessert on your birthday! Show valid ID. Birthday party packages from $25/person — book ahead!"),
    (["payment", "pay", "card", "cash"], "💳 We accept: Cash, Visa, Mastercard, Apple Pay, Google Pay. Bill splitting available!"),
    (["pet", "dog", "animal"], "🐾 Pets welcome in our **outdoor seating area**! Water bowls available on request 🐶"),
    (["private", "event", "venue hire", "corporate"], "🎉 Private room for up to 30 guests. Full venue hire for 100. Email hello@savoryspot.com for packages!"),
    (["takeaway", "take away", "take out", "pickup"], "🥡 Takeaway available during all opening hours. Order by phone or online at savoryspot.com"),
    (["chef", "who cooked", "kitchen"], "👨‍🍳 Head Chef: **Chef Marco Rossi** (15 yrs exp) | Pastry Chef: **Chef Laila Ahmed** — real talent in the kitchen! 🌟"),
]

# ── FOLLOW-UP SUGGESTIONS ─────────────────────────────────────────────────────
FOLLOW_UP_SUGGESTIONS = {
    "menu": ["🍝 Show main courses", "🍰 What desserts do you have?", "🥗 Vegetarian options?"],
    "hours": ["🚗 Do you deliver?", "📋 Can I make a reservation?", "📍 Where are you located?"],
    "delivery": ["🕐 What are your hours?", "💳 How can I pay?", "📞 What's your phone number?"],
    "offers": ["⭐ Tell me about the loyalty program", "🍷 When is happy hour?", "🎓 Student discount?"],
    "events": ["📋 How do I book?", "🎂 Birthday packages?", "💳 What payment do you accept?"],
    "default": ["🥗 What appetizers do you have?", "🍝 Show main courses", "🍰 Dessert menu?", "🕐 Opening hours?"],
}
