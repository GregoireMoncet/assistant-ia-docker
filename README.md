# Assistant IA local avec Docker Compose

Assistant de chat qui tourne entièrement sur la machine : une interface **Streamlit** interroge un modèle de langage (**Llama 3.2**) servi par **Ollama**, le tout orchestré par **Docker Compose**. Aucune clé API ni compte externe.

![Aperçu de l'interface](docs/apercu.png)

## Architecture

```mermaid
flowchart LR
    U[Navigateur<br/>localhost:8501] --> W[web<br/>Streamlit]
    W -->|"HTTP : http://ollama:11434/api/chat"| O[ollama<br/>serveur de modèles]
    O --> V[(volume ollama-data<br/>modèle llama3.2:1b)]
```

- **`web`** : l'interface de chat (Python, Streamlit). Elle garde l'historique de la conversation et l'envoie à Ollama à chaque message. C'est le seul service exposé (port 8501).
- **`ollama`** : le serveur qui exécute le modèle. Il n'est joignable que depuis le réseau interne de Compose, par son nom de service.
- **`ollama-data`** : un volume nommé qui conserve le modèle (1,3 Go) quand les conteneurs sont recréés.

## Fonctionnalités

- Conversation avec mémoire : tout l'historique est renvoyé au modèle à chaque message.
- **Prompt système configurable** par variable d'environnement (`SYSTEM_PROMPT`), ajouté au moment de l'appel sans être stocké dans l'historique.
- **Gestion des erreurs** : un serveur Ollama arrêté ou un modèle absent affichent un message clair avec la commande à lancer, au lieu d'une trace Python.
- **Healthcheck** sur Ollama : l'interface ne démarre qu'une fois le serveur réellement prêt (`depends_on` avec `condition: service_healthy`).

## Lancer le projet

Prérequis : Docker avec Compose v2, environ 4 Go de RAM libres et 6 Go d'espace disque.

```bash
docker compose up -d --build
docker compose exec ollama ollama pull llama3.2:1b
```

Puis ouvrir http://localhost:8501

## Configuration

Variables d'environnement du service `web` dans `docker-compose.yml` :

| Variable | Rôle | Valeur par défaut |
|---|---|---|
| `OLLAMA_URL` | Adresse du serveur Ollama | `http://ollama:11434` |
| `MODEL` | Modèle utilisé | `llama3.2:1b` |
| `SYSTEM_PROMPT` | Consigne donnée à l'assistant | assistant de révision, réponses courtes en français |

## Arrêter

```bash
docker compose down        # garde le modèle (volume ollama-data)
docker compose down -v     # supprime aussi le modèle
```

## Structure

```
appli-ia/
├── docker-compose.yml   # les deux services, le healthcheck et le volume
└── web/
    ├── Dockerfile       # image Python 3.12 + Streamlit + requests
    └── app.py           # interface de chat et appels à l'API d'Ollama
```

## Diagnostic utile

```bash
docker compose ps                  # état des services (healthy)
docker compose logs -f ollama      # requêtes reçues et temps de génération
docker stats                       # consommation CPU / mémoire par conteneur
```

## Contexte

Projet réalisé dans le cadre du cours de développement fullstack de l'ECE (Bachelor 3 Intelligence Artificielle), en décembre 2026. Chaque amélioration a été développée sur sa propre branche Git puis fusionnée.

## Auteur

Grégoire Moncet, étudiant en 3e année de Bachelor Intelligence Artificielle à l'ECE.
