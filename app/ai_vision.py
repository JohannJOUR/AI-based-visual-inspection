"""Ce script va contenir ma logique du DeepLearning 
isolement de l'inferface web ainsi que de la BDD.

4 objectifs:
1)Charge le modèle(load_ai_vision_model): initialise le modèle pré-entrainé YOLO. En isolant cette fonction
cela va permettre à Streamlit de mettre en mémoire cache pour ne pas recharger le modèle
à chaque clic.

2)Prétraiter les images(img_analysis):Les images/photos envoyées par l'utilisateurs
ont des formats variés. Le script va convertir proprement chaque image
en un tableau de math(numpy RGB) compréhensible par mon modèle.

3)Exécuter l'inférence et dessiner les preuves. Lance la prédiction du modèle sur l'image,
récupère aussi les coordonnées des objtes détectés et génère une nouvelle image
annotée avec les Boxes de détection et les pourcentages de confiance.

4)Applique la règle du métier qualité: Traduit les maths brutes de l'IA en une décision claire
pour l'usine(Conforme/Non conforme!) en comparant le score de confiance détecté au
seuil minimal fixé par le responsable qualité"""

import cv2
import numpy as np
from PIL import Image
from ultralytics import YOLO, settings

#1. Chargement de mon modèle pré entrainer YOLO
settings.update({"weights_dir": "/models"})
def load_ai_vision_model():
    return YOLO(r"/models/yolo11s.pt")

#2. Analyse complète d'une image et application
def analyze_img(model, uploaded_img: Image.Image, confidence_threshold: float = 0.70):
    """Analyse une image PIL avec YOLO et retourne:
    - le verdict ('Conforme' ou 'Non Conforme!')
    - score de confiance max
    - et l'image annotée (format RGB pour Streamlit)"""
    #Conversion de l'image en tableau Numpy RBG
    img_array = np.array(uploaded_img.convert("RGB"))
    #Exécution de l'inférence
    results = model.predict(source= img_array,
                            conf= 0.25,
                            verbose= False)
    result = results
    #Génération de l'image avec les Boxes(conversion BGR en RGB)
    annot_bgr = result.plot()
    annot_rgb = cv2.cvtColor(annot_bgr, cv2.COLOR_BGR2RGB)
    #Extraction des scores de confiance et décision métier
    boxes= result.boxes
    if boxes is not None and len(boxes) > 0:
        max_conf = float(boxes.conf.max().item())
        if max_conf >= confidence_threshold:
            verdict= "Conforme"
        else:
            verdict= "Non Conforme !" ("La confiance est insuffisante")
    else:
        max_conf= 0.0
        verdict= "Non Conforme !(Aucun objet conforme a été détecté)"
    return verdict, max_conf, annot_rgb