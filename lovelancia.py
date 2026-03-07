# LoveLancia.com - Fixed version (shadcn-ui without class_name errors)
import streamlit as st
import pandas as pd
import random
import streamlit_shadcn_ui as ui

# Full-width layout
st.set_page_config(
    page_title="LoveLancia.com",
    page_icon="🇮🇹",
    layout="wide"
)

# Enhanced custom CSS to style shadcn cards globally (since no per-card class_name)
st.markdown("""
<style>
    /* Target shadcn-ui cards - inspect element in browser to confirm class if needed */
    div[data-testid="stCard"] {  /* fallback if needed */
        border-radius: 12px !important;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1) !important;
        border: 1px solid #e5e7eb !important;
        transition: all 0.2s ease !important;
    }
    div[data-testid="stCard"]:hover {
        box-shadow: 0 10px 20px rgba(0,0,0,0.15) !important;
        transform: translateY(-2px) !important;
    }
    .main-header {
        text-align: center;
        padding: 2.5rem;
        background: linear-gradient(135deg, #900 0%, #600 100%);
        color: white;
        border-radius: 12px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .lancia-red { color: #900; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-header">
    <h1>🇮🇹 LoveLancia.com</h1>
    <p>For the love of Italy's most beautiful cars</p>
</div>
""", unsafe_allow_html=True)

# Your Lancia models dict (add the missing ones)
lancia_models = {
    "Stratos HF": {
        "years": "1973-1978",
        "production": 492,
        "engine": "2.4L V6 Ferrari Dino",
        "power": "190 hp",
        "weight": "980 kg",
        "value_range": "€400,000 - €800,000",
        "image": "🏁",
        "rarity": "Extremely rare",
        "description": "Rally legend, designed by Bertone"
    },
    "Delta HF Integrale": {
        "years": "1987-1994",
        "production": 44150,
        "engine": "2.0L Turbo 4cyl",
        "power": "185-215 hp",
        "weight": "1340 kg",
        "value_range": "€50,000 - €150,000",
        "image": "🚗",
        "rarity": "Becoming rare",
        "description": "6-time World Rally Champion"
    },
    # Add Fulvia HF, Aurelia B24 Spider, 037 Rally here...
}

# Sidebar
with st.sidebar:
    st.title("🇮🇹 LoveLancia")
    page = st.radio("Navigate", ["Home", "Model Guide", "Spotter", "Value Tracker", "Community"])

# Home
if page == "Home":
    st.header("Welcome Alfisti!")
    st.markdown("The #1 community for Lancia lovers worldwide...")

    st.subheader("🔥 Featured Models")
    cols = st.columns(3)
    models_list = list(lancia_models.items())
    for i, (model, data) in enumerate(models_list[:3]):
        with cols[i]:
            with ui.card(key=f"featured_{i}"):  # No class_name
                ui.heading(f"{data['image']} {model}", level=4)
                ui.text(data['years'])
                ui.text(f"{data['description'][:50]}...")
                ui.badge(data['value_range'], variant="outline")

    st.subheader("📸 Quick Spotter")
    uploaded_file = st.file_uploader("Upload a Lancia photo", type=['jpg', 'jpeg', 'png'])
    if uploaded_file:
        st.image(uploaded_file, width=350)
        random_model = random.choice(list(lancia_models.keys()))
        ui.alert(f"✅ Identified as: **{random_model}**", variant="success")
        ui.alert(f"Confidence: {random.randint(75, 98)}%", variant="info")

# Model Guide
elif page == "Model Guide":
    st.header("📚 Lancia Model Guide")
    search = st.text_input("Search models", "")

    for model, data in lancia_models.items():
        if search.lower() in model.lower() or search == "":
            with ui.accordion(title=f"{data['image']} {model} ({data['years']})", key=f"acc_{model}"):
                col1, col2 = st.columns([1, 3])
                with col1:
                    st.markdown(f"**Production:** {data['production']:,}")
                    st.markdown(f"**Engine:** {data['engine']}")
                    st.markdown(f"**Power:** {data['power']}")
                    st.markdown(f"**Weight:** {data['weight']}")
                with col2:
                    st.markdown(f"**Value Range:** {data['value_range']}")
                    st.markdown(f"**Rarity:** {data['rarity']}")
                    st.markdown(f"**Description:** {data['description']}")
                    ui.button(f"🔍 Find {model} for sale", variant="outline")

# Spotter
elif page == "Spotter":
    st.header("🗺️ Lancia Spotter Map")
    spot_data = pd.DataFrame({
        'lat': [41.9028, 45.4642, 43.7696, 44.4949, 37.9838],
        'lon': [12.4964, 9.1900, 11.2558, 11.3426, 23.7275],
        'model': ['Delta HF', 'Stratos', 'Fulvia', '037', 'Aurelia']
    })
    st.map(spot_data)

    st.subheader("Recent sightings")
    sightings = ["🇮🇹 Rome - Red Delta HF Integrale", ...]  # your list
    for sighting in sightings:
        ui.badge(sighting, variant="secondary")

# Value Tracker
elif page == "Value Tracker":
    st.header("📈 Lancia Market Values")
    model = st.selectbox("Select model", list(lancia_models.keys()))

    if model:
        data = lancia_models[model]
        st.subheader(f"{model} - Value Trend")
        # your chart logic...
        chart_data = pd.DataFrame({...})  # fill in
        st.line_chart(chart_data.set_index('Year'))

        with ui.card():  # No class_name
            ui.heading("Market Summary", level=5)
            st.markdown(f"**Current range:** {data['value_range']}")
            st.markdown(f"**5-year change:** +{random.randint(40, 120)}%")
            ui.badge("Strong appreciation 📈", variant="default")

# Community
elif page == "Community":
    st.header("🤝 Lancia Community")
    tab1, tab2, tab3 = st.tabs(["For Sale", "Events", "Stories"])

    with tab1:
        st.subheader("Cars for Sale")
        for model in lancia_models:
            if st.checkbox(f"Show {model}"):
                for _ in range(random.randint(1, 3)):
                    # Use card for each listing
                    with ui.card():
                        st.markdown(f"**{model} ...** €{random.randint(30,800)}k")

    with tab2:
        st.subheader("Upcoming Events")
        events = [("Raduno 2025", "Lake Como, Italy", "May 15-18"), ...]  # your list
        for event in events:
            with ui.card():
                st.markdown(f"**{event[0]}**  \n📍 {event[1]}  \n📅 {event[2]}")

    with tab3:
        st.subheader("Owner Stories")
        stories = ["Restoring my Delta Integrale...", ...]
        for story in stories:
            ui.badge(f"📖 {story}", variant="secondary")

# Footer
st.markdown("---")
st.markdown("🇮🇹 **LoveLancia.com** - For the love of Italy's most beautiful cars")
