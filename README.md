# Top Spot : Back End

Squelette de l'API Top Spot (parcours Python). Il fournit l'infrastructure et l'architecture en couches, sans aucun code métier : vous écrivez toutes les entités, tous les services et toutes les routes.

**Étudiant 1** : Miranda Douriet
**Étudiant 2** : 

## Stack

- Python 3.13, uv (dépendances et environnement virtuel)
- FastAPI et uvicorn (API REST)
- SQLAlchemy (mode asynchrone) et MariaDB
- Pydantic (validation)
- Docker et Docker Compose

## Lancement

```sh
cp .env.example .env
docker compose up --build
```

| Service | URL |
| --- | --- |
| API | <http://localhost:3000> |
| Santé de l'API | <http://localhost:3000/health> |
| Adminer | <http://localhost:8080> (serveur : mariadb) |

Les fichiers de **src/** sont montés dans le conteneur : l'API redémarre à chaque modification. Après l'ajout d'une dépendance (`uv add ...`), relancez avec `docker compose up --build` pour l'installer dans l'image.

Installation des dépendances sur la machine (autocomplétion de l'éditeur), vérification des types et formatage :

```sh
uv sync
uv run mypy src
uv run ruff format src
```

Lancement sans Docker, contre une MariaDB accessible sur `localhost` (`DB_HOST=localhost` dans **.env**) :

```sh
uv run --env-file .env uvicorn index:app --app-dir src --port 3000 --reload
```

## Tests avec Bruno

La collection **top-spot** complète est fournie dans le dossier **bruno/** avec un environnement **local** pointant vers <http://localhost:3000>. Elle constitue le contrat de l'API finale et contient dès le départ les scénarios des quatre TD back end.

Au premier lancement du starter kit, seule la requête **GET /health** est attendue en succès. Les autres requêtes échouent tant que les fonctionnalités correspondantes ne sont pas implémentées : utilisez-les progressivement, sans modifier le contrat attendu.

| Séance | Requêtes à utiliser |
| --- | --- |
| TD01 | `GET /`, santé et dossier **categories** |
| TD02 | dossiers **auth** et **me** |
| TD03 | dossier **places**, upload de fichiers et `GET /me/places` |
| TD04 | dossiers **ratings** et **moderation** |

Pour les scénarios enchaînés, exécutez d'abord les connexions du dossier **auth**, puis la création du spot dans **places**, avant **ratings** et **moderation**. Les scripts *post-response* fournis conservent les tokens et les identifiants nécessaires aux requêtes suivantes.

## Éléments fournis

Ces éléments techniques sont déjà en place : vous les utilisez sans les réécrire.

| Élément | Fichier | Séance |
| --- | --- | --- |

| Route **GET /** (identification de l'API) | **src/presentation/http/routes/home_routes.py** | TD01 |

| **get_jwt_secret()** : lecture de **JWT_SECRET** | **src/application/services/jwt_secret.py** | TD02 |

| Colonnes `decimal` lues en **float** : `mapped_column(Numeric(9, 6, asdecimal=False))` (sans **asdecimal=False**, SQLAlchemy renvoie des **Decimal**) | à utiliser dans vos entités de **src/domain** | TD03 |

| Volume **uploads**, **UPLOAD_DIR** et service des photos sur **/uploads/\*** | **docker-compose.yml**, **.env.example**, **src/app.py** | TD03 |

## Architecture

| Couche | Dossier | Rôle |
| --- | --- | --- |
| Domaine | src/domain | entites et refles metier |
| Application | src/application| cas d'utilisation, erreurs du metiere, orchestration|
| Persistance | src/persistance/madriadb| acces a BDD |
| Présentation | src/presentation/http| http = routes, controleurs, validation, codes de statud|

## Conventions

