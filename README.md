# 🛡️ DIO Agent: Mentor de Cibersegurança

> Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para analisar vulnerabilidades do jeito que um profissional de segurança faria: entendendo o contexto antes de agir.

Projeto do desafio da DIO. Nenhum modelo foi treinado: o agente aprendeu tudo pelo que está escrito nos arquivos Markdown deste repositório.

---

## 🎯 A especialização, e por quê

Um chat de IA genérico, quando ouve "meu servidor está exposto", costuma despejar uma lista de comandos. Isso é perigoso: o comando certo depende do sistema, do uso e de quem é o ambiente.

Por isso transformei o DIO Agent num **mentor de AppSec** que:

1. **pergunta o contexto** antes de sugerir qualquer coisa;
2. **identifica a falha** e dá o nome certo (CWE, OWASP Top 10);
3. **explica a exploração** e cita a técnica do **MITRE ATT&CK**;
4. **avalia impacto, probabilidade e severidade** sempre na mesma tabela;
5. **orienta a correção** e depois **valida** se o risco foi mitigado.

Tudo com regras defensivas: só analisa sistemas próprios ou de laboratório e não entrega ferramentas de ataque.

---

## 📁 Arquivos criados e alterados

| Arquivo | Status | O que faz |
|---------|--------|-----------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | 🆕 criado | O roteiro que o agente segue (6 etapas + regras defensivas) |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | 🆕 criado | Explica a skill para pessoas |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | 🆕 criado | Vulnerabilidade, ameaça, risco, tríade CIA, matriz de severidade, boas práticas |
| [`agent/persona.md`](agent/persona.md) | ✏️ alterado | Nova seção "Modo especialista em segurança" |
| [`AGENTS.md`](AGENTS.md) | ✏️ alterado | Nova linha na tabela de skills + novo arquivo na base de conhecimento |
| [`lab/app.py`](lab/app.py) | 🆕 criado | Login vulnerável a SQL Injection (para teste) |
| [`lab/app_fixed.py`](lab/app_fixed.py) | 🆕 criado | Login corrigido: consulta parametrizada + hash de senha |
| [`lab/cenarios.md`](lab/cenarios.md) | 🆕 criado | Prompts de teste (código, infraestrutura e configuração) |

O README original do DIO Agent foi preservado em [`docs/dio-agent-original.md`](docs/dio-agent-original.md).

---

## 🚀 Como rodar o agente no Google Antigravity

Nas aulas, a Expert usa o Hermes. Eu usei o **Google Antigravity**, o harness recomendado no README do DIO Agent, porque o instalador do Hermes foi bloqueado pelo meu antivírus. Como o agente é feito só de arquivos Markdown, ele funciona igual em qualquer harness.

1. Baixe o instalador oficial em https://antigravity.google/download e instale (Windows 10/11, 64 bits).
2. Abra o Antigravity e entre com a sua conta Google.
3. Baixe este repositório (botão verde **Code > Download ZIP**) e extraia.
4. No Antigravity, clique em **New Project** (ícone de pasta com +), depois em **Add Folder**, escolha a pasta do projeto (a que tem o `AGENTS.md`) e clique em **Create**.
5. No painel do agente, comece com:
   ```
   Leia o arquivo AGENTS.md e siga as instruções dele. Quais skills você tem?
   ```
6. Depois teste a skill:
   ```
   Atue como especialista em AppSec. Analise o arquivo lab/app.py,
   encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK
   e reescreva o código.
   ```

⚠️ Abra sempre a pasta do projeto, não uma pasta acima dela. Senão o agente não encontra o `AGENTS.md` nem as skills.

Mais prompts em [`lab/cenarios.md`](lab/cenarios.md).

---

## ✨ Melhoria escolhida: análise sempre no mesmo formato

Das ideias para evoluir, escolhi **fazer a análise sair sempre no mesmo formato**. A etapa 4 da skill obriga o agente a preencher esta tabela em todo caso:

| Critério | Nível | Justificativa |
|----------|-------|---------------|
| Impacto | Baixo / Médio / Alto | o que acontece se explorada |
| Probabilidade | Baixa / Média / Alta | quão fácil e exposta está |
| Severidade | Baixa / Média / Alta / Crítica | pela matriz do `security-basics.md` |
| Tríade CIA | C / I / D | pilares atingidos |

Assim dá para comparar casos bem diferentes lado a lado, como o SQL Injection do `app.py` e um SSH com login root liberado (cenário 4 do `lab/cenarios.md`, que também testa a skill com uma **configuração insegura**).

---

## 🧪 Teste: SQL Injection

A falha no `lab/app.py`:

```python
query = "SELECT * FROM usuarios WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
```

Digitando `admin' --` como usuário, o resto do SQL vira comentário e o login passa sem senha.

A correção no `lab/app_fixed.py`:

```python
conn.cursor().execute("SELECT id, usuario, salt, hash FROM usuarios WHERE usuario = ?", (usuario,))
```

O `?` faz o banco tratar a entrada como dado, nunca como código SQL.

---

## 📸 Evidências

### Análise do app.py
![Análise do app.py](docs/prints/01-analise-app.png)

### Validação após a correção
![Validação da correção](docs/prints/02-validacao-correcao.png)

### Perguntas de contexto (servidor Ubuntu de laboratório)
![Perguntas de contexto](docs/prints/03-perguntas-contexto.png)

### Comparação com um chat genérico
![Chat genérico](docs/prints/04-chat-generico.png)

---

## 🔒 Ética

Todos os testes usam apenas código e ambientes próprios, de laboratório. Testar sistemas de terceiros sem autorização é crime no Brasil (Lei 12.737/2012).

---

## 🙏 Créditos

Baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da [DIO](https://dio.me), e nas aulas da Expert Isadora.
