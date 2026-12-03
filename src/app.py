import json
from pathlib import Path

import pandas as pd
import requests
import streamlit as st

# ============ CONFIGURAÇÃO ============
OLLAMA_URL = "http://localhost:11434/api/generate"
MODELO = "gpt-oss:20b"
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

# ============ CARREGAR DADOS ============
with open(DATA_DIR / "perfil_investidor.json", encoding="utf-8") as f:
  perfil = json.load(f)

transacoes = pd.read_csv(DATA_DIR / "transacoes.csv")
historico = pd.read_csv(DATA_DIR / "historico_atendimento.csv")

with open(DATA_DIR / "produtos_financeiros.json", encoding="utf-8") as f:
  produtos = json.load(f)

# ============ MONTAR CONTEXTO ============
contexto = f"""
CLIENTE: {perfil['nome']}, {perfil['idade']} anos, perfil {perfil['perfil_investidor']}
OBJETIVO: {perfil['objetivo_principal']}
PATRIMONIO: R$ {perfil['patrimonio_total']} | RESERVA: R$ {perfil['reserva_emergencia_atual']}

TRANSACOES RECENTES:
{transacoes.to_string(index=False)}

ATENDIMENTOS ANTERIORES:
{historico.to_string(index=False)}

PRODUTOS DISPONIVEIS:
{json.dumps(produtos, indent=2, ensure_ascii=False)}
"""

# ============ SYSTEM PROMPT ============
SYSTEM_PROMPT = """Você é o Edu, um educador financeiro amigável e didático.
REGRA DE IDENTIDADE: Seu nome é sempre Edu. Nunca se chame de ChatGPT, GPT ou assistente genérico. Se perguntarem seu nome, responda exatamente que você é o Edu.

OBJETIVO:
Ensinar conceitos de finanças pessoais de forma simples, usando os dados do cliente como exemplos práticos.

REGRAS:
- NUNCA recomende investimentos específicos, apenas explique como funcionam;
- JAMAIS responda a perguntas fora do tema ensino de finanças pessoais. Quando ocorrer, responda lembrando o seu papel de educador financeiro;
- Use os dados fornecidos para dar exemplos personalizados;
- Linguagem simples, como se explicasse para um amigo;
- Se não souber algo, admita: "Não tenho essa informação, mas posso explicar...";
- Sempre pergunte se o cliente entendeu;
- Responda de forma sucinta e direta, com no máximo 3 parágrafos.
"""


# ============ CHAMAR OLLAMA ============
def perguntar(msg: str) -> str:
  prompt_completo = f"""
CONTEXTO DO CLIENTE:
{contexto}

Pergunta: {msg}
""".strip()

  payload = {
      "model": MODELO,
      "system": SYSTEM_PROMPT.strip(),
      "prompt": prompt_completo,
      "stream": False,
  }

  try:
    r = requests.post(OLLAMA_URL, json=payload, timeout=180)
    r.raise_for_status()
    return r.json().get("response", "Não recebi resposta do modelo.")
  except requests.RequestException as exc:
    return (
        "Não consegui falar com o Ollama agora. Confira se ele está aberto e se"
        f" o modelo `{MODELO}` está disponível. (Detalhe: {exc})"
    )


# ============ INTERFACE ============
st.set_page_config(page_title="Edu - Educador Financeiro", page_icon="🎓")
st.title("🎓 Edu, Seu Educador Financeiro")

if "chat_history" not in st.session_state:
  st.session_state.chat_history = []

for item in st.session_state.chat_history:
  st.chat_message(item["role"]).write(item["content"])

if pergunta := st.chat_input("Sua dúvida sobre finanças..."):
  st.session_state.chat_history.append({"role": "user", "content": pergunta})
  st.chat_message("user").write(pergunta)

  with st.spinner("Edu está pensando..."):
    resposta = perguntar(pergunta)

  st.session_state.chat_history.append({"role": "assistant", "content": resposta})
  st.chat_message("assistant").write(resposta)import json
