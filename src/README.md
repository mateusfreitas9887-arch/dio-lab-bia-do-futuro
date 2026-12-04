# Passo a Passo De Execução 

## Setup do Ollama 

```bash
# 1. Instalar [Ollama] (https://ollama.com)

# 2. Baixar o modelo utilizado no projeto
ollama pull gpt-oss:20b

# 3. Testar se funciona
ollama run gpt-oss:20b "Olá!"

# 4. Aonde conseguir o gpt-oss:20b
https://huggingface.co/openai/gpt-oss-20b
```

## Código Completo 

Todo o código-fonte no arquivo `app.py`.

## Como Rodar

```bash
# 1. Instalar dependências
pip install streamlit pandas requests 

# 2. Garantir que  Ollama está rodando
ollama serve

# 3. Rodar a aplicação
streamlit run .\src\app.py
Caso o comando streamlit não seja reconhecido no Windows, utilize
py -m streamlit run src/app.py

# 4. Para Roda o Programa sem Precisa Baixa Novamente o ollama run gpt-oss:20b
py -m streamlit run src\app.py
```
