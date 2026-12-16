# Visual Quality Control IA — Contrôle Qualité d'accéssoires informatiques industriels par Vision par Ordinateur

Application clé en main de détection d'objets et de contrôle qualité automatisé sur ligne de production, reposant sur **YOLOv11**, **Streamlit**, **PostgreSQL** et **Docker**.

---

## Valeur métier & Fonctionnalités
- **Détection temps réel (CPU) :** Identification automatisée de composants informatiques. Les classes correspondantes, telles que (`monitor`, `keyboard`, `mouse`, `headset`, `charger`, `usb`) avec leurs boîtes englobantes et leurs scores de confiance.
- **Double seuil de sécurité opérationnelle (Human-in-the-Loop) :**
  - **Confiance ≥ 60 % :** Validation automatique (*Conforme !*).
  - **Confiance entre 35 % et 60 % :** Escalade vers un opérateur humain (*Attention : A vérifier manuellement !*) afin de sécuriser les cas ambigus et éviter les faux rejets.
  - **Confiance < 35 % ou pièce absente :** Rejet immédiat (*Non Conforme !*).
- **Traçabilité complète (Audit Qualité) :** Enregistrement horodaté de chaque inspection dans **PostgreSQL** avec tableau de bord KPI et graphiques historiques interactifs.
- **Déploiement isolé sur site :** Architecture conteneurisée via **Docker Compose** fonctionnant en local sans dépendance cloud ni exposition des données industrielles.

---

## Rapport de Performances du Modèle via YOLOv11s

Le modèle de détection repose sur l'architecture **Ultralytics YOLOv11s**, fine-tunée sur un jeu de données personnalisé annoté via Roboflow (30 époques, résolution `640×640`).

### Métriques globales pour la Validation
- **mAP@50 global :** **84,7 %**
- **mAP@50-95 :** **59,6 %**
- **Précision moyenne (Box P) :** **74,5 %**
- **Rappel moyen (Box R) :** **79,5 %**
- **Vitesse d'inférence (CPU) :** **~197 ms / image**

### Détail des performances par classe

| Classe | Précision | Rappel | mAP@50 | mAP@50-95 |
| :--- | :---: | :---: | :---: | :---: |
| **monitor** | 84,0 % | 100 % | **99,5 %** | 73,3 % |
| **headset** | 84,9 % | 83,3 % | **94,2 %** | 73,8 % |
| **mouse** | 54,4 % | 100 % | **91,3 %** | 74,4 % |
| **keyboard** | 64,4 % | 60,0 % | **83,9 %** | 56,0 % |
| **charger** | 100 % | 58,6 % | **73,0 %** | 38,2 % |
| **usb** | 59,0 % | 75,0 % | **66,2 %** | 42,0 % |

### Courbes d'apprentissage et Matrice de confusion

![Courbes d'entraînement](Docs/results.png)
![Matrice de confusion normalisée](Docs/confusion_matrix_normalized.png)

> **Analyse technique :** Les courbes de perte (`train_loss` et `val_loss`) convergent régulièrement sans surapprentissage (*overfitting*). L'analyse de la courbe F1-Confidence justifie le choix du seuil de validation automatique à **0,60**, garantissant un équilibre optimal entre précision et rappel.

---

## Architecture Technique
- **Vision par Ordinateur :** Ultralytics YOLOv11s, OpenCV, Pillow, NumPy
- **Interface & Tableau de bord :** Streamlit, Pandas
- **Base de données :** PostgreSQL, Psycopg2
- **Conteneurisation & Tests :** Docker, Docker Compose, Pytest

```text
VisualQualityControlIA/
├── app/
│   ├── ai_vision.py       # Chargement du modèle YOLO11s et logique de décision métier
│   ├── database.py        # Connexion PostgreSQL et gestion des enregistrements
│   └── main.py            # Interface opérateur Streamlit et dashboard statistique
├── models/
│   └── best_quality_model.pt  # Poids entraînés du modèle YOLOv11s
├── tests/
│   └── test_unitaire.py   # Tests unitaires automatisés (Pytest)
├── Docs/                  # Rapports de métriques et graphiques d'entraînement
├── Dockerfile             # Image applicative Python / Streamlit / YOLO
├── docker-compose.yml     # Orchestration des conteneurs Web et PostgreSQL
└── requirements.txt       # Dépendances Python
```

---

## Installation et Lancement rapide du projet

### 1. Prérequis
- **Docker** et **Docker Compose** installés sur la machine hôte.

### 2. Configuration de l'environnement projet
Créez un fichier `.env` à la racine du projet avec vos identifiants PostgreSQL :
```env
POSTGRES_USER=admin
POSTGRES_PASSWORD=votre_mot_de_passe
POSTGRES_DB=quality_control_db
```

### 3. Démarrage de l'application
Lancez la construction et le démarrage des services en arrière-plan :
```bash
docker compose up -d --build
```
Ouvrez ensuite votre navigateur à l'adresse : **`http://localhost:8501`**

---

## 🧪 Tests automatisés

Pour valider la logique métier du moteur de détection sans dépendance matérielle :
```bash
python -m pytest tests/test_unitaire.py -v
```
