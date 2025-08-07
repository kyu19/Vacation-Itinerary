import streamlit as st
from datetime import date

# ---------------------- CONFIGURATION DE LA PAGE ----------------------
st.set_page_config(
    page_title="TravelPlanner - Crée ton itinéraire de vacances",
    page_icon="✈️",
    layout="wide"
)

# ---------------------- HEADER ----------------------
st.markdown("## ✈️ TravelPlanner")
st.markdown("### _Crée ton itinéraire de vacances en quelques clics_")

# ---------------------- HERO / BARRE DE RECHERCHE ----------------------
with st.form("search_form"):
    st.subheader("🔍 Recherchez votre voyage")
    col1, col2, col3 = st.columns([3, 2, 2])
    with col1:
        destination = st.text_input("Destination", placeholder="Ex : Japon, Italie, Canada...")
    with col2:
        start_date = st.date_input("Date de départ", date.today())
    with col3:
        end_date = st.date_input("Date de retour", date.today())

    preferences = st.multiselect(
        "Centres d’intérêt",
        ["Culture", "Nature", "Plage", "Aventure", "Gastronomie", "Relaxation"]
    )

    submitted = st.form_submit_button("🌍 Créer mon itinéraire")

# ---------------------- AFFICHAGE DE L’ITINÉRAIRE GÉNÉRÉ ----------------------
if submitted:
    st.success(f"✨ Ton itinéraire pour {destination} est en cours de création...")
    st.write(f"📅 Du {start_date.strftime('%d/%m/%Y')} au {end_date.strftime('%d/%m/%Y')}")
    st.write("🧳 Préférences :", ", ".join(preferences) if preferences else "Aucune sélectionnée.")

# ---------------------- ÉTAPES ----------------------
st.markdown("## 🧩 Comment ça marche ?")
cols = st.columns(4)
steps = [
    ("📌", "Choisis ta destination"),
    ("🗓️", "Ajoute tes dates"),
    ("🗺️", "Génère ton itinéraire"),
    ("📱", "Télécharge ton plan")
]
for i, (icon, text) in enumerate(steps):
    with cols[i]:
        st.markdown(f"{icon} **{text}**")

# ---------------------- DESTINATIONS POPULAIRES ----------------------
st.markdown("## 🗺️ Destinations populaires")
dest_cols = st.columns(4)
popular_destinations = [
    ("Rome 🇮🇹", "https://upload.wikimedia.org/wikipedia/commons/3/3f/Colosseum_in_Rome%2C_Italy_-_April_2007.jpg"),
    ("Tokyo 🇯🇵", "https://upload.wikimedia.org/wikipedia/commons/2/2e/Tokyo_Montage_2015.jpg"),
    ("New York 🇺🇸", "https://upload.wikimedia.org/wikipedia/commons/4/4d/Manhattan_from_top_of_the_rock.jpg"),
    ("Marrakech 🇲🇦", "https://upload.wikimedia.org/wikipedia/commons/4/4d/Koutoubia_mosque_and_square_in_Marrakesh.jpg")
]

for i, (city, image_url) in enumerate(popular_destinations):
    with dest_cols[i]:
        st.image(image_url, caption=city, use_container_width=True)
        st.button(f"Voir l’itinéraire de {city}", key=f"btn_{i}")

# ---------------------- INSPIRATIONS ----------------------
st.markdown("## 💡 Inspirations de voyage")

inspirations = [
    ("2 semaines en Thaïlande", "Plages, temples et jungles tropicales."),
    ("Road trip en Islande", "Cascade, volcans et aurores boréales."),
    ("Kyoto culturel", "Temples zen, traditions et gastronomie."),
]

for title, desc in inspirations:
    with st.expander(f"📌 {title}"):
        st.write(desc)

# ---------------------- FOOTER / CTA ----------------------
st.markdown("---")
st.markdown("### 🎒 Prêt à créer ton aventure ?")
st.button("Commencer mon voyage ✨")

st.markdown("---")
st.markdown("© 2025 TravelPlanner - [À propos](#) | [Contact](#) | [Mentions légales](#)")

