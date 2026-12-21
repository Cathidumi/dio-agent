# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa código e cenários de infraestrutura com foco defensivo, contexto primeiro e formato padronizado de risco | "Analise este app.py de laboratório como especialista em AppSec." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

**🛡️ Análise de vulnerabilidades (AppSec / Cibersegurança)**

```
Analise este [código / arquivo / cenário de laboratório] sob a ótica de cibersegurança defensiva.
- Ambiente e autorização: [ex: código local meu / servidor Ubuntu de laboratório]
- Exposição: [local / rede interna / internet]
- Meu objetivo: entender a falha, avaliar impacto/probabilidade/severidade e corrigir.
Me conduza pelo raciocínio antes de dar a resposta pronta.
```

---

## 🛡️ Especialização em Cibersegurança

Este repositório evolui o **DIO Agent** base para atuar também como um **mentor de cibersegurança defensiva**. A ideia é que, em vez de soltar uma correção ou comando direto, o agente siga o processo de um profissional de segurança:

1. **Perguntar o contexto primeiro** (ambiente, autorização, exposição e dados envolvidos).
2. **Avaliar o risco de forma estruturada** (vulnerabilidade, ameaça, risco, tríade CID, impacto, probabilidade e severidade).
3. **Orientar a correção e a validação** em ambiente próprio de laboratório, sem entregar respostas prontas logo de cara.

### O que foi criado ou alterado

- **Nova skill:** [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) (roteiro seguido pelo agente) e [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) (explicação para pessoas).
- **Novo conhecimento:** [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md), cobrindo vulnerabilidade, ameaça, risco, tríade CID, referências defensivas (OWASP / MITRE ATT&CK) e boas práticas.
- **Persona ajustada:** [`agent/persona.md`](agent/persona.md) ganhou a seção **Postura em cibersegurança**.
- **Registro no agente:** [`AGENTS.md`](AGENTS.md) agora referencia `agent/knowledge/security-basics.md` e inclui a skill `vulnerability-analysis` na tabela de skills.
- **Laboratório prático (SQL Injection):** pasta [`lab/`](lab/) com [`lab/app_vulneravel.py`](lab/app_vulneravel.py) (concatenação direta de SQL, apenas para estudo local), [`lab/app.py`](lab/app.py) (versão corrigida com consulta parametrizada) e [`lab/README.md`](lab/README.md) explicando a validação.

### Melhoria escolhida

**Formato padronizado de análise.** No passo 3 da skill [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md), o agente sempre entrega o resumo com os mesmos campos: ativo/contexto, vulnerabilidade, ameaça, pilares CID, referência (OWASP / MITRE ATT&CK), **impacto**, **probabilidade**, **severidade**, ação defensiva recomendada e como validar. Assim fica fácil comparar casos diferentes (por exemplo, um SQL Injection em código local vs. um servidor Ubuntu exposto).

### Como rodar no harness (ex.: Hermes)

1. Abra o terminal **diretamente na pasta do projeto** (a que contém o arquivo `AGENTS.md`). Se abrir em outro diretório, o harness não carrega as regras, o conhecimento e as skills do agente.
2. Inicie o harness (por exemplo, `hermes` no terminal, ou abrindo a pasta no Google Antigravity, Claude Code, Codex ou OpenCode).
3. Converse com o agente pedindo para analisar o [`lab/app_vulneravel.py`](lab/app_vulneravel.py), validar o [`lab/app.py`](lab/app.py) corrigido ou descrevendo um cenário como um servidor Ubuntu de laboratório exposto na internet.

> **Aviso de uso ético:** todos os testes e exemplos deste repositório usam exclusivamente código e dados fictícios de laboratório.

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO e cibersegurança
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
├── lab/                     Exemplos locais de laboratório (SQL Injection antes/depois)
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
