# LoveLancia.com - Modernized with streamlit-shadcn-ui
import streamlit as st
import pandas as pd
import datetime
import random
import streamlit_shadcn_ui as ui   # ← new import

# Page config
st.set_page_config(
    page_title="LoveLancia.com",
    page_icon="🇮🇹",
    layout="wide"   # better for modern cards
)

# Your custom CSS (still works great)
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem;
        background: linear-gradient(135deg, #900 0%, #600 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .lancia-red { color: #900; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

# Header (keep as-is or use shadcn Card later)
st.markdown("""
<div class="main-header">
    <h1>🇮🇹 LoveLancia.com</h1>
    <p>For the love of Italy's most beautiful cars</p>
</div>
""", unsafe_allow_html=True)

# Your Lancia data (unchanged)
lancia_models = { ... }  # ← paste your full dict here

# Sidebar navigation (use shadcn tabs or keep radio — radio is fine)
page = st.sidebar.radio(
    "Navigate",
    ["Home", "Model Guide", "Spotter", "Value Tracker", "Community"]
)

# ── Home ──
if page == "Home":
    st.header("Welcome Alfisti!")
    st.markdown("The #1 community for Lancia lovers worldwide...")

    st.subheader("🔥 Featured Models")
    cols = st.columns(3)
    models_list = list(lancia_models.items())
    for i, (model, data) in enumerate(models_list[:3]):
        with cols[i]:
            # Modern card with shadcn
            with ui.card(key=f"featured_{model}"):
                ui.heading(f"{data['image']} {model}", level=3)
                ui.text(data['years'])
                ui.text(f"{data['description'][:50]}...")
                ui.text(f"Value: {data['value_range']}", class_name="lancia-red")

    st.subheader("📸 Quick Spotter")
    uploaded_file = st.file_uploader("Upload a Lancia photo", type=['jpg', 'jpeg', 'png'])
    if uploaded_file:
        st.image(uploaded_file, width=300)
        random_model = random.choice(list(lancia_models.keys()))
        ui.alert(f"✅ Identified as: **{random_model}**", variant="success")
        ui.alert(f"Confidence: {random.randint(75, 98)}%", variant="info")

# ── Model Guide ──
elif page == "Model Guide":
    st.header("📚 Lancia Model Guide")
    search = st.text_input("Search models", "")

    for model, data in lancia_models.items():
        if search.lower() in model.lower() or not search:
            # Use shadcn accordion instead of expander
            with ui.accordion(f"{data['image']} {model} ({data['years']})", key=model):
                col1, col2 = st.columns([1, 2])
                with col1:
                    st.markdown(f"**Production:** {data['production']:,}")
                    st.markdown(f"**Engine:** {data['engine']}")
                    st.markdown(f"**Power:** {data['power']}")
                    st.markdown(f"**Weight:** {data['weight']}")
                with col2:
                    st.markdown(f"**Value Range:** {data['value_range']}")
                    st.markdown(f"**Rarity:** {data['rarity']}")
                    st.markdown(f"**Description:** {data['description']}")
                    if ui.button(f"🔍 Find {model} for sale", variant="outline", key=f"btn_{model}"):
                        st.info("🔗 Coming soon: Live listings")

# ── Spotter ── (add folium if you want nicer map later)
elif page == "Spotter":
    st.header("🗺️ Lancia Spotter Map")
    # Your map code stays the same — or upgrade with streamlit-folium later
    spot_data = pd.DataFrame({...})
    st.map(spot_data)

    st.subheader("Recent sightings")
    for sighting in sightings[:5]:
        ui.badge(sighting, variant="secondary")   # nicer tags

# ── Value Tracker ──
elif page == "Value Tracker":
    st.header("📈 Lancia Market Values")
    model = st.selectbox("Select model", list(lancia_models.keys()))

    if model:
        data = lancia_models[model]
        st.subheader(f"{model} - Value Trend")
        # Your chart code stays
        chart_data = pd.DataFrame({...})
        st.line_chart(chart_data.set_index('Year'))

        # Modern summary with badges/cards
        with ui.card():
            ui.text(f"**Current range:** {data['value_range']}")
            ui.text(f"**5-year change:** +{random.randint(40, 120)}%")
            ui.badge("Market trend: Strong appreciation", variant="default")

# ── Community ──
elif page == "Community":
    st.header("🤝 Lancia Community")
    tab1, tab2, tab3 = st.tabs(["For Sale", "Events", "Stories"])

    with tab1:
        st.subheader("Cars for Sale")
        for model in lancia_models.keys():
            if st.checkbox(f"Show {model}", key=model):
                for i in range(random.randint(1, 3)):
                    st.markdown(f"**{model} ...**")
                    # Could use ui.card here for each listing

    # Events & Stories stay similar — add ui.card or ui.alert for polish

# Footer
st.markdown("---")
st.markdown("🇮🇹 **LoveLancia.com** - For the love of Italy's most beautiful cars")
