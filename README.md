<h1>Visual Quality Control IA — Contrôle Qualité d'accéssoires informatiques industriels par Vision par Ordinateur</h1>

<p>Application clé en main de détection d'objets et de contrôle qualité automatisé sur ligne de production, reposant sur <b>YOLOv11</b>, <b>Streamlit</b>, <b>PostgreSQL</b> et <b>Docker</b>.</p>

---

<h2>Valeur métier & Fonctionnalités</h2>
<ul>
  <li>
    <strong>Détection temps réel (CPU) :</strong> Identification automatisée de composants informatiques. Les classes correspondantes, telles que (<code>monitor</code>, <code>keyboard</code>, <code>mouse</code>, <code>headset</code>, <code>charger</code>, <code>usb</code>), sont affichées avec leurs boîtes englobantes et leurs scores de confiance.
  </li>
  <li>
    <strong>Double seuil de sécurité opérationnelle (Human-in-the-Loop) :</strong>
    <ul>
      <li><strong>Confiance ≥ 60 % :</strong> Validation automatique (<em>Conforme !</em>).</li>
      <li><strong>Confiance entre 35 % et 60 % :</strong> Escalade vers un opérateur humain (<em>Attention : A vérifier manuellement !</em>) afin de sécuriser les cas ambigus et éviter les faux rejets.</li>
      <li><strong>Confiance &lt; 35 % ou pièce absente :</strong> Rejet immédiat (<em>Non Conforme !</em>).</li>
    </ul>
  </li>
  <li>
    <strong>Traçabilité complète (Audit Qualité) :</strong> Enregistrement horodaté de chaque inspection dans <strong>PostgreSQL</strong> avec tableau de bord KPI et graphiques historiques interactifs.
  </li>
  <li>
    <strong>Déploiement isolé sur site :</strong> Architecture conteneurisée via <strong>Docker Compose</strong> fonctionnant en local sans dépendance cloud ni exposition des données industrielles.
  </li>
</ul>

---

<h2>Rapport de Performances du Modèle via YOLOv11s</h2>

<p>Le modèle de détection repose sur l'architecture <b>Ultralytics YOLOv11s</b>, fine-tunée sur un jeu de données personnalisé annoté via Roboflow (30 époques, résolution `640×640`).</p>

---

<h3> Métriques globales pour la Validation</h3>
<ul>
  <li> **mAP@50 global :** **84,7 %**</li>
  <li> **mAP@50-95 :** **59,6 %**</li>
  <li>**Précision moyenne (Box P) :** **74,5 %**</li>
  <li>- **Rappel moyen (Box R) :** **79,5 %**</li>
  <li>- **Vitesse d'inférence (CPU) :** **~197 ms / image**</li>
</ul>

<p>Dans l'ensemble le score global (87,7%) est un très bon score d'entrainement sur l'ensemble des objet. On peut constaté concernant les coubes de pertes (box_loss, cls_loss et dfl_loss) qu'elles descendent de manière régulière au fil des 30 épochs, aussi bien pour l'entrainement que pour la validations. Ce qui signifie que le modèle apprend bien et ne fait pas surapprentissage. On remarque aussi que les courbes (mAP50, précision, recall) montent encore à la 30eme époque. Entrainer le modèle sur 60 époch serait une piste à envisagé pour améliorait les résultats.
</p>

---

<h3>Analyse des performances par objet</h3>

<ul>
  <li><b>MONITOR (mAP : 0.995)</b> : Excellentes performances avec 100 % des écrans de test détectés.</li>
  <li><b>MOUSE (mAP : 0.913)</b> : Très bons résultats malgré quelques confusions avec les casques et l'arrière-plan.</li>
  <li><b>HEADSET (mAP : 0.942)</b> : Bonnes performances, mais 2 casques sur 6 sont confondus avec des souris.</li>
  <li><b>KEYBOARD (mAP : 0.839)</b> : Résultats satisfaisants, malgré 2 claviers sur 5 non détectés.</li>
  <li><b>CHARGER (mAP : 0.730)</b> : Performances plus faibles, avec 3 chargeurs sur 6 non détectés.</li>
  <li><b>USB (mAP : 0.662)</b> : Classe la moins performante, probablement en raison de la petite taille des objets et de leur faible représentation dans les données.</li></ul>
<p>On peut observé que le modèle bien qu'il présente de bonnes performances globales présente quelques faiblesses sur deux classes. (Charger, USB)</p>

<h3>Courbes d'apprentissage et Matrice de confusion</h3>

<img> src = "results.png" width = "30"%</img>
<img> src = "confusion_matrix_normalized.png" width = "30"%</img>

<h3>Les pistes d'améliorations pour le modèle</h3>
<ul>
  <li><b>Enrichissement des donnée:</b> : Il faudrait réduire le déséquilibre entre les classes en ajoutant 100 exemples au moins, surtout pour les classes faibles. Aussi, diversifier les conditions dans lesquelles les images ont été capturés (les éclairages, les angles). Enfin, il serait intéréssant d'ajouter des images sans materiel informatique avec des annotation vides pour limiter les fausses détections.</li>
  <li><b>Optimisation</b> : On pourrait augmenter le nombre d'époques jusqu'à 60 pour avoir un gain d'amélioration dans l'apprentissage du modèle.</li>
  <li><b>Data Augmentation</b> :Diversifier les données en ajoutant des données synthétiques ou faire de la transformations aux images existantes.</li>
</ul>

<h2>Architecture Technique</h2>
<ul>
    <li><strong>Vision par Ordinateur :</strong> Ultralytics YOLOv11s, OpenCV, Pillow, NumPy</li>
    <li><strong>Interface & Tableau de bord :</strong> Streamlit, Pandas</li>
    <li><strong>Base de données :</strong> PostgreSQL, Psycopg2</li>
    <li><strong>Conteneurisation & Tests :</strong> Docker, Docker Compose, Pytest</li>
</ul>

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

---

<h2>Installation et Lancement rapide du projet</h2>
<h3>1. Prérequis</h3>
<li><b>Docker</b> et <b>Docker Compose</b> installés sur la machine hôte.</li>

<h3>2. Configuration de l'environnement projet</h3>
Créez un fichier `.env` à la racine du projet avec vos identifiants PostgreSQL :
```env
POSTGRES_USER=admin
POSTGRES_PASSWORD=votre_mot_de_passe
POSTGRES_DB=quality_control_db
```

<h3>3. Démarrage de l'application</h3>
<p>Lancez la construction et le démarrage des services en arrière-plan :</p>
```bash
docker compose up -d --build
```
<p>Ouvrez ensuite votre navigateur à l'adresse : **`http://localhost:8501`**</p>

---

<h2>Tests automatisés</h2>

<p>Pour valider la logique métier du moteur de détection sans dépendance matérielle :</p>
```bash
python -m pytest tests/test_unitaire.py -v
```
