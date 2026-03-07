# LoveLancia.com - Modernized with streamlit-shadcn-ui
import streamlit as st
import pandas as pd
import random
import streamlit_shadcn_ui as ui  # <-- this brings the modern components

# Page config - wide layout helps modern components shine
st.set_page_config(
    page_title="LoveLancia.com",
    page_icon="🇮🇹",
    layout="wide"
)

# Keep your custom header styling (shadcn works well with it)
st.markdown("""
<style>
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

# Your Lancia database (unchanged - paste the full dict)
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
    # ... add the rest of your models here (Fulvia, Aurelia, 037, etc.)
}

# Sidebar navigation
with st.sidebar:
    st.title("🇮🇹 LoveLancia")
    page = st.radio(
        "Navigate",
        ["Home", "Model Guide", "Spotter", "Value Tracker", "Community"]
    )

# ── HOME ──
if page == "Home":
    st.header("Welcome Alfisti!")
    st.markdown("""
    The #1 community for Lancia lovers worldwide. Whether you own a Stratos,
    dream of a Delta, or just appreciate Italian automotive art - you're home.
    """)

    st.subheader("🔥 Featured Models")
    cols = st.columns(3)
    models_list = list(lancia_models.items())
    for i, (model, data) in enumerate(models_list[:3]):
        with cols[i]:
            with ui.card(key=f"featured_{i}", class_name="shadow-md hover:shadow-lg transition-shadow border rounded-lg p-4 bg-white"):
                ui.heading(f"{data['image']} {model}", level=4, class_name="text-lg font-bold mb-1")
                ui.text(data['years'], class_name="text-sm text-gray-600 mb-2")
                ui.text(f"{data['description'][:50]}...", class_name="text-gray-700 mb-3")
                ui.badge(data['value_range'], variant="outline", class_name="text-red-700 border-red-700")

    st.subheader("📸 Quick Spotter")
    uploaded_file = st.file_uploader("Upload a Lancia photo", type=['jpg', 'jpeg', 'png'])
    if uploaded_file:
        st.image(uploaded_file, use_column_width=False, width=350)
        random_model = random.choice(list(lancia_models.keys()))
        ui.alert(f"✅ Identified as: **{random_model}**", variant="success", class_name="my-4")
        ui.alert(f"Confidence: {random.randint(75, 98)}%", variant="info")

# ── MODEL GUIDE ──
elif page == "Model Guide":
    st.header("📚 Lancia Model Guide")
    search = st.text_input("Search models", "")

    for model, data in lancia_models.items():
        if search.lower() in model.lower() or search == "":
            with ui.accordion(title=f"{data['image']} {model} ({data['years']})", key=f"acc_{model}", class_name="mb-4 border rounded-lg"):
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
                    if ui.button(f"🔍 Find {model} for sale", variant="outline", class_name="border-red-600 text-red-600 hover:bg-red-50"):
                        st.info("🔗 Coming soon: Live listings", icon="ℹ️")

# ── SPOTTER ──
elif page == "Spotter":
    st.header("🗺️ Lancia Spotter Map")
    st.markdown("See where Lancias have been spotted worldwide")

    # Keep your simple map for now (you can add streamlit-folium later if wanted)
    spot_data = pd.DataFrame({
        'lat': [41.9028, 45.4642, 43.7696, 44.4949, 37.9838],
        'lon': [12.4964, 9.1900, 11.2558, 11.3426, 23.7275],
        'model': ['Delta HF', 'Stratos', 'Fulvia', '037', 'Aurelia']
    })
    st.map(spot_data)

    st.subheader("Recent sightings")
    sightings = [
        "🇮🇹 Rome - Red Delta HF Integrale",
        "🇫🇷 Monaco - Silver Stratos",
        "🇩🇪 Munich - Blue Fulvia HF",
        "🇬🇧 London - White 037 Rally",
        "🇺🇸 Pebble Beach - Aurelia B24 Spider"
    ]
    for sighting in sightings:
        ui.badge(sighting, variant="secondary", class_name="mr-2 mb-2")

# ── VALUE TRACKER ──
elif page == "Value Tracker":
    st.header("📈 Lancia Market Values")
    model = st.selectbox("Select model", list(lancia_models.keys()))

    if model:
        data = lancia_models[model]
        st.subheader(f"{model} - Value Trend")

        years = list(range(2015, 2025))
        if "Stratos" in model or "Aurelia" in model:
            values = [200000 + i*40000 for i in range(10)]
        elif "Delta" in model:
            values = [30000 + i*10000 for i in range(10)]
        else:
            values = [20000 + i*5000 for i in range(10)]

        chart_data = pd.DataFrame({'Year': years, 'Average Value (€)': values})
        st.line_chart(chart_data.set_index('Year'))

        with ui.card(class_name="p-6 mt-6 shadow-md border rounded-lg"):
            ui.heading("Market Summary", level=5, class_name="mb-3")
            st.markdown(f"**Current range:** {data['value_range']}")
            st.markdown(f"**5-year change:** +{random.randint(40, 120)}%")
            ui.badge("Market trend: Strong appreciation 📈", variant="default", class_name="bg-green-100 text-green-800 mt-3")

# ── COMMUNITY ──
elif page == "Community":
    st.header("🤝 Lancia Community")
    tab1, tab2, tab3 = st.tabs(["For Sale", "Events", "Stories"])

    with tab1:
        st.subheader("Cars for Sale")
        for model in lancia_models:
            if st.checkbox(f"Show {model}"):
                for _ in range(random.randint(1, 3)):
                    year = random.choice(['1974', '1989', '1968', '1992'])
                    price = random.randint(30, 800)
                    loc = random.choice(['Italy', 'Germany', 'UK', 'USA'])
                    with ui.card(class_name="mb-3 p-4 border rounded-lg shadow-sm"):
                        st.markdown(f"**{model} {year}**  \n€{price}k · {loc}")

    with tab2:
        st.subheader("Upcoming Events")
        events = [
            ("Raduno 2025", "Lake Como, Italy", "May 15-18"),
            ("Lancia Day", "Turin, Italy", "June 8"),
            ("Stratos 50th Anniversary", "Monte Carlo", "September 2-4"),
            ("UK Lancia Meeting", "Cotswolds, UK", "July 20")
        ]
        for event in events:
            ui.card(class_name="mb-3 p-4 border rounded-lg shadow-sm").markdown(f"**{event[0]}**  \n📍 {event[1]}  \n📅 {event[2]}")

    with tab3:
        st.subheader("Owner Stories")
        stories = [
            "Restoring my Delta Integrale after 10 years",
            "I drove my Fulvia from London to Turin",
            "Finding a barn find Stratos in Sicily",
            "My first Lancia: a 1972 Fulvia"
        ]
        for story in stories:
            ui.badge(f"📖 {story}", variant="secondary", class_name="mb-2 mr-2")

# Footer
st.markdown("---")
st.markdown("🇮🇹 **LoveLancia.com** - For the love of Italy's most beautiful cars")
