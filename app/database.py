"""Fichier pour Etablir une connexion sécurisée
en récupèrant mes id caché dans le .env 
en ouvrant un canal de communication
#vers le conteneur POSTGRE(visual_quality_df)"""

"""Définir le plan de la table en décrivant ma table
comme une simple classe Python. Créer auto dans le Posgre
au démarage"""

"""Fournir les fonction pretes à l'emploi (injectios SQL) en offrant
à mon interface 2 simples outils et sécurité contre 
le piratage"""

import os
from datetime import datetime, timezone
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker

#1) Récupération de mes identifiants depuis les variables d'environnement(.env)
USER = os.getenv("POSTGRES_USER", "admin")
PASSWORD = os.getenv("POSTGRES_PASSWORD", "Vergiledante+14")
DB_NAME = os.getenv("POSTGRES_DB", "visual_qualily_db")

HOST = "visual_qualily_db"
PORT = "5432"
DATABASE_URL = f"postgresql+psycopg2://{USER}:{PASSWORD}@{HOST}:{PORT}/{DB_NAME}"

#2) Création de mon moteur de connexion SQLAlchemy
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

#3) Définition de la structure de ma table
class Inspection(Base):
    __tablename__ = "inspections"

    id = Column(Integer, primary_key= True, index= True)
    created_at = Column(DateTime(timezone= True), default= lambda:datetime.now(timezone.utc))
    img_name = Column(String, nullable= False)
    predict = Column(String, nullable= False)
    confidence = Column(Float, nullable= False)

#4) Création auto de ma table si elle n'existe pas
def init_db_auto():
    Base.metadata.create_all(bind= engine)

#5) Création d'une fonction pour enregistrer le résultat d'une analyse IA
def save_inspectionrecording_analysis(img_name: str, predict: str, confidence: float):
    db = SessionLocal()
    try:
        new_record = Inspection(
            img_name = img_name,
            predict = predict,
            confidence = confidence)
        db.add(new_record)
        db.commit()
        db.refresh(new_record)
        return new_record
    finally:
        db.close()
#6) Fonction pour récupérer les dernières analyses d'enregistrement
def get_update_analysis_record(limit: int = 10):
    db= SessionLocal()
    try:
        return db.query(Inspection).order_by(Inspection.created_at.desc()).limit(limit).all()
    finally:
        db.close()