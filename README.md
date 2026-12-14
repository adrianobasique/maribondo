<img align="right" width="108" alt="Maribondo com notebook" src=".codex/agents/maribondo/avatar.png">

# Maribondo

**Um agente do Codex para levar projetos de backend .NET do primeiro plano ao pull request.**

[![Agente para Codex](https://img.shields.io/badge/Agente-Codex-24292f)](.codex/agents/maribondo.toml)
[![Foco em backend .NET](https://img.shields.io/badge/Backend-.NET-512bd4)](https://dotnet.microsoft.com/pt-br/)
[![8 skills](https://img.shields.io/badge/Skills-8-b45309)](#skills)
[![Licença MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-22863a)](LICENSE)

[Instalar pelo GitHub](#instalar-pelo-github) · [Primeiros passos](#primeiros-passos) · [Exemplos](#conversando-com-o-maribondo) · [Fluxo de entrega](#fluxo-de-entrega) · [Skills](#skills) · [Personalização](#personalização)

O Maribondo é um agente de IA com instruções para atuar como desenvolvedor sênior de backend .NET. Você descreve um problema em português. Dentro do Codex, ele pode ler o projeto, propor uma solução, editar arquivos e executar ferramentas conforme o acesso disponível.

Uma **skill** é um guia de trabalho que o agente consulta para uma tarefa específica. Por exemplo, se você pedir uma revisão de segurança, o Maribondo procura riscos, explica o impacto e sugere correções. Se você pedir uma entrega completa, ele combina várias skills e acompanha cada tarefa até a validação.

A ideia é manter a solução do tamanho do problema. Um filtro novo na API dificilmente precisa de três microserviços e uma reunião de condomínio.

> [!IMPORTANT]
> Na entrega de um projeto, o Maribondo aguarda sua aprovação explícita do plano antes de criar o backlog ou implementar. Você também pode pedir uma tarefa isolada, como revisar um arquivo ou executar os testes existentes.

## O que você pode fazer

- **Decidir antes de programar.** Entender requisitos, comparar alternativas e identificar o que ainda precisa ser esclarecido.
- **Acompanhar a entrega.** Relacionar cada tarefa do GitHub Projects aos critérios de aceite, commits, pull requests e resultados dos testes.
- **Verificar o comportamento do serviço.** Investigar falhas, concorrência, recuperação e riscos de segurança conforme o contexto.
- **Facilitar a manutenção.** Registrar decisões, documentar serviços e tornar os resultados da integração contínua acessíveis à equipe.

## Primeiros passos

### Pré-requisitos e permissões

Escolha uma forma de uso. O **plugin** instala o Maribondo no seu perfil do Codex para uso em diferentes projetos. O **agente local** continua disponível para quem prefere versionar a configuração junto ao projeto. Evite instalar as duas versões no mesmo ambiente se quiser evitar skills duplicadas.

| Para fazer isto | Você precisa de |
| --- | --- |
| Planejar ou revisar | Acesso de leitura aos arquivos relevantes ou uma descrição suficiente do problema. |
| Alterar código e executar testes | Permissão de escrita e execução, .NET SDK compatível com o projeto e as dependências dos testes. |
| Organizar o backlog | Conexão autenticada com o GitHub que permita gerenciar issues, sub-issues, itens e campos do GitHub Projects. |
| Criar commits, enviar branches e abrir pull requests | Git configurado para commits locais e acesso de escrita ao destino para as operações remotas. |
| Validar CI/CD | Acesso aos workflows e resultados do GitHub Actions. A execução depende dos runners, das configurações e das permissões do repositório. |

### Instalar pelo GitHub

Você precisa do Git, de acesso ao repositório e de uma versão do Codex CLI com os comandos abaixo. Confira com `codex plugin --help`. A instalação foi testada localmente com o Codex CLI 0.153.3. Em ambientes gerenciados, a organização pode restringir marketplaces externos.

Quando a versão com o [catálogo Universo Basique](.agents/plugins/marketplace.json) estiver publicada na branch `main`, execute no terminal:

```bash
codex plugin marketplace add adrianobasique/maribondo --ref main
codex plugin add maribondo@universo-basique
codex plugin list --marketplace universo-basique --json
```

O primeiro comando registra o marketplace. O segundo instala apenas o Maribondo. No resultado do terceiro, procure `maribondo@universo-basique` com `installed` e `enabled` iguais a `true`. Se o catálogo já estiver registrado, use `codex plugin marketplace upgrade universo-basique` para atualizar a fonte antes de instalar.

Abra uma nova sessão do Codex no projeto de destino e selecione a skill de coordenação pelo menu de skills ou escreva:

> $maribondo:maribondo Planeje uma API de reservas. Mostre os critérios de aceite e aguarde minha aprovação.

O primeiro `maribondo` identifica o plugin e o segundo identifica a skill que coordena a entrega. Ela segue as instruções do agente original. O plugin inclui também as oito skills especializadas, os ícones e os templates. Cada especialidade consulta as regras de coordenação mesmo quando chamada diretamente.

A instalação não copia o agente TOML para o seu projeto, não cria um subagente local e não concede acesso ao GitHub Projects, ao GitHub Actions ou a serviços externos. A aprovação do plano é uma instrução ao modelo. Mantenha as proteções de branch, as revisões e os controles de acesso necessários.

### Remover o plugin

Execute no mesmo perfil do Codex em que fez a instalação:

```bash
codex plugin remove maribondo@universo-basique
codex plugin list --marketplace universo-basique --json
```

Confirme que o plugin saiu de `installed`. Para também remover a fonte, se nenhum outro plugin dela for necessário, execute:

```bash
codex plugin marketplace remove universo-basique
codex plugin marketplace list
```

Abra uma nova sessão. A remoção do plugin não apaga arquivos do projeto nem uma instalação manual do agente.

### Uso manual do agente original

1. Obtenha uma cópia deste repositório que contenha [o arquivo do agente](.codex/agents/maribondo.toml) e [as oito skills](.agents/skills). Se quiser apenas experimentar um planejamento, abra essa pasta no Codex.
2. Para usar o Maribondo em outro projeto, copie `.codex/agents/maribondo.toml` e as oito subpastas completas de `.agents/skills/`, incluindo `agents/openai.yaml` e `assets/`, para os mesmos caminhos na raiz do projeto de destino. Para levar também a [ficha visual do agente](.codex/agents/maribondo/README.md), copie a pasta `.codex/agents/maribondo/`. Preserve as configurações existentes e confira possíveis conflitos de nomes. As pastas iniciadas por ponto podem estar ocultas.
3. Abra uma nova sessão do Codex na raiz do projeto escolhido. Peça explicitamente ao Codex que delegue o trabalho ao agente `maribondo`.
4. Comece com um pedido pequeno. Descreva o resultado esperado e qualquer limite importante.

> Use o agente Maribondo para planejar uma API de reservas de salas. Duas pessoas não podem reservar a mesma sala no mesmo horário. Explique as opções e aguarde minha aprovação.

O primeiro resultado esperado é um plano com requisitos, dúvidas, decisões e formas de verificar o resultado. Se o agente não aparecer, confira o diretório aberto, os nomes dos arquivos e o suporte do seu ambiente a [agentes personalizados](https://developers.openai.com/codex/subagents/) e [skills de projeto](https://developers.openai.com/codex/skills/).

## Conversando com o Maribondo

Você pode explicar o problema como explicaria a alguém da equipe. Não precisa memorizar os nomes das skills.

**Para conduzir uma entrega**, uma conversa pode seguir assim:

> **Você** — Maribondo, planeje a API de reservas. Já usamos PostgreSQL. O que acontece se duas reservas chegarem ao mesmo tempo?
>
> **Maribondo** — Vou considerar esse cenário no plano. As reservas podem ter durações diferentes ou os horários são fixos?
>
> **Você** — Os horários são fixos. Quero ver o plano revisado antes de prosseguir.
>
> **Você, depois de revisar** — Aprovo o plano revisado. Organize o backlog no GitHub Projects da equipe e me mostre as tarefas antes de começar a programar.
>
> **Você, depois de conferir o backlog** — Implemente a primeira tarefa sem bloqueios. Execute os testes e me mostre as alterações antes do commit.

**Para resolver algo pontual**, basta delimitar o pedido.

- “Maribondo, revise a autorização deste endpoint. Mostre os riscos sem alterar os arquivos.”
- “Execute os testes que já existem e explique por que falharam.”
- “Atualize o README deste serviço com base no código e indique o que você não conseguiu verificar.”
- “Faça o commit das alterações que revisei. Não faça push.”

## Fluxo de entrega

O diagrama mostra uma entrega completa. Pedidos isolados usam apenas as etapas necessárias. Se faltar acesso, o agente deve explicar o impedimento antes de executar a ação que depende dele.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"edgeLabelBackground": "#0D2B40", "textColor": "#8BD5FF", "primaryTextColor": "#8BD5FF", "lineColor": "#8497A8"}, "flowchart": {"wrappingWidth": 320, "nodeSpacing": 44, "rankSpacing": 22, "padding": 10, "curve": "basis"}}}%%
flowchart TD
    Request("Solicitação do usuário") --> Plan("Planejamento e critérios de aceite")
    Plan --> Approval("Plano aprovado?")
    Approval -->|Não · Revisar| Plan
    Approval -->|Pendente| Wait("Aguardar decisão humana")
    Wait --> Approval
    Approval -->|Sim| Backlog("Organizar e verificar o backlog")
    Backlog --> Ready("Task disponível?")
    Ready -->|Sim| Work("Implementar e documentar")
    Ready -->|Não| Block("Registrar e resolver impedimentos")
    Block --> Ready
    Work --> Checks("Executar testes e revisar segurança")
    Checks --> Local("Validação local atendida?")
    Local -->|Não| Work
    Local -->|Sim| Publish("Commit, push e pull request autorizados")
    Publish --> CI("Conferir CI, revisão e evidências")
    CI --> Done("Critérios de aceite e DoD atendidos?")
    Done -->|Evidência pendente| CI
    Done -->|Não · Correção necessária| Work
    Done -->|Sim| Close("Registrar evidências e concluir Task")
    Close --> More("Há outras Tasks?")
    More -->|Sim| Ready
    More -->|Não| Parents("Validar User Stories, Features e Epic")
    Parents -->|Validação concluída| Report("Relatar entrega, riscos e pendências")

    classDef base fill:#0D2B40,stroke:#214563,stroke-width:1px,color:#8BD5FF
    classDef decision fill:#071D2E,stroke:#8BD5FF,stroke-width:1.5px,stroke-dasharray:3 4,color:#8BD5FF
    class Request,Plan,Wait,Backlog,Block,Work,Checks,Publish,CI,Close,Parents,Report base
    class Approval,Ready,Local,Done,More decision
    style Request stroke:#5386A6,stroke-width:1.5px,font-weight:bold
    style Report stroke:#5386A6,stroke-width:1.5px,font-weight:bold
    linkStyle default stroke:#8497A8,stroke-width:1.2px
```

### 1. Planejamento e aprovação humana

O agente lê o contexto disponível, identifica o comportamento esperado e avalia restrições como desempenho, custo e disponibilidade. Ele deve justificar os componentes propostos e explicitar as dúvidas que mudam a solução.

Você decide se o plano está pronto. Uma pergunta ou um pedido de revisão não equivale à aprovação. Mudanças relevantes de escopo voltam para sua avaliação.

### 2. Backlog no GitHub Projects

Com o plano aprovado e o acesso necessário, o Maribondo verifica o trabalho existente e organiza **Epic → Feature → User Story → Task**. Cada nível corresponde a uma issue, ligada ao nível superior por uma [sub-issue do GitHub](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues) e incluída no projeto.

Cada item descreve o resultado, as dependências, os critérios de aceite e a **Definition of Done (DoD)**. Os critérios explicam o que precisa funcionar. A DoD registra o que precisa estar pronto para encerrar o trabalho.

Por exemplo, impedir duas reservas simultâneas para o mesmo horário é um critério de aceite. Ter um teste de concorrência aprovado e a documentação atualizada pode fazer parte da DoD.

### 3. Implementação, segurança e documentação

O Maribondo seleciona uma Task sem bloqueios, atualiza seu status e segue as convenções do projeto. Mudanças sensíveis pedem uma revisão de segurança, incluindo permissões, dados protegidos e limites de confiança.

Decisões relevantes ficam registradas em **Architecture Decision Records (ADRs)** com alternativas, justificativa, consequências e riscos. Cada novo serviço recebe um README com instruções de execução, contratos, testes e diagramas Mermaid. A visão de implantação em nuvem distingue a infraestrutura proposta da que realmente existe.

### 4. Testes e GitHub Actions

O agente escolhe testes unitários e de integração conforme o risco. Além do caminho de sucesso, pode verificar entradas inválidas, operações concorrentes, falhas de dependências e recuperação.

Na integração e entrega contínuas (**CI/CD**), o Maribondo pode configurar o GitHub Actions para compilar o código, executar testes e publicar relatórios. A cobertura deve vir dos resultados medidos para o serviço e a revisão corretos. O README do serviço pode exibir o [status do workflow](https://docs.github.com/en/actions/how-tos/monitor-workflows/add-a-status-badge) e a cobertura quando houver uma fonte dinâmica verificada.

Este repositório contém instruções para o Codex. Os badges no topo identificam o agente, sua especialidade e a quantidade de skills. Não há uma pipeline de aplicação ou um percentual de cobertura a exibir aqui.

### 5. Publicação e conclusão

Quando autorizado, o agente prepara commits pequenos em inglês seguindo Conventional Commits, inclui a coautoria do Codex quando aplicável e referencia a Task. Um **pull request** reúne as mudanças para revisão antes da integração ao código principal.

O Maribondo registra o resultado esperado e o observado para cada critério de aceite e item da DoD. As evidências podem incluir o identificador do commit, o pull request, a execução da CI e os relatórios. Se faltar uma verificação obrigatória, a tarefa permanece aberta. Os itens superiores também passam por validação própria.

## Skills

| Skill | Responsabilidade | Quando entra em ação |
| --- | --- | --- |
| <img src=".agents/skills/plan-backend-solution/assets/icon.png" width="22" alt="" align="absmiddle"> [plan-backend-solution](.agents/skills/plan-backend-solution/SKILL.md) | Levantar requisitos, comparar alternativas e propor um plano verificável. | Ao planejar um serviço, uma mudança ou uma arquitetura. |
| <img src=".agents/skills/manage-github-project/assets/icon.png" width="22" alt="" align="absmiddle"> [manage-github-project](.agents/skills/manage-github-project/SKILL.md) | Organizar issues, acompanhar status e verificar evidências. | Após a aprovação do plano e durante o acompanhamento da entrega. |
| <img src=".agents/skills/implement-dotnet-solution/assets/icon.png" width="22" alt="" align="absmiddle"> [implement-dotnet-solution](.agents/skills/implement-dotnet-solution/SKILL.md) | Implementar, corrigir ou refatorar código C# e .NET. | Ao executar uma Task de desenvolvimento. |
| <img src=".agents/skills/test-dotnet-solution/assets/icon.png" width="22" alt="" align="absmiddle"> [test-dotnet-solution](.agents/skills/test-dotnet-solution/SKILL.md) | Criar, executar e diagnosticar testes e coletar cobertura. | Ao validar mudanças ou investigar falhas. |
| <img src=".agents/skills/review-backend-security/assets/icon.png" width="22" alt="" align="absmiddle"> [review-backend-security](.agents/skills/review-backend-security/SKILL.md) | Avaliar riscos e recomendar correções. | Em revisões ou mudanças que afetam dados, identidade e permissões. |
| <img src=".agents/skills/document-service-architecture/assets/icon.png" width="22" alt="" align="absmiddle"> [document-service-architecture](.agents/skills/document-service-architecture/SKILL.md) | Manter ADRs, diagramas e READMEs. | Ao criar serviços, registrar decisões ou atualizar documentação. |
| <img src=".agents/skills/configure-github-actions/assets/icon.png" width="22" alt="" align="absmiddle"> [configure-github-actions](.agents/skills/configure-github-actions/SKILL.md) | Configurar CI/CD, relatórios e publicação de indicadores. | Ao criar, ajustar ou investigar workflows. |
| <img src=".agents/skills/publish-github-changes/assets/icon.png" width="22" alt="" align="absmiddle"> [publish-github-changes](.agents/skills/publish-github-changes/SKILL.md) | Preparar commits, enviar branches e abrir ou atualizar pull requests. | Ao publicar mudanças dentro do escopo autorizado. |

## Arquitetura do agente

O arquivo TOML define o papel do Maribondo, as regras de aprovação e a escolha das skills. Cada arquivo `SKILL.md` explica como conduzir uma atividade. O Codex utiliza as ferramentas disponíveis na sessão para executar as ações permitidas.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"edgeLabelBackground": "#0D2B40", "textColor": "#8BD5FF", "primaryTextColor": "#8BD5FF", "lineColor": "#8497A8"}, "flowchart": {"wrappingWidth": 260, "nodeSpacing": 16, "rankSpacing": 30, "padding": 12, "curve": "monotoneX"}}}%%
flowchart LR
    User("Usuário") -->|Pedido e decisões| Agent("Maribondo<br/>no Codex")
    Config("maribondo.toml") -->|Instruções| Agent
    Agent --> P("Planejamento<br/>e gestão")
    Agent --> E("Desenvolvimento<br/>e qualidade")
    Agent --> D("Documentação<br/>e entrega")
    P --> Plan("plan-backend-solution")
    P --> Project("manage-github-project")
    E --> Code("implement-dotnet-solution")
    E --> Test("test-dotnet-solution")
    E --> Security("review-backend-security")
    D --> Docs("document-service-architecture")
    D --> Actions("configure-github-actions")
    D --> Git("publish-github-changes")

    classDef base fill:#0D2B40,stroke:#214563,stroke-width:1px,color:#8BD5FF
    classDef group fill:#0D2B40,stroke:#214563,stroke-width:1px,color:#8BD5FF,font-weight:bold
    class User,Config,Agent,Plan,Project,Code,Test,Security,Docs,Actions,Git base
    class P,E,D group
    style Agent stroke:#8BD5FF,stroke-width:2px,font-size:20px,font-weight:bold
    linkStyle default stroke:#8497A8,stroke-width:1.2px
```

Os três grupos servem para facilitar a leitura. As oito skills ficam no mesmo nível e podem ser combinadas conforme o pedido.

### Estrutura de diretórios

```text
maribondo/
├── .agents/
│   ├── plugins/marketplace.json
│   └── skills/
│       ├── configure-github-actions/SKILL.md
│       ├── document-service-architecture/SKILL.md
│       ├── implement-dotnet-solution/SKILL.md
│       ├── manage-github-project/SKILL.md
│       ├── plan-backend-solution/SKILL.md
│       ├── publish-github-changes/SKILL.md
│       ├── review-backend-security/SKILL.md
│       └── test-dotnet-solution/SKILL.md
├── .codex/
│   └── agents/
│       ├── maribondo/
│       └── maribondo.toml
├── plugins/maribondo/
│   ├── plugin.json
│   ├── assets/
│   └── skills/
├── scripts/
│   ├── build-plugin.py
│   └── test-plugin.py
└── README.md
```

## Personalização

Para distribuir uma alteração pelo plugin ou incluir outro plugin no catálogo, consulte o [guia de manutenção do marketplace](docs/MARKETPLACE.md).

Para ajustar quando o agente deve agir, edite [maribondo.toml](.codex/agents/maribondo.toml). Para mudar como uma atividade é executada, edite a skill responsável. Mantenha as instruções em inglês e a conversa com o usuário em português brasileiro.

### Como criar uma skill

1. Confira se uma skill existente já cobre a responsabilidade.
2. Crie uma pasta em `.agents/skills/` com um nome curto em letras minúsculas e palavras separadas por hífens.
3. Adicione um arquivo `SKILL.md`. Use o mesmo nome da pasta no campo `name` e explique em `description` quando usar a skill.

Exemplo ilustrativo para uma pasta chamada `review-api-contracts`:

```markdown
---
name: review-api-contracts
description: Compare API contract revisions when a user requests a compatibility review.
---

# Review API contracts

Compare the previous and proposed contracts.
Identify affected consumers and describe any breaking changes.
Report missing information and keep review-only requests read-only.
```

4. Em `developer_instructions` do agente, indique quando consultar `$review-api-contracts` e informe o caminho `.agents/skills/review-api-contracts/SKILL.md`.
5. Abra uma nova sessão e experimente dois pedidos, um que exija a nova skill e outro fora do escopo dela. Confira se o agente respeita os limites do pedido. Atualize a tabela, o diagrama e a contagem de skills ao incorporar a mudança.

## Limitações e responsabilidades humanas

- **Revise as decisões.** O agente pode interpretar requisitos de forma incorreta. Cabe à equipe confirmar prioridades, riscos e critérios de aceite.
- **Controle o acesso.** Aprovar o plano não concede permissões no GitHub. Disponibilize apenas os acessos necessários e nunca cole tokens, senhas ou dados sensíveis na conversa.
- **Confira as evidências.** Uma instrução para executar testes não garante que o ambiente consiga executá-los. Peça os resultados observados e verifique as pendências.
- **Defina até onde o agente pode ir.** Commit, push, merge, release e deploy têm efeitos diferentes. Configurar uma pipeline não autoriza publicar uma versão ou implantá-la em produção.

## Licença

O agente, as skills, os scripts e a documentação do Maribondo estão disponíveis sob a [licença MIT](LICENSE). Pode fazer um fork, adaptar o agente e redistribuir sua versão, inclusive para uso comercial. Mantenha o aviso de direitos autorais e o texto da licença nas cópias ou partes substanciais do software.

A identidade visual do Maribondo e do Universo Basique fica fora da licença MIT. Consulte as [regras de uso das marcas e ilustrações](docs/assets/IDENTIDADE-VISUAL.md) antes de reutilizar o mascote, o avatar, os ícones das skills ou os logotipos.

Se criar algo interessante, compartilhe com a comunidade. **Só não esqueça de alimentar o macaco.** 🍌🐒

## Universo Basique

O Maribondo é um projeto do **Universo Basique**. A proposta aqui é explorar o desenvolvimento de software com IA de um jeito prático, com espaço para entender as decisões, questionar as escolhas e aprender com o código.

<p align="center">
  <a href="https://www.youtube.com/@universobasique"><img alt="Universo Basique no YouTube" src="https://img.shields.io/badge/YouTube-FF0000?style=for-the-badge&amp;logo=youtube&amp;logoColor=white"></a>
  <a href="https://www.instagram.com/adrianobasique"><img alt="Adriano Basique no Instagram" src="https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&amp;logo=instagram&amp;logoColor=white"></a>
  <a href="https://github.com/adrianobasique"><img alt="Adriano Basique no GitHub" src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white"></a>
</p>

<p align="center">
  <img src="docs/assets/maribondo-supervisor.png" width="160" alt="Maribondo de corpo inteiro, sorrindo e fazendo o gesto de colé com a mão">
  <br>
  <em>Idealizado por um humano. Desenvolvido com IA. Supervisionado por um macaco. 🐒</em>
</p>
