#   Projet Explication
Ce projet vise à créer un ETL systeme et un Sentiment Analysis ainsi qu'un dashboard Power BI pour établir le genre et recueillir les avis des clients sur le films Netflix en tout genre. Pour cela on utilisera le système de partitions Kafka pour router les données vers la bd et le dashboard.

### Pré-requis

1.  Installez Kafka

Pour installer Kafka, suivez l'un des liens ci-dessous :
> Lien 1 (Sans Zookeeper): https://computingforgeeks.com/install-kafka-ubuntu/#google_vignette </br>
> Lien 2 (Avec Zookeeper): https://manishankarjaiswal.medium.com/installing-and-running-apache-kafka-on-ubuntu-a-step-by-step-guide-part-2-d2d756c74192

Pour voir si Kafka a bien reçu les données, tapez la commande suivante (une fois que vous avez activé Kafka):

/opt/kafka/bin/kafka-console-consumer.sh \
  --topic "nom_du_topic" \
  --from-beginning \
  --bootstrap-server localhost:9092

1.  Les dépendances

Assurez-vous d'avoir ces dépendances dans votre environnement Python :
-   Scikit-learn
-   Pandas
-   Notebook
-   Kafka-python
-   Kafka-python-ng
-   Seaborn
-   Matplotlib
-   Requests
-   Psycopg2

3.  Installez PostgreSQL

Pour réaliser notre travail, nous avons besoin de postgresql pour stocker nos données. De fait vous devrez installer postgre sur votre ordinateur pour fonctionner:
> Lien PostgreSQL v18.x : https://medium.com/@munirahmad9959/install-the-latest-postgresql-psql-18-on-ubuntu-24-04-noble-73ffb81e4dc2

Pour une configuration plus poussée de PostgreSQL, vous pouvez visiter ces liens :
> https://dev.to/topeogunleye/how-to-install-postgresql-18-on-ubuntu-2404-1doc
> https://medium.com/@rhetal/basic-postgresql-setup-installation-users-access-and-backup-on-ubuntu-24-04-8c328dca9ac0

### Lancement

-   Lancez votre serveur Kafka avant de lancer les codes (sinon vous aurez une erreur "NoBrokersAvailable") provenant de votre environnement Python.
-   Exécuter le(s) code(s) provenant des pages

1.  PostgreSQL

Merci de créer, dans l'ordre:
-   une base de donnée nommée : <span style='color: orange'>moviestream</span>
-   un utilisateur nommé :  <span style='color: orange'>usermovie</span>
-   un mot de passe utilisateur équivalent à : <span style='color: orange'>12345</span>
-   confiez lui tous les droits sur la base de donnée en utilisant la commande : GRANT ALL PRIVILEGES <span style='color: green'>nomDb</span> TO <span style='color: green'> usermovie </span>.

##### Note : N'oubliez de vérifier et de vous assurer que le port utilisé par Kafka est le même que celui utilisé dans le code c'est-à-dire 9092.