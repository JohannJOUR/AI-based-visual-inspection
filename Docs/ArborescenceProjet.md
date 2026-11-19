**VisualQualityControlIA/          <-- RACINE DU PROJET (Infrastructure \& Config)**

│

├── .env                         <-- Secrets \& mots de passe (JAMAIS sur Git)

├── .gitignore                   <-- Liste des fichiers ignorés par Git

├── Dockerfile                   <-- Recette d'installation de l'environnement Python

├── docker-compose.yml           <-- Orchestration des conteneurs (Web + Base de données)

├── requirements.txt             <-- Liste exacte des bibliothèques Python requises

├── README.md                    <-- Documentation vitrine du projet (installation, usage)

│

├── **app/**                         <-- COEUR DE L'APPLICATION (Code source de production)

│   ├── \_\_init\_\_.py              <-- Indique à Python que 'app' est un module propre

│   ├── main.py                  <-- Interface utilisateur (Streamlit) : affichage \& interactions

│   ├── database.py              <-- Couche Données (SQLAlchemy) : connexion \& requêtes SQL

│   └── vision\_engine.py         <-- Couche IA (Deep Learning) : chargement modèle \& prédictions

│

├── **models/**                      <-- POIDS DES MODÈLES IA

│   └── yolov8n.pt               <-- Fichiers binaires des modèles entraînés (ignorés par Git si lourds)

│

├── **notebooks/**                   <-- LABORATOIRE D'EXPÉRIMENTATION

│   └── exploration\_modele.ipynb <-- Tests rapides, graphiques et essais avant de coder dans app/

│

└── **tests/**                       <-- CONTRÔLE QUALITÉ DU CODE

&#x20;   └── test\_database.py         <-- Tests automatisés (pytest) pour vérifier que rien ne casse



