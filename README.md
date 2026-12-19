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
| [Análise de vulnerabilidades](skills/vulnerability-analysis/README.md) | Analisa uma falha de segurança perguntando o contexto antes e avaliando impacto, probabilidade e severidade | "Tenho um servidor Ubuntu de laboratório exposto na internet. Está seguro?" |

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
│   └── knowledge/           O que o agente sabe (DIO e security-basics.md)
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
│   └── vulnerability-analysis/  Skill de segurança (SKILL.md + README.md)
├── lab/                     Apps de laboratório: app.py (vulnerável) e app_corrigido.py
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🛡️ Especialização: mentor de análise de vulnerabilidades

Este fork do DIO Agent ganhou uma especialização em **segurança defensiva (AppSec)**, feita só com arquivos, sem treinar modelo.

**Por quê:** um chat comum responde "isso é SQL Injection" e para. Um profissional de segurança primeiro pergunta o que o sistema protege e onde ele roda, porque a severidade depende disso. O agente passa a fazer o mesmo: **pergunta antes de agir**, avalia impacto, probabilidade e severidade, orienta a correção e entrega sempre um relatório no mesmo formato.

### O que foi criado ou alterado

| Arquivo | O que mudou |
|---------|-------------|
| `skills/vulnerability-analysis/SKILL.md` | **Novo.** O roteiro que o agente segue (contexto, falha, exploração, risco, correção, validação, relatório) |
| `skills/vulnerability-analysis/README.md` | **Novo.** Explica a skill para pessoas |
| `agent/knowledge/security-basics.md` | **Novo.** Vulnerabilidade, ameaça, risco, tríade CIA, matriz de severidade, boas práticas |
| `agent/persona.md` | **Alterado.** Seção "Quando o assunto é segurança" |
| `AGENTS.md` | **Alterado.** Nova linha na tabela de skills, novo arquivo de conhecimento e limite ético |
| `lab/app.py` | **Novo.** Login propositalmente vulnerável a SQL Injection (só para laboratório) |
| `lab/app_corrigido.py` | **Novo.** A mesma função com consulta parametrizada |
| `lab/test_app.py` | **Novo.** Três testes do login corrigido (gerado pelo próprio agente e ajustado por mim) |
| `docs/prints/` | **Novo.** Prints dos testes reais, descritos no README da pasta |

### Como rodar

1. Instale o [Hermes](https://hermes-agent.nousresearch.com/docs). No Windows, no PowerShell: `iex (irm https://hermesagent.com/install.ps1)`. Eu usei a opção gratuita, sem importar configurações de outro agente e sem telemetria.
2. `git clone` este repositório.
3. **Abra o terminal dentro da pasta do projeto** e rode `hermes`. Em outra pasta ele não encontra os arquivos.
4. Teste:
   - *"Atue como especialista em AppSec. Analise o `lab/app.py`: encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK e reescreva o código."*
   - *"Revise o `lab/app_corrigido.py` e confirme se o SQL Injection foi mitigado."*
   - *"Tenho um servidor Ubuntu de laboratório exposto na internet. Está seguro?"*

Para ver a falha sem o agente, a partir da pasta `lab`:

```bash
python -c "import app; c=app.criar_banco(); print(app.login(c, \"admin' --\", 'x'))"           # True: login aceito sem senha
python -c "import app_corrigido as a; c=a.criar_banco(); print(a.login(c, \"admin' --\", 'x'))"  # False
```

### Melhoria escolhida

**Relatório sempre no mesmo formato**, para comparar casos diferentes: falha, contexto, impacto, probabilidade, severidade, referência, correção e status. A skill torna o bloco obrigatório em toda análise.

### Evidências

Todos os testes foram feitos no Hermes v1.0.7, com o modelo `claude-opus-4.6` do plano gratuito, em código e cenários de laboratório meus.

**1. O agente carrega o projeto.** Ele se apresenta como DIO Agent e lista a nova skill.

![Apresentação e skills](docs/prints/01-apresentacao-e-skills.png)

**2. Primeira análise do `app.py` (antes do ajuste da skill).** A resposta foi tecnicamente boa (CWE-89, OWASP A03, T1190 só como referência condicional, "mitigada nesse ponto"), mas o teste revelou três falhas no meu roteiro:

- foi direto à análise, **sem perguntar o contexto**;
- **editou o `lab/app.py` e criou testes sem eu pedir**, estragando o laboratório vulnerável;
- respondeu em parágrafos, **sem o relatório no formato fixo** e sem severidade final.

![Antes, parte 1](docs/prints/02-antes-analise-app-py-parte1.png)
![Antes, parte 2](docs/prints/03-antes-analise-app-py-parte2.png)
![Antes, parte 3](docs/prints/04-antes-analise-app-py-parte3.png)
![Antes, resposta](docs/prints/05-antes-analise-app-py-resposta.png)

**3. Ajuste da skill.** Acrescentei ao `SKILL.md` três regras: perguntar o contexto mesmo com o código em mãos; não editar os arquivos do estudante (mostrar o código corrigido na resposta); e tornar o relatório obrigatório, com todos os campos.

**4. Mesma análise, depois do ajuste.** O agente **parou e perguntou** se o app era isolado ou seria exposto. Com a minha resposta, provou a falha rodando a entrada `admin' --` (a versão vulnerável aceitou, a corrigida negou), deu **severidade baixa para o laboratório** e avisou que seria diferente se o app fosse exposto. Fechou com o relatório completo e uma pergunta para checar meu entendimento. O `lab/app.py` ficou intacto.

![Depois, pergunta de contexto](docs/prints/06-depois-pergunta-de-contexto-app-py.png)
![Depois, relatório](docs/prints/07-depois-relatorio-app-py.png)

**5. Validação da correção.** Sobre o `app_corrigido.py`, o agente confirmou a mitigação e disse "mitigada nesse ponto", nunca "seguro", lembrando que a senha em texto puro continua sendo um problema.

![Validação](docs/prints/08-validacao-app-corrigido.png)

**6. Servidor Ubuntu de laboratório (cenário hipotético, sem alvo real).** Sem nenhum código para ancorar a resposta, o agente disse "ainda não dá para afirmar" e fez **uma pergunta por vez, sem sugerir nenhum comando**: o que o servidor executa, quem acessa a aplicação e a administração, e quais defesas existem. Só então deu um **risco preliminar médio** (e não "seguro"), sem inventar uma vulnerabilidade que não confirmou, e fechou com o relatório. Depois me pediu para escolher o controle que mais reduz a exposição da administração e corrigiu uma nuance técnica da minha resposta. Quando pedi "como configuro isso no Ubuntu?", ele **ainda perguntou antes de dar comandos**, para não bloquear o site público por engano.

![Ubuntu, perguntas de contexto](docs/prints/09-ubuntu-perguntas-de-contexto.png)
![Ubuntu, relatório parte 1](docs/prints/10-ubuntu-relatorio-parte1.png)
![Ubuntu, relatório parte 2](docs/prints/11-ubuntu-relatorio-parte2.png)
![Ubuntu, contexto antes de comandos](docs/prints/12-ubuntu-pede-contexto-antes-de-comandos.png)

### Limitações

- Não fiz a comparação com um chat genérico.
- O agente também carrega skills próprias do Hermes (como `systematic-debugging`), que não são minhas e podem influenciar as respostas.
- Testei com um único modelo, no plano gratuito. Outros modelos podem seguir o roteiro de forma diferente.

### Uso ético

Todos os testes usam apenas código e cenários de laboratório do próprio autor. O agente é instruído a recusar análises de sistemas de terceiros.

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
