# Fundamentos de segurança

Conceitos que o agente usa na skill `skills/vulnerability-analysis/SKILL.md`. Explique-os ao estudante com palavras simples quando aparecerem na conversa.

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** uma fraqueza no sistema. Ex.: um login que monta o SQL juntando o texto digitado.
- **Ameaça:** algo ou alguém que pode se aproveitar da fraqueza. Ex.: um atacante na internet testando formulários.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade, combinada com o estrago que isso causaria.

Analogia: a vulnerabilidade é a janela destrancada, a ameaça é o ladrão no bairro, e o risco depende de quão fácil é chegar na janela e do que há dentro da casa.

## Tríade CIA

Os três pilares que a segurança protege:

- **Confidencialidade:** só quem pode vê a informação. Vazamento de senhas fere a confidencialidade.
- **Integridade:** a informação não é alterada indevidamente. Um atacante que muda o saldo de uma conta fere a integridade.
- **Disponibilidade:** o sistema funciona quando precisa. Um ataque que derruba o site fere a disponibilidade.

## Avaliando o risco

**Impacto** (o que acontece se explorada):
- Baixo: pouca informação exposta, sem dano real.
- Médio: dados internos expostos ou função parcialmente comprometida.
- Alto: dados sensíveis, controle do sistema ou parada do serviço.

**Probabilidade** (quão provável é a exploração):
- Baixa: exige acesso interno, conhecimento raro ou condições improváveis.
- Média: exige algum esforço ou acesso parcial.
- Alta: exposta na internet, fácil de achar, com técnica conhecida.

**Matriz de severidade:**

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Baixo**               | Baixa | Baixa | Média |
| **Médio**               | Baixa | Média | Alta |
| **Alto**                | Média | Alta  | Crítica |

## Referências que o agente cita

- **OWASP Top 10:** lista das falhas mais comuns em aplicações web (ex.: A03 Injection). https://owasp.org/Top10/
- **CWE:** catálogo de tipos de fraqueza (ex.: CWE-89 SQL Injection). https://cwe.mitre.org/
- **MITRE ATT&CK:** catálogo de técnicas usadas por atacantes (ex.: T1190 Exploit Public-Facing Application, T1110 Brute Force). https://attack.mitre.org/

## Falhas comuns e a correção típica

| Falha | Correção típica |
|-------|-----------------|
| SQL Injection | Consultas parametrizadas, nunca concatenar entrada do usuário |
| Senha em texto puro | Hash com algoritmo próprio para senhas (bcrypt, Argon2, PBKDF2) |
| Segredos no código | Variáveis de ambiente ou cofre de segredos |
| SSH com senha e root liberado | Login por chave, `PermitRootLogin no`, fail2ban |
| Portas desnecessárias abertas | Firewall liberando só o necessário (ex.: `ufw`) |
| Sistema desatualizado | Atualizações de segurança regulares |
| Mensagens de erro detalhadas | Erro genérico para o usuário, detalhe só no log |

## Boas práticas gerais

- **Menor privilégio:** cada usuário e serviço só com o acesso que precisa.
- **Defesa em profundidade:** várias camadas, para uma falha não derrubar tudo.
- **Nunca confie na entrada:** todo dado vindo de fora é validado e tratado.
- **Registre e monitore:** logs ajudam a perceber e investigar ataques.
- **Segurança desde o início:** revisar cada alteração antes de ir para produção (DevSecOps).

## Ética

Testes de segurança só em sistemas próprios ou com autorização por escrito. Testar sistemas de terceiros sem permissão é crime no Brasil (Lei 12.737/2012).
