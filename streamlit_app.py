import streamlit as st
import folium
import geopandas as gpd
from shapely.geometry import Point
import json
from streamlit.components.v1 import html

st.set_page_config(layout="wide")
st.title("Sélection d'un département en Île-de-France et activités touristiques")

@st.cache_data
def load_departements():
    url = "https://france-geojson.gregoiredavid.fr/repo/departements.geojson"
    gdf = gpd.read_file(url)
    # Filtrer les départements d'Île-de-France (codes 75,77,78,91,92,93,94,95)
    codes_idf = ['75','77','78','91','92','93','94','95']
    ile_de_france = gdf[gdf['code'].str[:2].isin(codes_idf)].copy()
    ile_de_france.reset_index(drop=True, inplace=True)
    return ile_de_france

departements = load_departements()

# Centrer la carte sur Paris
center = [48.85, 2.35]
m = folium.Map(location=center, zoom_start=9)

# Fonction pour colorer les départements
def style_function(feature):
    return {
        'fillColor': '#228B22',
        'color': 'black',
        'weight': 1,
        'fillOpacity': 0.5,
    }

def highlight_function(feature):
    return {
        'weight': 3,
        'color': 'blue',
        'fillOpacity': 0.7
    }

# Ajouter les départements avec popup et tooltip
def on_click(feature):
    # Cette fonction est pour JS, on gère la sélection via JS plus bas
    pass

geojson = folium.GeoJson(
    data=json.loads(departements.to_json()),
    name="Départements Île-de-France",
    style_function=style_function,
    highlight_function=highlight_function,
    tooltip=folium.GeoJsonTooltip(fields=['nom'], labels=False),
)

m.add_child(geojson)

# Ajouter un script JS pour gérer le clic sur un département et envoyer le nom à Streamlit via window.parent.postMessage
click_js = """
function onEachFeature(feature, layer) {
    layer.on({
        click: function(e) {
            const deptName = feature.properties.nom;
            // Envoyer le nom du département à Streamlit
            window.parent.postMessage({type: 'dept_click', dept: deptName}, '*');
        }
    });
}
"""

# Injecter le JS dans la carte
geojson.add_child(folium.features.GeoJsonPopup(fields=['nom']))
geojson.add_child(folium.features.GeoJsonTooltip(fields=['nom']))

geojson = folium.GeoJson(
    data=json.loads(departements.to_json()),
    name="Départements Île-de-France",
    style_function=style_function,
    highlight_function=highlight_function,
    tooltip=folium.GeoJsonTooltip(fields=['nom'], labels=False),
)

# Classe MacroElement pour gérer le clic JS
from branca.element import MacroElement
from jinja2 import Template

class ClickForDept(MacroElement):
    _template = Template(u"""
        {% macro script(this, kwargs) %}
        function onEachFeature(feature, layer) {
            layer.on({
                click: function(e) {
                    const deptName = feature.properties.nom;
                    window.parent.postMessage({type: 'dept_click', dept: deptName}, '*');
                }
            });
        }
        {{this._parent.get_name()}}.eachLayer(function(layer){
            onEachFeature(layer.feature, layer);
        });
        {% endmacro %}
    """)

click_for_dept = ClickForDept()
geojson.add_child(click_for_dept)

m.add_child(geojson)

# Afficher la carte dans Streamlit via st.components.v1.html
map_html = m.get_root().render()

# Container pour stocker le département sélectionné
if 'selected_dept' not in st.session_state:
    st.session_state.selected_dept = None

# Composant HTML avec écouteur JS pour récupérer le message postMessage
html_code = f"""
{map_html}
<script>
window.addEventListener('message', event => {{
    if(event.data.type === 'dept_click') {{
        const dept = event.data.dept;
        // Envoyer le département à Streamlit via Streamlit.setComponentValue (non dispo ici)
        // On utilise Streamlit.setComponentValue dans un vrai composant, ici on utilise Streamlit.setComponentValue via un hack:
        // Comme on ne peut pas directement appeler Python, on utilise Streamlit's experimental API via window.parent.postMessage
        // Donc on stocke dans un input caché
        const input = document.getElementById('dept_input');
        if(input) {{
            input.value = dept;
            input.dispatchEvent(new Event('change'));
        }}
    }}
}});
</script>
<input type="text" id="dept_input" style="display:none" />
"""

# Afficher le HTML
html(html_code, height=600)

# Récupérer la valeur du département sélectionné via un widget caché
selected_dept = st.text_input("Département sélectionné (cliquez sur la carte)", value=st.session_state.selected_dept, key="dept_input")

if selected_dept:
    st.session_state.selected_dept = selected_dept
    st.success(f"Département sélectionné : {selected_dept}")

    # Choix des activités touristiques
    st.subheader("Choisissez les activités touristiques que vous souhaitez faire")
    activities = [
        "Commerce",
        "Restauration",
        "Musées",
        "Activités sportives",
        "Théâtres",
        "Parcs et jardins",
        "Monuments historiques",
        "Événements culturels"
    ]
    selected_activities = st.multiselect("Activités", activities)

    if selected_activities:
        st.write(f"Vous avez choisi les activités suivantes dans le département {selected_dept} :")
        for act in selected_activities:
            st.write(f"- {act}")
else:
    st.info("Veuillez cliquer sur un département en Île-de-France sur la carte pour commencer.")
