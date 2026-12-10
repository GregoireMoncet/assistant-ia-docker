# Assistant IA local avec Docker Compose

Assistant de chat qui tourne entièrement en local : une interface Streamlit (`web`)
interroge un modèle de langage servi par Ollama (`ollama`), sans clé API ni compte externe.

## Lancer le projet

    docker compose up -d --build
    docker compose exec ollama ollama pull llama3.2:1b

Puis ouvrir http://localhost:8501

## Configuration

Variables d'environnement du service `web` dans `docker-compose.yml` :
- `MODEL` : modèle utilisé (par défaut `llama3.2:1b`)
- `SYSTEM_PROMPT` : consigne donnée à l'assistant

## Arrêter

    docker compose down        # garde le modèle (volume ollama-data)
    docker compose down -v     # supprime aussi le modèle