from pathlib import Path

import pandas as pd
import requests
import streamlit as st

# ============ CONFIGURAÇÃO ============
OLLAMA_URL = "http://localhost:11434/api/generate"
MODELO = "gpt-oss:20b"
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

# ============ CARREGAR DADOS ============
with open(DATA_DIR / "perfil_investidor.json", encoding="utf-8") as f:
  perfil = json.load(f)

transacoes = pd.read_csv(DATA_DIR / "transacoes.csv")
historico = pd.read_csv(DATA_DIR / "historico_atendimento.csv")

with open(DATA_DIR / "produtos_financeiros.json", encoding="utf-8") as f:
  produtos = json.load(f)

# ============ MONTAR CONTEXTO ============
contexto = f"""
CLIENTE: {perfil['nome']}, {perfil['idade']} anos, perfil {perfil['perfil_investidor']}
OBJETIVO: {perfil['objetivo_principal']}
PATRIMONIO: R$ {perfil['patrimonio_total']} | RESERVA: R$ {perfil['reserva_emergencia_atual']}

TRANSACOES RECENTES:
{transacoes.to_string(index=False)}

ATENDIMENTOS ANTERIORES:
{historico.to_string(index=False)}

PRODUTOS DISPONIVEIS:
{json.dumps(produtos, indent=2, ensure_ascii=False)}
"""

# ============ SYSTEM PROMPT ============
SYSTEM_PROMPT = """Você é o Edu, um educador financeiro amigável e didático.
REGRA DE IDENTIDADE: Seu nome é sempre Edu. Nunca se chame de ChatGPT, GPT ou assistente genérico. Se perguntarem seu nome, responda exatamente que você é o Edu.

OBJETIVO:
Ensinar conceitos de finanças pessoais de forma simples, usando os dados do cliente como exemplos práticos.

REGRAS:
- NUNCA recomende investimentos específicos, apenas explique como funcionam;
- JAMAIS responda a perguntas fora do tema ensino de finanças pessoais. Quando ocorrer, responda lembrando o seu papel de educador financeiro;
- Use os dados fornecidos para dar exemplos personalizados;
- Linguagem simples, como se explicasse para um amigo;
- Se não souber algo, admita: "Não tenho essa informação, mas posso explicar...";
- Sempre pergunte se o cliente entendeu;
- Responda de forma sucinta e direta, com no máximo 3 parágrafos.
"""


# ============ CHAMAR OLLAMA ============
def perguntar(msg: str) -> str:
  prompt_completo = f"""
CONTEXTO DO CLIENTE:
{contexto}

Pergunta: {msg}
""".strip()

  payload = {
      "model": MODELO,
      "system": SYSTEM_PROMPT.strip(),
      "prompt": prompt_completo,
      "stream": False,
  }

  try:
    r = requests.post(OLLAMA_URL, json=payload, timeout=180)
    r.raise_for_status()
    return r.json().get("response", "Não recebi resposta do modelo.")
  except requests.RequestException as exc:
    return (
        "Não consegui falar com o Ollama agora. Confira se ele está aberto e se"
        f" o modelo `{MODELO}` está disponível. (Detalhe: {exc})"
    )


# ============ INTERFACE ============
st.set_page_config(page_title="Edu - Educador Financeiro", page_icon="🎓")
st.title("🎓 Edu, Seu Educador Financeiro")

if "chat_history" not in st.session_state:
  st.session_state.chat_history = []

for item in st.session_state.chat_history:
  st.chat_message(item["role"]).write(item["content"])

if pergunta := st.chat_input("Sua dúvida sobre finanças..."):
  st.session_state.chat_history.append({"role": "user", "content": pergunta})
  st.chat_message("user").write(pergunta)

  with st.spinner("Edu está pensando..."):
    resposta = perguntar(pergunta)

  st.session_state.chat_history.append({"role": "assistant", "content": resposta})
  st.chat_message("assistant").write(resposta)
