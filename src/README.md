# Passo a Passo De Execução 

## Setup do Ollama 

```bash
# 1. Instalar Ollama (ollama.com)
# 2. Baixar um modelo leve
ollama pull gpt-oss:20b
ollama run gpt-oss:20b

# 3. Testar se funciona
ollama run gpt-oss "Olá!"
```
ollama pull gpt-oss:20b
ollama run gpt-oss:20b
## Código Completo 

Todo o código-fonte está no arquivo `app.py`.
```

```
## Como Rodar

```bash
# 1. Instalar dependências
pip install streamlit pandas requests 

# 2. Garantir que  Ollamma está rodando
ollama serve

# 3. Garantir que o modelo configurado no código está baixado no Ollama
ollama pull gpt-oss:20b

# 4. Rodar a aplicação
streamlit run .\src\app.py

# 5. Para Roda o Programa sem Precisa Baixa Novamente o ollama run gpt-oss:20b
py -m streamlit run src\app.py
```
