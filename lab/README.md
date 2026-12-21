# Laboratório Local: SQL Injection (Antes e Depois)

Esta pasta contém um exemplo **exclusivamente educacional e de laboratório** usando `sqlite3` em memória (`:memory:`), sem banco externo e sem rede.

- [`app_vulneravel.py`](app_vulneravel.py): versão inicial que monta a consulta SQL concatenando strings digitadas pelo usuário (**vulnerável a SQL Injection**).
- [`app.py`](app.py): versão corrigida usando **consulta parametrizada** com placeholders (`?`), mitigando o SQL Injection.

## Como executar localmente

```bash
python3 lab/app_vulneravel.py
python3 lab/app.py
```

Comportamento esperado:
- Em `app_vulneravel.py`, o teste didático retorna `True` mesmo sem a senha correta (bypass de autenticação).
- Em `app.py`, o teste didático retorna `False`, confirmando que o SQL Injection foi mitigado.

## Análise padronizada (exemplo da skill `vulnerability-analysis`)

### Resumo da Análise

- **Ativo / Contexto:** `lab/app_vulneravel.py` (script Python local de laboratório com SQLite em memória, sem exposição à internet e sem dados reais).
- **Vulnerabilidade:** SQL Injection na função `login` — entrada do usuário concatenada diretamente na string SQL.
- **Ameaça:** usuário ou script enviando texto com sintaxe SQL para alterar a lógica da consulta e burlar o login.
- **Pilar(es) afetado(s) (CID):** Confidencialidade (acesso indevido a contas/dados) e Integridade (possível alteração da consulta e dos dados, dependendo das permissões do banco).
- **Referência (OWASP / MITRE ATT&CK):** OWASP Injection / MITRE ATT&CK `T1190` (*Exploit Public-Facing Application*, quando o login está exposto em uma aplicação pública).
- **Impacto:** Alto — permite contornar autenticação e, em bancos reais, expor ou alterar dados.
- **Probabilidade:** Baixa no laboratório local isolado; Alta se o mesmo código fosse exposto na internet.
- **Severidade:** Média no laboratório isolado (Crítica/Alta em produção exposta) — falha simples de explorar quando há exposição.
- **Ação defensiva recomendada:** substituir a concatenação de strings por consultas parametrizadas (*prepared statements*). Em sistemas reais, armazenar senhas com hash seguro (nunca em texto puro).
- **Como validar a correção:** executar `python3 lab/app.py` e confirmar que o login válido continua `True`, o inválido é `False` e o teste didático de SQL Injection passa a retornar `False`.
