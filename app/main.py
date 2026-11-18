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
from database import init_db_auto, save_inspectionrecording_analysis, get_update_analysis_record

st.set_page_config(page_title= "Contrôle de qualité visuel IA",
                   layout= "wide")
st.title("Application de controle de qualité visuel par IA")

#1) Création de la table au démarrage
try:
    init_db_auto()
    st.success("La connexion à Postgre est établie et la table 'inspections' prête.")
except Exception as e:
    st.error(f"Il y a une erreur de connexion à la base : {e}")

#2) Test d'écriture dans la base
if st.button("Tester un enregistrement en base"):
    save_inspectionrecording_analysis("test_colis_01.jpg", "Conforme", 0.98)
    st.toast("Enregistrement ajouté dans Postgre.")

#3) Test de lecture depuis la base
st.subheader("Historique des tests effectués et enregistrés.")
records = get_update_analysis_record()

if records:
    for r in records:
        st.write(f"**ID {r.id}** | {r.created_at.strftime('%H:%M:%S')} | {r.img_name} -> **{r.predict}** ({r.confidence*100:.1f}%)")
else:
    st.info("Aucun enregistrement pour le moment. Cliquez sur le bouton ci-dessus pour tester.")