import os
import requests
import streamlit as st

OLLAMA = os.getenv("OLLAMA_URL", "http://ollama:11434")
MODEL = os.getenv("MODEL", "llama3.2:1b")
SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT", "Tu es un assistant utile. Réponds en français.")

st.title("Mon assistant IA")

if "msgs" not in st.session_state:
    st.session_state.msgs = []

for m in st.session_state.msgs:
    st.chat_message(m["role"]).write(m["content"])

if prompt := st.chat_input("Posez votre question"):
    st.session_state.msgs.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)
    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + st.session_state.msgs
    answer = None
    erreur = None
    with st.spinner("Réflexion..."):
        try:
            r = requests.post(
                f"{OLLAMA}/api/chat",
                json={"model": MODEL, "messages": messages, "stream": False},
                timeout=300,
            )
            data = r.json()
            if "error" in data:
                erreur = (
                    f"Ollama a renvoyé une erreur : {data['error']}. "
                    f"Si le modèle est absent, lancez : docker compose exec ollama ollama pull {MODEL}"
                )
            else:
                answer = data["message"]["content"]
        except requests.exceptions.ConnectionError:
            erreur = "Impossible de joindre le serveur Ollama. Vérifiez qu'il tourne : docker compose start ollama"
        except requests.exceptions.Timeout:
            erreur = "Ollama met trop de temps à répondre. Réessayez dans un instant."

    if erreur:
        st.session_state.msgs.pop()
        st.error(erreur)
    else:
        st.session_state.msgs.append({"role": "assistant", "content": answer})
        st.chat_message("assistant").write(answer)