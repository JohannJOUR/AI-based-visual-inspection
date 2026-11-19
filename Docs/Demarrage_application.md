

**Comment relancer l'application en 2 étapes**



• Ouvrez votre terminal Ubuntu. Cliquez sur l'icône du terminal Ubuntu dans votre barre des tâches (ou ouvrez-le depuis le menu Démarrer).

• Démarrez vos conteneurs. Placez-vous dans le dossier du projet et lancez Docker Compose en arrière-plan (avec l'option -d) :



cd /mnt/c/Users/JOURNAUX/Desktop/projet\_IA/VisualQualityControlIA

docker compose up -d





* Vérifiez que les deux services tournent. Tapez la commande suivante pour confirmer que le conteneur web est bien actif (Up)

docker compose ps





Test dans le navigateur



Une fois que docker compose ps indique que le service web est en cours d'exécution, retournez sur votre navigateur Chrome et cliquez sur le bouton bleu Actualiser sur http://localhost:8501.

Si le conteneur web affiche le statut Exited dans docker compose ps, tapez docker compose logs web dans votre terminal Ubuntu et copiez-moi le message d'erreur pour que nous le corrigions ensemble.





