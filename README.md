# 🍴 Savory Spot — RAG Restaurant Chatbot

> A smart, interactive restaurant assistant powered by **Groq LLaMA 3.3**, **FAISS Semantic Search**, and **Streamlit** — built with RAG (Retrieval Augmented Generation) technology.

---

## 📸 App Preview

```
┌─────────────────────────────────────────────────────────┐
│  🍽️  Savory Spot — Virtual Restaurant Assistant         │
│─────────────────────────────────────────────────────────│
│  💬 Chat  │  📖 Full Menu  │  🛒 Order Builder  │  ℹ️  │
│─────────────────────────────────────────────────────────│
│                                                         │
│  🍴  Welcome! Ask about menu, hours, delivery...        │
│                                                         │
│  📚 Source: 🍝 Main Course ● 🥗 Appetizers             │
│  🟢 Confidence: High                                    │
│  💡 You might also ask: [🍷 Drinks] [🍰 Desserts]      │
│                                                         │
│  [ Ask anything about the restaurant...     ]  Send     │
└─────────────────────────────────────────────────────────┘
```

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| ⚡ Instant FAQ Answers | Common questions (WiFi, hours, parking) answered instantly — no AI call needed |
| 🔍 Semantic Search | FAISS vector search finds the most relevant knowledge chunks |
| 📚 Source Badges | Every answer shows exactly where the info came from |
| 🟢 Confidence Score | High / Medium / Low confidence shown on every answer |
| 💡 Follow-up Suggestions | Clickable chips after every answer to explore related topics |
| 📖 Menu Explorer | Browse full menu with search + Vegetarian / Vegan / GF filters |
| 🛒 Order Builder | Add items, adjust qty, see running total, send order to chat |
| ⌨️ Typing Animation | Replies stream character by character like a real person typing |
| 👍👎 Feedback Buttons | Rate every answer — helpful or not |
| 📥 Export Chat | Download full conversation as a `.txt` file |
| 📊 Session Stats | Track total questions asked and instant answers used |
| 🗑️ Clear Chat | Reset conversation any time from the sidebar |

---

## 📁 Project Files

```
Savory_Spot_Chatbot/
│
├── app.py               ← Main Streamlit app (run this file)
├── restaurant_data.py   ← All restaurant knowledge, menu, FAQs
├── requirements.txt     ← Required Python libraries
└── README.md            ← This file
```

### What Each File Does

**`app.py`**
- Complete Streamlit web interface
- Premium gold/dark theme
- 4 tabs: Chat, Full Menu, Order Builder, How It Works
- Sidebar with quick questions, cart preview, session stats, export

**`restaurant_data.py`**
- `restaurant_chunks` — 15 knowledge chunks (menu, hours, services, policy, etc.)
- `MENU_ITEMS` — Structured menu for Menu Explorer and Order Builder
- `FAQ_PAIRS` — 20 instant answers for common questions
- `FOLLOW_UP_SUGGESTIONS` — Topic-aware clickable suggestions

**`requirements.txt`**
- All pip libraries needed to run the project

---

## 🚀 How to Run

### Step 1 — Install Required Libraries

```bash
pip install -r requirements.txt
```

Or install one by one:

```bash
pip install streamlit
pip install groq==0.13.1
pip install sentence-transformers
pip install faiss-cpu
pip install numpy
pip install httpx==0.27.0
```

> ✅ If any says "already installed" — that's fine, skip it.

---

### Step 2 — Get Your Groq API Key

