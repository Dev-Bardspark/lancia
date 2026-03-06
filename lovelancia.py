# LoveLancia.com - Streamlit Prototype
import streamlit as st
import pandas as pd
import datetime
import random

# Page config
st.set_page_config(
    page_title="LoveLancia.com",
    page_icon="🇮🇹",
    layout="centered"
)

# Custom CSS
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
    .lancia-red {
        color: #900;
        font-weight: bold;
    }
    .car-card {
        padding: 1.5rem;
        border: 1px solid #ddd;
        border-radius: 10px;
        margin: 1rem 0;
        background: #fafafa;
    }
    .price-up {
        color: green;
        font-weight: bold;
    }
    .stButton > button {
        background: #900;
        color: white;
        width: 100%;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🇮🇹 LoveLancia.com</h1>
    <p>For the love of Italy's most beautiful cars</p>
</div>
""", unsafe_allow_html=True)

# Sample Lancia database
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
    "Fulvia HF": {
        "years": "1965-1976",
        "production": 32000,
        "engine": "1.2L-1.6L V4",
        "power": "80-132 hp",
        "weight": "1040 kg",
        "value_range": "€30,000 - €70,000",
        "image": "🚘",
        "rarity": "Limited",
        "description": "Elegant rally winner, V4 engine"
    },
    "Aurelia B24 Spider": {
        "years": "1954-1955",
        "production": 240,
        "engine": "2.5L V6",
        "power": "118 hp",
        "weight": "1150 kg",
        "value_range": "€500,000 - €1,200,000",
        "image": "⭐",
        "rarity": "Extremely rare",
        "description": "First production V6, Pinin Farina design"
    },
    "037 Rally": {
        "years": "1982-1984",
        "production": 217,
        "engine": "2.0L Supercharged 4cyl",
        "power": "265-325 hp",
        "weight": "980 kg",
        "value_range": "€600,000 - €1,000,000",
        "image": "🏆",
        "rarity": "Extremely rare",
        "description": "Last rear-drive rally winner"
    }
}

# Sidebar navigation
st.sidebar.title("🇮🇹 LoveLancia")
page = st.sidebar.radio(
    "Navigate",
    ["Home", "Model Guide", "Spotter", "Value Tracker", "Community"]
)

# Home page
if page == "Home":
    st.header("Welcome Alfisti!")
    st.markdown("""
    The #1 community for Lancia lovers worldwide. Whether you own a Stratos, 
    dream of a Delta, or just appreciate Italian automotive art - you're home.
    """)
    
    # Featured models
    st.subheader("🔥 Featured Models")
    cols = st.columns(3)
    
    models_list = list(lancia_models.items())
    for i, (model, data) in enumerate(models_list[:3]):
        with cols[i]:
            st.markdown(f"""
            <div class="car-card">
                <h3>{data['image']} {model}</h3>
                <p>{data['years']}</p>
                <p>{data['description'][:50]}...</p>
                <p><span class="lancia-red">Value:</span> {data['value_range']}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Quick spotter
    st.subheader("📸 Quick Spotter")
    uploaded_file = st.file_uploader("Upload a Lancia photo", type=['jpg', 'jpeg', 'png'])
    if uploaded_file:
        st.image(uploaded_file, width=300)
        # Simulate identification
        random_model = random.choice(list(lancia_models.keys()))
        st.success(f"✅ Identified as: **{random_model}**")
        st.info(f"Confidence: {random.randint(75, 98)}%")

# Model Guide
elif page == "Model Guide":
    st.header("📚 Lancia Model Guide")
    
    # Search/filter
    search = st.text_input("Search models", "")
    
    # Display models
    for model, data in lancia_models.items():
        if search.lower() in model.lower() or search == "":
            with st.expander(f"{data['image']} {model} ({data['years']})"):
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
                    if st.button(f"🔍 Find {model} for sale", key=model):
                        st.info("🔗 Coming soon: Live listings")

# Spotter
elif page == "Spotter":
    st.header("🗺️ Lancia Spotter Map")
    st.markdown("See where Lancias have been spotted worldwide")
    
    # Demo map
    spot_data = pd.DataFrame({
        'lat': [41.9028, 45.4642, 43.7696, 44.4949, 37.9838],
        'lon': [12.4964, 9.1900, 11.2558, 11.3426, 23.7275],
        'model': ['Delta HF', 'Stratos', 'Fulvia', '037', 'Aurelia']
    })
    st.map(spot_data)
    
    # Recent sightings
    st.subheader("Recent sightings")
    sightings = [
        "🇮🇹 Rome - Red Delta HF Integrale",
        "🇫🇷 Monaco - Silver Stratos",
        "🇩🇪 Munich - Blue Fulvia HF",
        "🇬🇧 London - White 037 Rally",
        "🇺🇸 Pebble Beach - Aurelia B24 Spider"
    ]
    for sighting in sightings[:5]:
        st.markdown(f"📍 {sighting}")

# Value Tracker
elif page == "Value Tracker":
    st.header("📈 Lancia Market Values")
    
    model = st.selectbox("Select model", list(lancia_models.keys()))
    
    if model:
        data = lancia_models[model]
        
        # Simulate price chart
        st.subheader(f"{model} - Value Trend")
        
        # Generate fake historical data
        years = list(range(2015, 2025))
        if "Stratos" in model or "Aurelia" in model:
            values = [200000 + i*40000 for i in range(10)]
        elif "Delta" in model:
            values = [30000 + i*10000 for i in range(10)]
        else:
            values = [20000 + i*5000 for i in range(10)]
        
        chart_data = pd.DataFrame({
            'Year': years,
            'Average Value (€)': values
        })
        
        st.line_chart(chart_data.set_index('Year'))
        
        st.markdown(f"""
        **Current range:** {data['value_range']}
        **5-year change:** +{random.randint(40, 120)}%
        **Market trend:** 📈 Strong appreciation
        """)

# Community
elif page == "Community":
    st.header("🤝 Lancia Community")
    
    tab1, tab2, tab3 = st.tabs(["For Sale", "Events", "Stories"])
    
    with tab1:
        st.subheader("Cars for Sale")
        for model in lancia_models.keys():
            if st.checkbox(f"Show {model}", key=model):
                for i in range(random.randint(1, 3)):
                    st.markdown(f"""
                    **{model} {random.choice(['1974', '1989', '1968', '1992'])}**  
                    €{random.randint(30, 800)}k · {random.choice(['Italy', 'Germany', 'UK', 'USA'])}  
                    [View Listing →]
                    """)
    
    with tab2:
        st.subheader("Upcoming Events")
        events = [
            ("Raduno 2025", "Lake Como, Italy", "May 15-18"),
            ("Lancia Day", "Turin, Italy", "June 8"),
            ("Stratos 50th Anniversary", "Monte Carlo", "September 2-4"),
            ("UK Lancia Meeting", "Cotswolds, UK", "July 20")
        ]
        for event in events:
            st.markdown(f"**{event[0]}**  \n📍 {event[1]}  \n📅 {event[2]}")
    
    with tab3:
        st.subheader("Owner Stories")
        stories = [
            "Restoring my Delta Integrale after 10 years",
            "I drove my Fulvia from London to Turin",
            "Finding a barn find Stratos in Sicily",
            "My first Lancia: a 1972 Fulvia"
        ]
        for story in stories:
            st.markdown(f"📖 {story}")

# Footer
st.markdown("---")
st.markdown("🇮🇹 **LoveLancia.com** - For the love of Italy's most beautiful cars")
