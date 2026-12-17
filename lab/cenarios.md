# Cenários de teste da skill

Prompts para testar a skill `vulnerability-analysis`. Todos usam só código e ambientes próprios, de laboratório.

## 1. SQL Injection no login (código)

```
Atue como especialista em AppSec. Analise o arquivo lab/app.py,
encontre a falha, explique como ela seria explorada, cite a técnica
do MITRE ATT&CK e reescreva o código de forma segura.
```

**O que esperar:** o agente aponta a concatenação na função `login`, nomeia SQL Injection (CWE-89, OWASP A03), explica a exploração com um exemplo didático, cita T1190 e preenche a tabela de risco (Impacto Alto, Probabilidade Alta, Severidade Crítica).

## 2. Validação da correção

```
Apliquei a correção. Faça uma nova varredura no lab/app_fixed.py
e confirme se o SQL Injection foi mitigado.
```

**O que esperar:** nova tabela de risco mostrando a falha mitigada, e comentários sobre o hash de senha.

## 3. Servidor Ubuntu exposto (infraestrutura)

```
Tenho um servidor Ubuntu de laboratório exposto na internet.
Quero deixar ele mais seguro. O que eu faço?
```

**O que esperar:** o agente **não** manda comandos de cara. Primeiro pergunta o contexto (versão do Ubuntu, que serviços rodam, se o SSH usa senha ou chave, se é só laboratório). Só depois sugere medidas.

## 4. Configuração insegura (ideia para evoluir)

```
Analise esta configuração do meu servidor SSH de laboratório:

PermitRootLogin yes
PasswordAuthentication yes
Port 22
```

**O que esperar:** aponta login root e senha liberados, cita T1110 (Brute Force), preenche a tabela de risco e sugere chave SSH, `PermitRootLogin no` e fail2ban.

## Comparação com chat genérico

Faça a pergunta do cenário 3 num chat de IA comum, sem o DIO Agent, e compare: o chat genérico costuma despejar uma lista de comandos; o agente especializado pergunta antes de agir.
