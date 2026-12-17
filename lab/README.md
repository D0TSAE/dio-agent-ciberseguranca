# Laboratório

Arquivos para testar a skill de análise de vulnerabilidades. Tudo roda localmente, com banco SQLite em memória.

| Arquivo | O que é |
|---------|---------|
| `app.py` | Login **vulnerável** a SQL Injection (a consulta junta o texto digitado) |
| `app_fixed.py` | Mesmo login **corrigido** (consulta parametrizada + hash de senha) |
| `cenarios.md` | Prompts de teste para o agente |

## Ver a falha na prática

```
python lab/app.py
Usuario: admin' --
Senha: qualquer coisa
```

O `--` transforma o resto do SQL em comentário, então a checagem de senha some e o login passa. No `app_fixed.py`, a mesma entrada é recusada.

⚠️ Use só neste laboratório. Testar outros sistemas sem autorização é crime.