1. Go to 👉 [https://console.groq.com](https://console.groq.com)
2. Sign up (free) → API Keys → Create Key
3. Copy your key

---

### Step 3 — Add Your API Key

Create a file called `.streamlit/secrets.toml` inside your project folder:

```
Savory_Spot_Chatbot/
├── .streamlit/
│   └── secrets.toml     ← Create this file
├── app.py
...
```

Inside `secrets.toml`, write:

```toml
GROQ_API_KEY = "your_actual_api_key_here"
```

---

### Step 4 — Put All Files in One Folder

Make sure all files are in the same folder:

```
D:\LangChain\Savory_Spot_Chatbot\
    ├── .streamlit\
    │   └── secrets.toml
    ├── app.py
    ├── restaurant_data.py
    ├── requirements.txt
    └── README.md
```

---

### Step 5 — Run the App

```bash
cd D:\LangChain\Savory_Spot_Chatbot
streamlit run app.py
```

Then open your browser at:

```
http://localhost:8501
```

---

## 🧠 How RAG Works (Simple Explanation)

```
User asks: "Do you have vegetarian pasta?"
              │
              ▼
    ⚡ Step 1: FAQ Check
    (Is this a known instant question? No → continue)
              │
              ▼
    🔍 Step 2: Semantic Search (FAISS)
    ┌──────────────────────────────────────┐
    │ Question converted to a vector       │
    │ Matched against knowledge base       │
    │ Top 3 most relevant chunks found     │
    └──────────────────────────────────────┘
              │
              ▼
    🤖 Step 3: Groq LLaMA 3.3 called
    (Only those 3 chunks + question sent)
              │
              ▼
    💬 Answer shown with:
       📚 Source badges
       🟢 Confidence score
       💡 Follow-up suggestions
```

**Why RAG is better than a regular chatbot:**

| Regular Chatbot | RAG Chatbot |
|-----------------|-------------|
| Makes up answers ❌ | Only answers from real restaurant data ✅ |
| No source shown ❌ | Source badges on every answer ✅ |
| Sends everything to AI (slow) ❌ | Sends only relevant parts (fast) ✅ |
| Can't be updated easily ❌ | Just edit `restaurant_data.py` ✅ |

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.11 |
| UI Framework | Streamlit |
| LLM | Groq API — LLaMA 3.3 70B Versatile |
| Embeddings | sentence-transformers `all-MiniLM-L6-v2` |
| Vector Search | FAISS (Facebook AI Similarity Search) |

---

## 📖 Restaurant Knowledge Base

The chatbot knows about **15 topics**:

| # | Topic | What It Covers |
|---|-------|----------------|
| 1 | 🥗 Appetizers | Full starter menu with prices |
| 2 | 🍝 Main Courses | Full main menu with prices |
| 3 | 🍰 Desserts | Full dessert menu with prices |
| 4 | 🍷 Drinks | Juices, coffee, wines, mocktails |
| 5 | 🕐 Opening Hours | Daily hours, holidays, kitchen close time |
| 6 | 📶 Services | WiFi, parking, seating, loyalty |
| 7 | 💳 Special Offers | Happy hour, student discount, loyalty program |
| 8 | 📋 Reservations | Booking policy, deposits, cancellation |
| 9 | 🚗 Delivery | Zones, fees, hours, takeaway |
| 10 | 🌱 Dietary Info | Vegan, vegetarian, GF, halal, allergens |
| 11 | 🎉 Private Events | Venue hire, corporate, birthday packages |
| 12 | 🌟 Chef's Specials | Seasonal dishes, tasting menu |
| 13 | 💰 Payment | Cards, tips, service charge, bill split |
| 14 | 👨‍🍳 Our Team | Head Chef Marco Rossi, Pastry Chef Laila Ahmed |
| 15 | 🏠 About Us | Story, address, contact, social media |

---

## ⚡ FAQ Instant Answers (No AI Needed)

These questions are answered instantly without calling the LLM:

- `"WiFi password"` → Network + password shown immediately
- `"Opening hours"` → Full schedule shown
- `"Where are you"` → Address shown
- `"Delivery fee"` → Fee + minimum order shown
- `"Happy hour"` → Times and discount shown
- `"Student discount"` → Percentage shown
- `"Parking"` → Parking info shown
- `"Is food halal"` → Halal info shown
- `"Vegan options"` → Lists vegan dishes
- `"Birthday"` → Birthday treat and packages shown

---

## ❓ Troubleshooting

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError: streamlit` | Run `pip install streamlit` |
| `ModuleNotFoundError: faiss` | Run `pip install faiss-cpu` |
| `ModuleNotFoundError: restaurant_data` | All files must be in the same folder |
| `AuthenticationError` from Groq | Check your API key in `secrets.toml` |
| Port already in use | Run `streamlit run app.py --server.port 8502` |
| Slow first load | Normal — embedding model downloads ~90MB once, then cached |
| White screen in browser | Wait 10 seconds and refresh |

---

## 📞 Restaurant Contact Info

| | |
|-|--|
| 📍 Address | 123 Gourmet Lane, Flavor Town |
| 📞 Phone | +1 (555) 310-9900 |
| 📧 Email | hello@savoryspot.com |
| 🌐 Website | savoryspot.com |
| 📸 Instagram | @savoryspot |

---

## 👨‍💻 Project Info

- **Built with:** Python + Streamlit + Groq + FAISS
- **Python version:** 3.11
- **Platform:** Windows (VS Code / Terminal)

---

*Made with ❤️ — Savory Spot Virtual Assistant*
