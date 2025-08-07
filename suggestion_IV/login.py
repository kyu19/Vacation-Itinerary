import streamlit as st
from suggestion_IV.utils import signup, login, logout

st.title("🔐 Connexion / Inscription")

if st.session_state["current_user"]:
    st.success(f"Connecté en tant que {st.session_state['current_user']}")
    if st.button("Se déconnecter"):
        logout()
        st.experimental_rerun()
else:
    tab1, tab2 = st.tabs(["Connexion", "Inscription"])

    with tab1:
        st.subheader("Connexion")
        username = st.text_input("Nom d'utilisateur", key="login_user")
        password = st.text_input("Mot de passe", type="password", key="login_pass")
        if st.button("Se connecter"):
            success, msg = login(username, password)
            if success:
                st.success(msg)
                st.experimental_rerun()
            else:
                st.error(msg)

    with tab2:
        st.subheader("Inscription")
        new_user = st.text_input("Nom d'utilisateur", key="signup_user")
        new_pass = st.text_input("Mot de passe", type="password", key="signup_pass")
        if st.button("S'inscrire"):
            success, msg = signup(new_user, new_pass)
            if success:
                st.success(msg)
            else:
                st.error(msg)
