from pathlib import Path
from typing import Any, Dict, Union
import cv2
import numpy as np
from PIL import Image
from ultralytics import YOLO

# I) GESTION DU CHEMIN DE DOSSIER ET DU MODELE
base_dir = Path(__file__).resolve().parent.parent
model_path = base_dir / "models" / "best_quality_model.pt"

def load_ai_vision_model(model_path: Union[str, Path] = model_path) -> YOLO:
  """Charge mon modèle YOLO pré-entrainé en mémoire."""
  path = Path(model_path)
  if not path.exists():
    raise FileNotFoundError(
        f"Le modèle YOLO est introuvable dans son emplacement: {path}"
    )
  return YOLO(str(path))

def analyze_img(
    model: YOLO,
    image: Union[Image.Image, np.ndarray, str],
    conf_min: float = 0.35,
    conf_auto: float = 0.70,
) -> Dict[str, Any]:
  """Analyse une image avec mon modèle YOLO et retourne un dictionnaire complet."""

  # II) EXECUTION DE L'INFERENCE
  results = model.predict(
      source=image, conf=conf_min, device="cpu", verbose=False
  )
  result = results[0]

  # III) EXTRACTION DES RESULTATS
  detections = []
  confidences = []

  for box in result.boxes:
    class_id = int(box.cls[0])
    label = result.names[class_id]
    score = float(box.conf[0])
    coords = [round(float(coord), 1) for coord in box.xyxy[0]]
    detections.append(
        {"label": label, "confidence": round(score, 3), "bbox": coords}
    )
    confidences.append(score)

  # IV) GENERATION DE L'IMAGE ANNOTEE (en dehors de la boucle for !)
  annotated_bgr = result.plot()
  annotated_rgb = cv2.cvtColor(annotated_bgr, cv2.COLOR_BGR2RGB)

  # V) LOGIQUE METIER DE CONTROLE QUALITE
  if len(detections) == 0:
    verdict = "Attention:Non conforme !"
    avg_confidence = 0.0
  else:
    avg_confidence = round(float(np.mean(confidences)), 3)
    if min(confidences) < conf_auto:
      verdict = "A vérifier manuellement !"
    else:
      verdict = "Conforme !"

  # VI) RETOUR STRUCTURE
  return {
      "verdict": verdict,
      "confidence": avg_confidence,
      "detections": detections,
      "annotated_image": annotated_rgb,
  }