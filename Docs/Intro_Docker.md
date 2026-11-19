# **Docker** 



C'est une techno qui permet de gérer des conteneurs. Et permet d'augmenter la vitesse de déploiement d'environnement.



Les avantage:

* ***facilitation de set up d'un environnement.*** Pour éviter des conflit de version selon nos projet. Eviter les gestions de dépendance. On va pouvoir avoir nos projet avec leurs propres environnements adaptés, sans ce prendre la tête car il seront isoler dans leurs propres conteneurs.
* ***Partager notre travail*** sans que les personnes ce prennent la tête à configuré la liste dépendances ou librairies. Eviter la fameuse phrase(Mais ca avait marché chez moi!). Il faut juste que les gens ont possède Docker. Par la suite on partage "Image" ou "Dockerfile".



* ***Ca minimise les risques de crasher en production***. Des problème de crash de service lorsqu'il produit de la valeur. Car une fois que l'on a créer le service A, on va le tester. Et si la phase de teste est validé, il passera donc les test au niveau B et par conséquent en production.







**Dockerfile:** ***C'est la recette de fabrication***. Il construit l'Image de l'application. C'est un fichier texte qui donne des instructions étape par étape à Docker pour préparer l'environnement de ton code. "De quoi mon appli a t-elle besoin pour fonctionner?"

• Exemples d'instructions *: Partir d'un système Linux léger, installer Python ou Node.js, copier le code de ton projet, installer les dépendances, et définir la commande de démarrage.*

• Résultat : Une image autonome et prête à l'emploi.



Dockerfile(recette de cuisine) -> Construit une image (un seul service/application)







**Docker-compose.yml : Le chef d'orchestre**. C'est gérer est relier plusieurs conteneurs en même temps. Tu décris toute ton architecture dans ce fichier. Il répond à la question : « Comment tous mes services doivent-ils fonctionner ensemble ? »

• Exemples de configuration : *Lancer ton site web (créé grâce à ton Dockerfile) + une base de données PostgreSQL + les connecter sur le même réseau interne + sauvegarder les données sur ton disque dur.*

• Résultat : Avec une seule commande (docker compose up), tout ton projet démarre d'un coup.



docker-compose.yml(plan de salle et le service resto) -> Executer et Relier plusieurs conteneurs(ensemble de l'architecture comme app+BDD)



Conteneur:



\--------------------------------------------------------------------

Sources:



initiation au Docker: https://docs.docker.com/compose/gettingstarted/







