import streamlit as st
from utils import save_project

st.set_page_config(page_title="TravelPlanner - Accueil", page_icon="✈️")

st.title("✈️ TravelPlanner")
st.markdown("_Crée ton itinéraire de vacances en quelques clics_")

with st.form("search_form"):
    st.subheader("🔍 Recherchez votre voyage")
    col1, col2, col3 = st.columns([3, 2, 2])
    with col1:
        destination = st.text_input("Destination", placeholder="Ex : Japon, Italie, Canada...")
    with col2:
        start_date = st.date_input("Date de départ")
    with col3:
        end_date = st.date_input("Date de retour")

    preferences = st.multiselect(
        "Centres d’intérêt",
        ["Culture", "Nature", "Plage", "Aventure", "Gastronomie", "Relaxation"]
    )

    submitted = st.form_submit_button("🌍 Créer mon itinéraire")

if submitted:
    if not destination:
        st.error("Veuillez saisir une destination.")
    elif start_date > end_date:
        st.error("La date de départ doit être avant la date de retour.")
    else:
        st.success(f"Itinéraire pour {destination} du {start_date} au {end_date} créé.")
        projet = {
            "destination": destination,
            "start_date": str(start_date),
            "end_date": str(end_date),
            "preferences": preferences
        }
        saved, msg = save_project(projet)
        if saved:
            st.success(msg)
        else:
            st.warning(msg)

st.markdown("---")
st.markdown("## Destinations populaires")
popular_dest = ["Rome", "Tokyo", "New York", "Marrakech"]
cols = st.columns(len(popular_dest))
for i, city in enumerate(popular_dest):
    with cols[i]:
        if st.button(f"Voir {city}"):
            st.experimental_set_query_params(dest=city)
            st.rerun()
