import streamlit as st
from utils import get_projects, logout

st.title("👤 Mon profil")

if not st.session_state["current_user"]:
    st.warning("Veuillez vous connecter sur la page Connexion.")
else:
    st.success(f"Connecté en tant que {st.session_state['current_user']}")
    if st.button("Se déconnecter"):
        logout()
        st.rerun()

    st.markdown("### Mes itinéraires sauvegardés")
    projects = get_projects()
    if not projects:
        st.info("Aucun itinéraire sauvegardé.")
    else:
        for i, p in enumerate(projects):
            st.markdown(f"**{i+1}. Destination :** {p['destination']}")
            st.markdown(f" - Dates : {p['start_date']} → {p['end_date']}")
            st.markdown(f" - Préférences : {', '.join(p['preferences']) if p['preferences'] else 'Aucune'}")
            st.markdown("---")
