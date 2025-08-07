import streamlit as st

params = st.experimental_get_query_params()
dest = params.get("dest", [""])[0]

if not dest:
    st.warning("Aucune destination sélectionnée.")
else:
    st.title(f"🌍 Itinéraire pour {dest}")

    # Exemple de contenu statique — tu peux enrichir avec API ou base de données
    info = {
        "Rome": "Visitez le Colisée, la fontaine de Trevi, et savourez la cuisine italienne.",
        "Tokyo": "Découvrez les temples, la technologie, et la gastronomie japonaise.",
        "New York": "Baladez-vous à Central Park, Times Square, et profitez des musées.",
        "Marrakech": "Explorez les souks, jardins Majorelle et la cuisine marocaine."
    }

    st.write(info.get(dest, "Informations non disponibles."))

    if st.button("Retour à l'accueil"):
        st.experimental_set_query_params()
        st.rerun()