- **Enveloppe de réponse** : `{ success: true, data, message }` en cas de succès, `{ success: false, error }` en cas d'erreur (**src/presentation/http/response.py**).
- **Validation** : toute donnée reçue est validée avec un schéma Pydantic et la fonction **validate()** (**src/presentation/http/validate.py**), qui renvoie **400** en cas d'échec.
- **Erreurs métier** : les services lèvent des sous-classes de **AppError** (**src/application/errors**), qui ignorent HTTP. Les entités lèvent des sous-classes de **DomainError** (**src/domain/errors**), et non d'**AppError**, pour que le domaine ne dépende d'aucune autre couche. Les contrôleurs les traduisent en **HTTPException** avec le code correspondant.
- **Contrôleurs** : une classe par cas d'utilisation, avec une méthode **async handle(self, request: Request)**. Le service est reçu dans le constructeur.
- **Routeurs** : un **APIRouter** par ressource dans **src/presentation/http/routes**, qui construit son service et ses contrôleurs, puis est monté dans **src/app.py**.
- **Entités** : chaque entité de **src/domain** hérite de **Entity** et est déclarée dans **ENTITIES** (**src/persistence/mariadb/data_source.py**).
- **DTO** : un service ne renvoie jamais une entité à la couche de présentation. Les classes de données d'entrée vont dans **src/application/services/dtos/inputs**. En sortie, un **TypedDict** **XDto** et sa fonction **to_x_dto()** (**src/application/services/dtos/outputs**) déclarent et construisent la forme exposée à partir de l'entité, ce qui est utile dès qu'un champ ne doit pas être sérialisé tel quel (mot de passe, relation trop complète, date).
- **Nommage** : **snake_case** pour les modules, fonctions et attributs Python, **PascalCase** pour les classes, **camelCase** pour les champs du JSON exposé par l'API.

## Tableau de bord

- TD réalisés : TD01 et TD02 (fonctionnels dans Bruno), TD03 quasicomplete.
- Fonctionnalités manquantes ou non fonctionnelles : 
create_place_controller.py` manquant a completer. l'exécution complète de la collection.Bruno n'arrete pas
  - Parties facultatives (filtre par catégorie, `GET /me/places`).
  - TD04 seulement démarré.

- Difficultés rencontrées : 
Adaptation des consignes et exemples fournis en TypeScript vers la stack Python ex.conventions de nommage snake_case, typage avec Pydantic, relations et types comme numeric dans sqalchemy. Mise en place de la connexion et des tokens jwt : "access_token_payload.py" et bug de nomme sur middleware d'authentification et l'upload de photos.

## Comptes de test

| Email | Password | Role |
| Modérateur | "moderator@topspot.dev" | "moderator-demo-pwd" |
| Contributeur | "contributor@topspot.dev" | "contributor-demo-pwd" |

## Choix de conception

Python (PyJWT, Pydantic, bcrypt)

J'ai choisi Python car c'est un langage que je suis encore en train d'apprendre et que je souhaite mieux maîtriser avant de passer à un autre langage sur un projet complet.


## Usage de l'IA générative

Usages ayant influencé la réalisation, propositions retenues et vérifications effectuées : à compléter.

Utilise comment aide socratique pour verifier si la logique du code cetait bien, sur le points plus faible a comprendre aussi comme traduire la consigne. Principalement dans la moment de connection et token JWT sur "access_token_payload.py", trouvez des error pour l'appelle GET Bruno aussi pour l'importation des format datetime et convetions de Typescript a Python 


## Questions de compréhension

**TD02**
1. Pourquoi login renvoie-t-il le même message que l'email soit inconnu ou que le mot de passe soit faux ?
Pour des raisons de sécurité : si le message était différent, un attaquant pourrait deviner quelles adresses email existent dans la base de données

2. Pourquoi GET /me lit-il l'identifiant de l'utilisateur dans le token, et jamais dans l'URL ni dans le corps de la requête ?
Parce que l'URL et le corps de la requête sont faciles à modifier mais le token est signé et vérifié par le serveur avant d'être donné à l'utilisateur donc il ne peut accéder qu'à son propre compte.

3. Le contenu d'un token JWT est lisible par n'importe qui (décodeur JWT). Pourquoi un client ne peut-il pas pour autant se donner le rôle moderator en modifiant son token ?
Parce que la signature est basse surcontenu du token et jwt connait seul par le serveur. Si un client modifie son rôle en moderator, la signature ne correspond plus au contenu, donc le serveur le détecte et rejette la requête


**TD03**
1. Pourquoi PlaceDto utilise-t-il PlaceAuthorDto plutôt que UserDto pour le champ author ?
Pour limiter les données exposées publiquement. UserDto contient des informations personnelles comme le rôle, alors que pour afficher l'auteur d'un lieu, et on utilises mieux des identifiants comme nickname

2. Pourquoi le nom du fichier enregistré est-il généré par le serveur, et pourquoi son extension est-elle déduite du type MIME plutôt que du nom envoyé par le client ?
randomisattioon; aleatoire pour éviter les doublons, uuid, 

3. Que renverrait z.coerce.boolean() pour un champ hasWifi valant "false" ? Pourquoi ?
true? car si il y a de texte, est correct.
