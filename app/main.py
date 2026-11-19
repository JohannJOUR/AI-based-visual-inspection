"""Le visage du projet (interface utilisateur).
C'est le point d'entrée unique. Dans Dockerfile, la ligne
CMD['Streamlit', 'run, 'main.py ...] demande à Docker
de démarrer ce fichier précis. Sans lui, le serveur web ne sait pas
quoi afficher.

Il traduit le code en page Web. Grace à Streamlit, main.py transforme
le code Python en page Web intéractive automatiquement sans l'usage de l'HTML/CSS

Il relie mes briques techniques entre elles. main.py ne fait aucun calcul complex
ni aucune requête SQL directe. Il se contente d'appeler des fonctions propres que
j'ai préparées ailleurs (comme save_inspectionrecording_analysis) dans
mon database.py et dans la fonction analyze_img() dans vision_engine.py"""

import streamlit as st
from PIL import Image
import pandas as pd
from database import init_db_auto, save_inspectionrecording_analysis, get_update_analysis_record
from ai_vision import load_ai_vision_model, analyze_img


st.set_page_config(page_title= "Contrôle de qualité visuel IA",
                   layout= "wide")
#1) J'initialise la BDD PostGre
init_db_auto()

#2) Chargement et mise en cache de mon modèle YOLO
@st.cache_resource
def get_model():
    return load_ai_vision_model()

model = get_model()
st.title("Application de controle de qualité visuel par IA")

#Barre latérale: réglage métier
st.sidebar.header("Paramètre de contrôle")
threshold = st.sidebar.slider("Seuil de confiance minimal (%)",
                               min_value= 10,
                               max_value= 99,
                               value= 70,
                               step= 1) / 100.0
#Interface avec deux onglets
tab1, tab2= st.tabs(["Contrôle en direct", "Historique & Statistique"])

with tab1:
    uploaded_file = st.file_uploader("Téléchargez une image du produit ou colis",
                                      type = ["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        img = Image.open(uploaded_file)
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Image d'origine produit")
            st.image(image= img, use_column_width= True)

        if st.button("Lancer l'inspection", type= "primary"):
            with st.spinner("Analyse en cours..."):
                verdict, confidence, annot_img = analyze_img(model, img, threshold)
                save_inspectionrecording_analysis(uploaded_file.name, verdict, confidence)


            with col2:
                st.subheader("Diagnostique de l'IA")
                st.image(annot_img, use_column_width= True)
                if verdict == "Conforme":
                    st.success(f"Verdict : **{verdict}** (Confiance : {confidence*100:.1f} %)")
                else:
                    st.error(f"Verdict : **{verdict}** (Confiance : {confidence*100:.1f} %)")  

with tab2:
    st.subheader("Dernière inspections enregistrées")
    records = get_update_analysis_record(limit= 50)
    if records:
        df = pd.DataFrame([
            {
                "ID": r.id,
                "Date": r.created_at.strftime("%Y-%m-%d %H:%M:%S"),
                "Fichier" : r.image_name,
                "Verdict": r.prediction,
                "Confiance (%)": round(r.confidence * 100, 1)
            }
            for r in records
        ])
        st.dataframe(df, use_container_width= True)
    else:
        st.info("Aucune inspection enregistrée pour le moment")
