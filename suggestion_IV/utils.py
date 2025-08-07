import streamlit as st

# Stockage utilisateurs & projets dans session_state pour la démo
if "users" not in st.session_state:
    st.session_state["users"] = {}  # {username: {"password": ..., "projects": [...] } }
if "current_user" not in st.session_state:
    st.session_state["current_user"] = None

def signup(username, password):
    users = st.session_state["users"]
    if username in users:
        return False, "Ce nom d'utilisateur existe déjà."
    users[username] = {"password": password, "projects": []}
    st.session_state["users"] = users
    return True, "Inscription réussie !"

def login(username, password):
    users = st.session_state["users"]
    if username in users and users[username]["password"] == password:
        st.session_state["current_user"] = username
        return True, "Connexion réussie."
    return False, "Nom d'utilisateur ou mot de passe incorrect."

def logout():
    st.session_state["current_user"] = None

def save_project(project):
    user = st.session_state.get("current_user")
    if not user:
        return False, "Utilisateur non connecté."
    st.session_state["users"][user]["projects"].append(project)
    return True, "Itinéraire sauvegardé !"

def get_projects():
    user = st.session_state.get("current_user")
    if not user:
        return []
    return st.session_state["users"][user]["projects"]
