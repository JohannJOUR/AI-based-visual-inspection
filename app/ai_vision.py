import numpy as np
import pandas as pd
import cv2
from pathlib import Path
from typing import Any, Dict, List, Tuple, Union
from PIL import Image
from ultralytics import YOLO, models, settings

#I) GESTION DU CHEMIN DE DOSSIER ET DU MODELE
base_dir = Path(__file__).resolve().parent.parent
model_path = base_dir/"models"/"best_quality_model.pt"

def load_ai_vision_model(model_path: Union[str, Path] = model_path) -> YOLO:
    """Charge mon modèle YOLO pré-entrainé en mémoire. Il sera appelé
    une seule fois au démarrage grâce au cache de mon Streamlit."""
    path = Path(model_path)
    #Vérification de l'existence de mon modèle avant de lancer YOLO
    if not path.exists():
        raise FileNotFoundError(f"Le modèle YOLO est introuvable dans son emplacement: {path}")
    #Instanciation de mon modèle avec les poids pré-entrainés
    return YOLO(str(path))

def analyze_img(model: YOLO,
                image: Union[Image.Image, np.ndarray, str],
                conf_min: float = 0.35,
                conf_auto: float = 0.60) -> Dict[str, Any]:
        """Analyse une image avec mon modèle YOLO et retourne un dictionnaire complet prêt pour Streamlit et Postgre.
        Paramètres basés sur mes courbes de validation sur mon PDF:
        - conf_min (0.35) : Seuil plancher. Tout ce qui est en dessous est ignoré
          (bruit/décor).
        - conf_auto (0.60) : Seuil de validation automatique (pic de la courbe F1)."""

        # II) EXECUTION DE L'INFERENCE (parti prediction)
        # - conf=conf_min : YOLO filtre directement les détections peu fiables (< 35%).
        # - device="cpu" : Force l'exécution sur processeur pour correspondre à l'architecture Docker.
        # - verbose=False : Évite de polluer les logs du serveur avec les détails de chaque image.
        results = model.predict(source= image,
                                conf= conf_min,
                                device= "cpu",
                                verbose= False)

        #model.predict() renvoie une liste (car on peut lui passer plusieurs images)
        #comme j'envoie qu'une seule à la fois, je récupère le premier élément.
        result = results[0]

        # III) EXTRACTION DES RESULTATS (TENSEURS)
        detections = []
        confidences = []

        #Result.boxes contient toutes les boites englobantes(bounding boxes)
        for box in result.boxes:
             #Les données sortent sous forme de tenseurs PyTorch.
             #J'utilise [0] et int()/float() pour les convertir en nombres Python
             #Impératif pour JSON et PostgreSQL.
             class_id = int(box.cls[0])
             label = result.names[class_id] #Traduit l'ID(ex: 0) de classe en nom de classe(ex: "charger")
             score = float(box.conf[0]) #Score de confiance de la détection
             coords = [round(float(coord), 1) for coord in box.xyxy[0]] #Coordonnées de la boîte [x_min, y_min, x_max, y_max]
             detections.append(
                  { "label": label,
                   "confidence": round(score, 3),
                   "bbox": coords}
             )
             confidences.append(score)

             # IV) GENERATION DE L'IMAGE ANNOTEE POUR L'OPERATEUR
             # result.plot() dessine les rectangles, les labels et les scores sur l'image.
             annotated_bgr = result.plot()
             #On convertit en RGB
             annotated_rgb = cv2.cvtColor(annotated_bgr, cv2.COLOR_BGR2RGB)

             # V) LOGIQUE METIER DE CONTROLE QUALITE(arbre de décision)
             if len(detections) == 0:
                # Cas numéro 1: Aucun objet détecté au dessus de 35% (absente ou non conforme)
                Verdict = "Attention:Non conforme !"
                avg_confidence = 0.0
             else:
                #Calcul du score mouen de confiance des objets détectés(pour la BDD)
                avg_confidence = round(float(np.mean(confidences)), 3)

                #Cas numéro 2: Au moins un objet a un score entre 0.35 et 0.60 (zone d'intertitude)
                if min(confidences) < conf_auto:
                    verdict = "A vérifier manuellement !"
                #Cas numéro 3: Tous les objets détectés dépassent le seuil de 60% de confiance (fiabilité)
                else:
                    verdict = "Conforme !"

        # VI) RETOUR STRUCTURE POUR STREAMLIT ET POSTGRESQL
        return{
            "verdict": verdict,
            "confidence": avg_confidence,
            "detections": detections,
            "annotated_image": annotated_rgb
        }