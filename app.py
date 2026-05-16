# =============================================================================
# app.py — Savory Spot RAG Chatbot (Advanced Premium Version)
# =============================================================================

# ── STEP 1: IMPORTS ───────────────────────────────────────────────────────────
import streamlit as st
import os
import numpy as np
import faiss
import time
from groq import Groq
from sentence_transformers import SentenceTransformer
from restaurant_data import restaurant_chunks, MENU_ITEMS, FAQ_PAIRS, FOLLOW_UP_SUGGESTIONS

# ── STEP 2: CONFIGURATION ─────────────────────────────────────────────────────
GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
GROQ_MODEL   = "llama-3.3-70b-versatile"
EMBED_MODEL  = "all-MiniLM-L6-v2"
TOP_K        = 3

# ── STEP 3: PAGE CONFIG ───────────────────────────────────────────────────────
st.set_page_config(
    page_title="Savory Spot 🍴",
    page_icon="🍽️",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ── STEP 4: PREMIUM CSS ───────────────────────────────────────────────────────
st.markdown("""
<style>
/* ── Background ── */
.stApp {
    background: linear-gradient(135deg, #2a1a00 0%, #3b2200 50%, #2a1a00 100%);
}

/* ── Headings ── */
h1, h2, h3 {
    color: #ffd700 !important;
    font-family: Georgia, serif;
}
h1 { text-align: center; }

/* ── General text ── */
p, .stMarkdown p, label, .stText {
    color: #ffffff !important;
    font-family: Georgia, serif;
    font-size: 16px !important;
}

/* ── Chat messages ── */
.stChatMessage {
    background: rgba(35, 18, 0, 0.97) !important;
    border: 2px solid #ffb84d !important;
    border-radius: 16px !important;
    margin-bottom: 10px !important;
    padding: 14px !important;
}
.stChatMessage p, .stChatMessage div,
.stChatMessage span, .stChatMessage .stMarkdown {
    color: #ffffff !important;
    font-size: 17px !important;
    font-weight: 600 !important;
    line-height: 1.8 !important;
}

/* ── Chat input ── */
.stChatInput textarea {
    background: #2a1a00 !important;
    color: #ffffff !important;
    font-size: 16px !important;
    font-weight: bold !important;
    border: 2px solid #ffb84d !important;
    border-radius: 12px !important;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: rgba(20, 8, 0, 0.98) !important;
}
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] li,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] label {
    color: #ffffff !important;
    font-weight: bold !important;
}
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #ffd700 !important;
}

/* ── Buttons ── */
.stButton button {
    background: linear-gradient(135deg, #ffb84d, #ffd700) !important;
    color: #000000 !important;
    font-weight: bold !important;
    font-size: 15px !important;
    border-radius: 10px !important;
    border: none !important;
    width: 100%;
    margin-bottom: 6px;
    transition: transform 0.1s;
}
.stButton button:hover { transform: scale(1.02); }

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(20, 8, 0, 0.8) !important;
    border-radius: 12px;
    padding: 4px;
}
.stTabs [data-baseweb="tab"] {
    color: #ffb84d !important;
    font-weight: bold !important;
    font-size: 15px !important;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #ffb84d, #ffd700) !important;
    color: #000000 !important;
    border-radius: 8px !important;
}

/* ── Metric cards ── */
[data-testid="stMetric"] {
    background: rgba(35, 18, 0, 0.9) !important;
    border: 1px solid #ffb84d !important;
    border-radius: 12px !important;
    padding: 10px !important;
}
[data-testid="stMetric"] label,
[data-testid="stMetricValue"] {
    color: #ffd700 !important;
}

/* ── Info/Success boxes ── */
.stInfo, .stSuccess {
    background: rgba(35, 18, 0, 0.9) !important;
    border-color: #ffb84d !important;
    color: #ffffff !important;
}

/* ── Divider ── */
hr { border-color: #ffb84d !important; }

/* ── Badge ── */
.badge {
    display: inline-block;
    background: linear-gradient(135deg, #ffb84d, #ffd700);
    color: #000;
    font-weight: bold;
    font-size: 12px;
    padding: 3px 10px;
    border-radius: 20px;
    margin: 2px;
}

/* ── Confidence bar ── */
.conf-high  { color: #00ff88 !important; font-weight: bold; }
.conf-med   { color: #ffb84d !important; font-weight: bold; }
.conf-low   { color: #ff6b6b !important; font-weight: bold; }

/* ── Menu card ── */
.menu-card {
    background: rgba(35, 18, 0, 0.95);
    border: 1px solid #ffb84d;
    border-radius: 12px;
    padding: 12px 16px;
    margin-bottom: 10px;
}
.menu-card .item-name { color: #ffd700; font-size: 17px; font-weight: bold; }
.menu-card .item-desc { color: #ffffff; font-size: 14px; }
.menu-card .item-price { color: #ffb84d; font-size: 16px; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

# ── STEP 5: LOAD MODELS & FAISS ───────────────────────────────────────────────
@st.cache_resource
def load_models_and_index():
    embedder = SentenceTransformer(EMBED_MODEL)
    embeddings = embedder.encode(
        restaurant_chunks,
        show_progress_bar=False,
        convert_to_numpy=True
    ).astype(np.float32)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)
    return embedder, index

with st.spinner("🍴 Preparing Savory Spot AI..."):
    embedder, faiss_index = load_models_and_index()

# ── STEP 6: GROQ CLIENT ───────────────────────────────────────────────────────
@st.cache_resource
def get_groq_client():
    return Groq(api_key=GROQ_API_KEY)

groq_client = get_groq_client()

# ── STEP 7: SYSTEM PROMPT ─────────────────────────────────────────────────────
SYSTEM_PROMPT = """
You are a warm, friendly restaurant assistant for Savory Spot restaurant.
Answer ONLY from the restaurant knowledge provided in the context.
If the question is unrelated to the restaurant, politely say you can only help with restaurant-related questions.
Use a warm, welcoming restaurant tone with relevant food emojis.
Keep answers concise but complete. Format prices clearly.
If asked about something not in the knowledge base, say you'll check with the team.
"""

# ── STEP 8: FAQ CHECK ─────────────────────────────────────────────────────────
def check_faq(question: str):
    q_lower = question.lower()
    for keywords, answer in FAQ_PAIRS:
        if any(kw in q_lower for kw in keywords):
            return answer
    return None

# ── STEP 9: SEMANTIC SEARCH ───────────────────────────────────────────────────
def retrieve_relevant_chunks(question: str, top_k: int = TOP_K):
    vector = embedder.encode([question], convert_to_numpy=True).astype(np.float32)
    distances, indices = faiss_index.search(vector, top_k)
    retrieved = []
    source_labels = []
    for i, dist in zip(indices[0], distances[0]):
        if i != -1:
            chunk = restaurant_chunks[i]
            retrieved.append(chunk)
            # Extract source label from first line
            label = chunk.split(":")[0].replace("#", "").strip()
            source_labels.append((label, float(dist)))
    context = "\n\n---\n\n".join(retrieved)
    return context, source_labels

# ── STEP 10: CONFIDENCE SCORE ─────────────────────────────────────────────────
def get_confidence(distances):
    if not distances:
        return "Low", "conf-low"
    avg_dist = sum(d for _, d in distances) / len(distances)
    if avg_dist < 0.5:
        return "🟢 High", "conf-high"
    elif avg_dist < 1.2:
        return "🟡 Medium", "conf-med"
    else:
        return "🔴 Low", "conf-low"

# ── STEP 11: FOLLOW-UP SUGGESTIONS ───────────────────────────────────────────
def get_follow_ups(question: str):
    q_lower = question.lower()
    if any(w in q_lower for w in ["menu", "food", "eat", "appetizer", "main", "dessert", "drink"]):
        return FOLLOW_UP_SUGGESTIONS["menu"]
    elif any(w in q_lower for w in ["hour", "open", "close", "time"]):
        return FOLLOW_UP_SUGGESTIONS["hours"]
    elif any(w in q_lower for w in ["deliver", "home", "takeaway"]):
        return FOLLOW_UP_SUGGESTIONS["delivery"]
    elif any(w in q_lower for w in ["offer", "discount", "happy", "student", "loyalty"]):
        return FOLLOW_UP_SUGGESTIONS["offers"]
    elif any(w in q_lower for w in ["event", "party", "venue", "book", "reserv"]):
        return FOLLOW_UP_SUGGESTIONS["events"]
    else:
        return FOLLOW_UP_SUGGESTIONS["default"]

# ── STEP 12: SESSION STATE INIT ───────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state["messages"] = []
if "quick_question" not in st.session_state:
    st.session_state["quick_question"] = None
if "cart" not in st.session_state:
    st.session_state["cart"] = {}
if "total_questions" not in st.session_state:
    st.session_state["total_questions"] = 0
if "instant_answers" not in st.session_state:
    st.session_state["instant_answers"] = 0
if "feedback" not in st.session_state:
    st.session_state["feedback"] = {}

# ── STEP 13: HEADER ───────────────────────────────────────────────────────────
st.markdown("# 🍴 Savory Spot")
st.markdown(
    "<p style='text-align:center; color:#ffb84d !important;'>Your Virtual Restaurant Assistant 🍽️</p>",
    unsafe_allow_html=True
)
st.divider()

# ── STEP 14: TABS ─────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs(["💬 Chat", "📖 Full Menu", "🛒 Order Builder", "ℹ️ How It Works"])

# ══════════════════════════════════════════════════════════════════════════════
# TAB 1: CHAT
# ══════════════════════════════════════════════════════════════════════════════
with tab1:

    # ── Show chat history ──────────────────────────────────────────────────
    for i, msg in enumerate(st.session_state["messages"]):
        avatar = "🍴" if msg["role"] == "assistant" else "🧑"
        with st.chat_message(msg["role"], avatar=avatar):
            st.markdown(msg["content"])

            # Source badges (only for assistant with sources)
            if msg["role"] == "assistant" and "sources" in msg:
                badge_html = " ".join([f'<span class="badge">📚 {s}</span>' for s in msg["sources"]])
                st.markdown(badge_html, unsafe_allow_html=True)

            # Confidence
            if msg["role"] == "assistant" and "confidence" in msg:
                conf_label, conf_class = msg["confidence"]
                st.markdown(
                    f'<span class="{conf_class}">Confidence: {conf_label}</span>',
                    unsafe_allow_html=True
                )

            # Feedback buttons (for assistant messages)
            if msg["role"] == "assistant" and i not in st.session_state["feedback"]:
                col_a, col_b, col_c = st.columns([1, 1, 5])
                with col_a:
                    if st.button("👍", key=f"up_{i}"):
                        st.session_state["feedback"][i] = "👍"
                        st.rerun()
                with col_b:
                    if st.button("👎", key=f"dn_{i}"):
                        st.session_state["feedback"][i] = "👎"
                        st.rerun()
            elif msg["role"] == "assistant" and i in st.session_state["feedback"]:
                st.markdown(f"*You rated this: {st.session_state['feedback'][i]}*")

            # Follow-up suggestions (last assistant message only)
            if msg["role"] == "assistant" and i == len(st.session_state["messages"]) - 1 and "follow_ups" in msg:
                st.markdown("💡 **You might also ask:**")
                fu_cols = st.columns(len(msg["follow_ups"]))
                for j, fu in enumerate(msg["follow_ups"]):
                    with fu_cols[j]:
                        if st.button(fu, key=f"fu_{i}_{j}"):
                            st.session_state["quick_question"] = fu
                            st.rerun()

    # ── Input handling ────────────────────────────────────────────────────
    user_input = None
    if st.session_state["quick_question"]:
        user_input = st.session_state["quick_question"]
        st.session_state["quick_question"] = None

    typed_input = st.chat_input("Ask anything about the restaurant...")
    if typed_input:
        user_input = typed_input

    # ── Process input ─────────────────────────────────────────────────────
    if user_input:
        with st.chat_message("user", avatar="🧑"):
            st.markdown(user_input)
        st.session_state["messages"].append({"role": "user", "content": user_input})
        st.session_state["total_questions"] += 1

        # Check FAQ first (instant answer)
        faq_answer = check_faq(user_input)

        if faq_answer:
            st.session_state["instant_answers"] += 1
            with st.chat_message("assistant", avatar="🍴"):
                st.markdown(faq_answer)
                st.markdown('<span class="badge">⚡ Instant Answer</span>', unsafe_allow_html=True)
                follow_ups = get_follow_ups(user_input)
            st.session_state["messages"].append({
                "role": "assistant",
                "content": faq_answer,
                "sources": ["FAQ Database"],
                "confidence": ("🟢 High", "conf-high"),
                "follow_ups": follow_ups
            })

        else:
            # RAG pipeline
            with st.spinner("🍴 Checking our knowledge base..."):
                context, source_labels = retrieve_relevant_chunks(user_input)
                confidence = get_confidence(source_labels)
                source_names = [label for label, _ in source_labels]

                messages = [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": f"Restaurant Knowledge:\n{context}\n\nCustomer Question: {user_input}"}
                ]

                # Typing animation effect
                response_placeholder = st.empty()
                full_reply = ""

                response = groq_client.chat.completions.create(
                    model=GROQ_MODEL,
                    messages=messages,
                    temperature=0.4,
                    max_tokens=500
                )
                full_reply = response.choices[0].message.content

                with st.chat_message("assistant", avatar="🍴"):
                    # Simulate typing
                    displayed = ""
                    placeholder = st.empty()
                    for char in full_reply:
                        displayed += char
                        placeholder.markdown(displayed + "▌")
                        time.sleep(0.008)
                    placeholder.markdown(displayed)

                    # Source badges
                    badge_html = " ".join([f'<span class="badge">📚 {s}</span>' for s in source_names])
                    st.markdown(badge_html, unsafe_allow_html=True)

                    # Confidence
                    conf_label, conf_class = confidence
                    st.markdown(
                        f'<span class="{conf_class}">Confidence: {conf_label}</span>',
                        unsafe_allow_html=True
                    )

                    follow_ups = get_follow_ups(user_input)

                st.session_state["messages"].append({
                    "role": "assistant",
                    "content": full_reply,
                    "sources": source_names,
                    "confidence": confidence,
                    "follow_ups": follow_ups
                })

        st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# TAB 2: FULL MENU EXPLORER
# ══════════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown("## 📖 Full Menu")

    # Filters
    col1, col2, col3 = st.columns(3)
    with col1:
        search_term = st.text_input("🔍 Search menu...", placeholder="e.g. salmon, pasta")
    with col2:
        cat_filter = st.selectbox("📂 Category", ["All", "Appetizers", "Main Course", "Desserts", "Drinks", "Chef's Specials"])
    with col3:
        diet_filter = st.multiselect("🌱 Dietary", ["Vegetarian", "Vegan", "Gluten-Free"])

    categories = ["Appetizers", "Main Course", "Desserts", "Drinks", "Chef's Specials"]

    for cat in categories:
        if cat_filter != "All" and cat_filter != cat:
            continue

        cat_items = [item for item in MENU_ITEMS if item["category"] == cat]

        # Apply search
        if search_term:
            cat_items = [i for i in cat_items if search_term.lower() in i["name"].lower() or search_term.lower() in i["description"].lower()]

        # Apply dietary filters
        if "Vegetarian" in diet_filter:
            cat_items = [i for i in cat_items if i["veg"]]
        if "Vegan" in diet_filter:
            cat_items = [i for i in cat_items if i["vegan"]]
        if "Gluten-Free" in diet_filter:
            cat_items = [i for i in cat_items if i["gf"]]

        if not cat_items:
            continue

        st.markdown(f"### {cat}")
        for item in cat_items:
            tags = []
            if item["veg"]:   tags.append("🌱 Veg")
            if item["vegan"]: tags.append("🌿 Vegan")
            if item["gf"]:    tags.append("🌾 GF")
            tag_str = "  ".join(tags)

            st.markdown(f"""
<div class="menu-card">
  <span class="item-name">{item['name']}</span>
  &nbsp;&nbsp;<span class="item-price">${item['price']}</span><br>
  <span class="item-desc">{item['description']}</span><br>
  <small style="color:#aaa;">{tag_str}</small>
</div>
""", unsafe_allow_html=True)

            if st.button(f"➕ Add to Order", key=f"add_{item['id']}"):
                cart = st.session_state["cart"]
                if item["id"] in cart:
                    cart[item["id"]]["qty"] += 1
                else:
                    cart[item["id"]] = {"name": item["name"], "price": item["price"], "qty": 1}
                st.success(f"✅ {item['name']} added to your order!")

# ══════════════════════════════════════════════════════════════════════════════
# TAB 3: ORDER BUILDER
# ══════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown("## 🛒 Order Builder")

    cart = st.session_state["cart"]

    if not cart:
        st.info("🛒 Your cart is empty. Browse the **Full Menu** tab to add items!")
    else:
        total = 0
        to_remove = []

        for item_id, item_data in cart.items():
            col1, col2, col3, col4 = st.columns([4, 1, 1, 1])
            with col1:
                st.markdown(f"**{item_data['name']}**")
            with col2:
                st.markdown(f"${item_data['price']}")
            with col3:
                new_qty = st.number_input("Qty", min_value=0, max_value=20, value=item_data["qty"], key=f"qty_{item_id}", label_visibility="collapsed")
                cart[item_id]["qty"] = new_qty
                if new_qty == 0:
                    to_remove.append(item_id)
            with col4:
                item_total = item_data["price"] * item_data["qty"]
                st.markdown(f"**${item_total}**")
            total += item_data["price"] * item_data["qty"]

        for rid in to_remove:
            del cart[rid]

        st.divider()
        st.markdown(f"### 🧾 Total: **${total}**")

        col_order, col_clear = st.columns(2)
        with col_order:
            if st.button("📤 Send Order to Chat"):
                order_lines = "\n".join([f"- {d['name']} x{d['qty']} = ${d['price']*d['qty']}" for d in cart.values()])
                order_msg = f"🛒 **My Order:**\n{order_lines}\n\n💰 **Total: ${total}**"
                st.session_state["messages"].append({"role": "user", "content": order_msg})
                st.session_state["messages"].append({
                    "role": "assistant",
                    "content": f"✅ Thank you for your order! Here's your summary:\n{order_lines}\n\n💰 **Total: ${total}**\n\nWe'll have it ready shortly! 🍴 Enjoy your meal!",
                    "sources": [],
                    "confidence": ("🟢 High", "conf-high"),
                    "follow_ups": []
                })
                st.session_state["cart"] = {}
                st.success("Order sent! Check the Chat tab.")

        with col_clear:
            if st.button("🗑️ Clear Cart"):
                st.session_state["cart"] = {}
                st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# TAB 4: HOW IT WORKS
# ══════════════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown("## 🧠 How This Chatbot Works")
    st.markdown("""
**This is a RAG (Retrieval Augmented Generation) chatbot.**

### 🔄 The Pipeline

1. **⚡ FAQ Check** — Common questions (WiFi, hours, parking) are answered instantly without calling any AI
2. **🔍 Semantic Search (FAISS)** — Your question is converted to a vector and matched against the restaurant knowledge base
3. **📄 Context Retrieval** — Top 3 most relevant knowledge chunks are retrieved
4. **🤖 LLM Answer** — Groq LLaMA 3.3 70B generates an answer using ONLY the retrieved context
5. **📚 Source Badges** — Every answer shows where the info came from
6. **🟢 Confidence Score** — Based on how closely your question matched the knowledge base

### 🛠️ Tech Stack
| Component | Technology |
|-----------|-----------|
| UI | Streamlit |
| LLM | Groq — LLaMA 3.3 70B |
| Embeddings | all-MiniLM-L6-v2 |
| Vector DB | FAISS |
| Language | Python 3.11 |

### ✅ Why RAG?
- Only answers from real restaurant data (no hallucinations)
- Fast and accurate
- Source-traceable answers
""")

# ── STEP 15: SIDEBAR ─────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🍽️ Quick Questions")
    questions = [
        "🥗 What appetizers do you have?",
        "🍝 Show main course menu",
        "🍰 Dessert options?",
        "🍷 What drinks are available?",
        "🌱 What are the vegan options?",
        "🕐 Opening hours?",
        "🚗 Delivery available?",
        "📶 WiFi password?",
        "🎉 Can I book events?",
        "⭐ Tell me about the loyalty program",
        "🎓 Student discount?",
        "👨‍🍳 Who is the chef?",
    ]
    for q in questions:
        if st.button(q, key=f"sq_{q}"):
            st.session_state["quick_question"] = q

    st.divider()

    # Session Stats
    st.markdown("## 📊 Session Stats")
    col_a, col_b = st.columns(2)
    with col_a:
        st.metric("Questions", st.session_state["total_questions"])
    with col_b:
        st.metric("Instant ⚡", st.session_state["instant_answers"])

    st.divider()

    # Cart preview
    cart = st.session_state["cart"]
    if cart:
        st.markdown("## 🛒 Cart Preview")
        cart_total = sum(d["price"] * d["qty"] for d in cart.values())
        for d in cart.values():
            st.markdown(f"- {d['name']} x{d['qty']}")
        st.markdown(f"**Total: ${cart_total}**")
        st.divider()

    # Export chat
    st.markdown("## 📥 Export Chat")
    if st.session_state["messages"]:
        chat_text = "\n\n".join([
            f"{'You' if m['role']=='user' else 'Savory Spot'}: {m['content']}"
            for m in st.session_state["messages"]
        ])
        st.download_button(
            label="⬇️ Download Conversation",
            data=chat_text,
            file_name="savory_spot_chat.txt",
            mime="text/plain"
        )

    # Clear chat
    st.divider()
    if st.button("🗑️ Clear Chat"):
        st.session_state["messages"] = []
        st.session_state["total_questions"] = 0
        st.session_state["instant_answers"] = 0
        st.session_state["feedback"] = {}
        st.rerun()
