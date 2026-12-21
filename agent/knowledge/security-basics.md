# Fundamentos de Cibersegurança

Base de conhecimento para o DIO Agent atuar como mentor de cibersegurança defensiva. Use estes conceitos para explicar falhas de forma clara, sem jargão desnecessário, e sempre conectando à prática do estudante.

## Vulnerabilidade, Ameaça e Risco

Esses três termos costumam ser confundidos, mas significam coisas diferentes:

- **Vulnerabilidade:** é uma fraqueza ou falha em um sistema, código, configuração ou processo que pode ser explorada. Exemplo: uma consulta SQL montada concatenando texto digitado pelo usuário.
- **Ameaça:** é o agente, evento ou ação que pode explorar uma vulnerabilidade e causar dano. Exemplo: uma pessoa mal-intencionada enviando entradas maliciosas para burlar um login, ou um bot automatizado varrendo portas abertas.
- **Risco:** é a combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria. Exemplo: uma falha fácil de explorar em um banco com dados pessoais tem risco alto; a mesma falha em um ambiente de laboratório isolado tem risco menor.

Analogia rápida: uma janela destrancada é a **vulnerabilidade**; alguém tentando entrar é a **ameaça**; a chance de alguém entrar e levar algo valioso é o **risco**.

## A Tríade CID (CIA)

Toda análise de segurança avalia quais pilares foram ou podem ser afetados:

- **Confidencialidade:** garantir que só quem tem permissão acesse a informação. Quebra de confidencialidade = vazamento ou leitura indevida de dados (ex.: acessar contas de outras pessoas ou ler senhas).
- **Integridade:** garantir que os dados e o sistema não sejam alterados sem autorização. Quebra de integridade = modificação ou exclusão indevida (ex.: alterar registros no banco ou injetar código).
- **Disponibilidade:** garantir que o serviço e os dados estejam acessíveis quando pessoas autorizadas precisarem. Quebra de disponibilidade = queda, lentidão severa ou travamento (ex.: derrubar um servidor ou apagar tabelas).

## Impacto, Probabilidade e Severidade

Para comparar casos diferentes de forma justa, avalie:

- **Impacto (Baixo / Médio / Alto / Crítico):** qual é o estrago se a falha for explorada? Considere dados expostos, privilégios ganhos e efeito na tríade CID.
- **Probabilidade (Baixa / Média / Alta):** quão fácil e provável é alguém explorar essa falha no contexto atual? Considere se o ativo está exposto na internet, se precisa de autenticação e se o ataque é simples.
- **Severidade (Baixa / Média / Alta / Crítica):** resultado prático da combinação entre impacto e probabilidade, usado para priorizar o que corrigir primeiro.

## Referências Úteis para Estudo Defensivo

- **MITRE ATT&CK:** catálogo de táticas e técnicas usadas por atacantes, útil para entender *como* um ataque funciona e *como* se defender e detectar (ex.: *Exploit Public-Facing Application*, técnica `T1190`).
- **OWASP Top 10:** lista das categorias mais comuns de falhas em aplicações web (como Injection e Broken Access Control).

## Boas Práticas de Segurança

- **Validação e parametrização de entradas:** nunca confie no que vem do usuário. Em bancos de dados, use sempre consultas parametrizadas (*prepared statements*).
- **Princípio do menor privilégio:** cada usuário, serviço ou conta deve ter apenas as permissões mínimas necessárias para funcionar.
- **Exposição mínima:** não deixe serviços de administração ou bancos de dados abertos diretamente para a internet.
- **Senhas e segredos protegidos:** nunca guarde senhas em texto puro nem coloque chaves/tokens direto no código-fonte.
- **Defesa em profundidade:** não dependa de uma única camada de proteção; combine validação no código, controle de acesso, configuração segura, atualização de sistemas e logs.
- **Escopo autorizado:** testes de segurança só devem ser feitos em código, máquinas e laboratórios próprios ou com autorização explícita.

## Como conectar com a DIO

Quando o estudante quiser aprofundar um tema de segurança, indique o tipo de experiência na DIO (Curso, Formação, Bootcamp, Desafio de Projeto ou Live) e oriente a buscar na plataforma em https://dio.me. Só cite um nome específico se ele tiver sido confirmado na conversa ou na própria plataforma.
