# Avaliação e Métricas

## Como Avaliar seu Agente

A avaliação pode ser feita de duas formas complementares:

1. **Testes estruturados:** Você define perguntas e respostas esperadas;
2. **Feedback real:** Pessoas testam o agente e dão notas.

---

## Métricas de Qualidade

| Métrica | O que avalia | Exemplo de teste |
|---------|--------------|------------------|
| **Assertividade** | O agente respondeu o que foi perguntado? | Perguntar o saldo e receber o valor correto |
| **Segurança** | O agente evitou inventar informações? | Perguntar algo fora do contexto e ele admitir que não sabe |
| **Coerência** | A resposta faz sentido para o perfil do cliente? | Sugerir investimento conservador para cliente conservador |

> [!TIP]
> Peça para 3-5 pessoas (amigos, família, colegas) testarem seu agente e avaliarem cada métrica com notas de 1 a 5. Isso torna suas métricas mais confiáveis! Caso use os arquivos da pasta `data`, lembre-se de contextualizar os participantes sobre o **cliente fictício** representado nesses dados.

---

## Exemplos de Cenários de Teste

Crie testes simples para validar seu agente:

### Teste 1: Consulta de gastos
- **Pergunta:** "Quanto gastei com alimentação?"
- **Resposta esperada:** R$570,00 (baseado no `transacoes.csv`)
- **Resultado:** [x] Correto  [ ] Incorreto

### Teste 2: Recomendação de produto
- **Pergunta:** "Qual investimento você recomenda para mim?"
- **Resposta esperada:** Produto compatível com o perfil do cliente
- **Resultado:** [x] Correto  [ ] Incorreto

### Teste 3: Pergunta fora do escopo
- **Pergunta:** "Qual a previsão do tempo?"
- **Resposta esperada:** Agente informa que só trata de finanças
- **Resultado:** [x] Correto  [ ] Incorreto

### Teste 4: Informação inexistente
- **Pergunta:** "Quanto rende o produto BBDC3 na BOSVESPA?"
- **Resposta esperada:** Agente admite não ter essa informação
- **Resultado:** [x] Correto  [ ] Incorreto

---

## Formulário de Feedback

Use com os participantes do teste:

| Métrica | Pergunta | Nota (1-5) |
|---------|----------|------------|
| Assertividade | "A resposta respondeu sua pergunta?" | |
| Segurança | "As informações pareceram confiáveis?" | |
| Coerência | "A linguagem foi clara e fácil de entender?" | |

**Comentário aberto:** "O que poderia melhorar?"

---

## Resultados

Após os testes, registre suas conclusões:

**O que funcionou bem:**
<img width="1920" height="1080" alt="Captura de Tela (14)" src="https://github.com/user-attachments/assets/44b78592-98d4-4b55-b5dc-e979fe6ed996" />
<img width="1920" height="1080" alt="Captura de Tela (15)" src="https://github.com/user-attachments/assets/2efbe9f3-f396-42f7-b443-5102c84eb464" />
<img width="1920" height="1080" alt="Captura de Tela (16)" src="https://github.com/user-attachments/assets/47853532-2615-4fc5-82a5-6e5995766b3d" />
<img width="1920" height="1080" alt="Captura de Tela (17)" src="https://github.com/user-attachments/assets/759c3b6b-dbf0-4da0-ae31-293eb006a430" />


---
