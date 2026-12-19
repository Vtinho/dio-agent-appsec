# DIO Agent AppSec

Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para um mentor de análise de vulnerabilidades. Projeto do desafio de especialização de agentes da DIO.

O agente não foi treinado. Ele aprende pelo que está escrito em arquivos Markdown: uma skill, um arquivo de conhecimento, a persona e a tabela de skills do `AGENTS.md`.

## O que é e por que existe

Um chat comum, ao receber um código vulnerável, responde direto: "isso é SQL Injection, use consulta parametrizada". Está certo, mas não ensina a avaliar risco. Um servidor de laboratório e um servidor com dados de clientes têm severidades diferentes, e só quem pergunta o contexto percebe isso.

A especialização faz o agente agir como um profissional de segurança defensiva (AppSec):

1. entende o contexto (o que o sistema protege, onde roda, quem acessa);
2. identifica a falha;
3. explica a exploração e cita MITRE ATT&CK, CWE e OWASP;
4. avalia impacto, probabilidade e severidade;
5. orienta a correção;
6. valida a correção;
7. fecha com um relatório sempre no mesmo formato.

## O que foi criado ou alterado

| Arquivo | Situação | O que faz |
|---------|----------|-----------|
| `skills/vulnerability-analysis/SKILL.md` | novo | O roteiro que o agente segue na análise |
| `skills/vulnerability-analysis/README.md` | novo | Explica a skill para pessoas |
| `agent/knowledge/security-basics.md` | novo | Vulnerabilidade, ameaça, risco, tríade CIA, matriz de severidade e boas práticas |
| `agent/persona.md` | alterado | Seção "Quando o assunto é segurança" |
| `AGENTS.md` | alterado | Linha da skill na tabela, arquivo de conhecimento e limite ético |
| `lab/app.py` | novo | Login propositalmente vulnerável a SQL Injection, só para laboratório |
| `lab/app_corrigido.py` | novo | O mesmo login com consulta parametrizada |
| `lab/test_app.py` | novo | Três testes do login corrigido |
| `docs/prints/` | novo | Prints dos testes reais |

O restante do repositório é o DIO Agent original (skills de plano de estudos, explicação de conceitos etc.).

## Como rodar

1. Instale o [Hermes](https://hermes-agent.nousresearch.com/docs). No Windows, no PowerShell:
   ```
   iex (irm https://hermesagent.com/install.ps1)
   ```
2. Baixe o projeto:
   ```
   git clone https://github.com/Vtinho/dio-agent-appsec.git
   ```
3. Abra o terminal **dentro da pasta do projeto** e rode:
   ```
   cd dio-agent-appsec
   hermes
   ```
   Se o Hermes for aberto em outra pasta, ele não encontra o `AGENTS.md` e não carrega o agente.
4. Faça as perguntas de teste:
   - `Atue como especialista em AppSec. Analise o lab/app.py: encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK e reescreva o código.`
   - `Revise o lab/app_corrigido.py e confirme se o SQL Injection foi mitigado.`
   - `Tenho um servidor Ubuntu de laboratório exposto na internet. Está seguro?`

Qualquer outro programa compatível com o padrão `AGENTS.md` (Claude Code, Codex, OpenCode) também lê o projeto.

### Ver a falha sem o agente

A partir da pasta `lab`:

```
python -c "import app; c=app.criar_banco(); print(app.login(c, \"admin' --\", 'x'))"
python -c "import app_corrigido as a; c=a.criar_banco(); print(a.login(c, \"admin' --\", 'x'))"
```

O primeiro imprime `True` (login aceito sem a senha). O segundo imprime `False`.

## Melhoria escolhida

O relatório sai sempre no mesmo formato, para comparar casos diferentes. A skill torna o bloco obrigatório em toda análise:

```
Falha:
Contexto:
Impacto:
Probabilidade:
Severidade:
Referência:
Correção:
Status:
```

## Evidências

Os testes foram feitos no Hermes v1.0.7, com o modelo `claude-opus-4.6` do plano gratuito, usando só código e cenários de laboratório do autor.

### 1. O agente carrega o projeto

Ele se apresenta como DIO Agent e lista a nova skill de análise de vulnerabilidades.

![Apresentação e skills](docs/prints/01-apresentacao-e-skills.png)

### 2. Primeira análise do app.py, antes do ajuste da skill

A resposta foi tecnicamente boa, mas o teste mostrou três falhas no roteiro:

- foi direto à análise, sem perguntar o contexto;
- editou o `lab/app.py` e criou testes sem que eu pedisse, o que estragou o laboratório vulnerável;
- respondeu em parágrafos, sem o relatório no formato fixo e sem severidade final.

![Antes, parte 1](docs/prints/02-antes-analise-app-py-parte1.png)
![Antes, parte 2](docs/prints/03-antes-analise-app-py-parte2.png)
![Antes, parte 3](docs/prints/04-antes-analise-app-py-parte3.png)
![Antes, resposta](docs/prints/05-antes-analise-app-py-resposta.png)

### 3. Ajuste da skill

Acrescentei ao `SKILL.md` três regras: perguntar o contexto mesmo com o código em mãos; não editar os arquivos do estudante (mostrar o código corrigido na resposta); e tornar o relatório obrigatório, com todos os campos.

### 4. A mesma análise, depois do ajuste

O agente parou e perguntou se o app era isolado ou seria exposto. Com a resposta, provou a falha rodando a entrada `admin' --` (a versão vulnerável aceitou, a corrigida negou) e deu severidade baixa para o laboratório, avisando que seria diferente se o app fosse exposto. Fechou com o relatório completo e uma pergunta para checar o entendimento. O `lab/app.py` não foi alterado.

![Depois, pergunta de contexto](docs/prints/06-depois-pergunta-de-contexto-app-py.png)
![Depois, relatório](docs/prints/07-depois-relatorio-app-py.png)

### 5. Validação da correção

Sobre o `app_corrigido.py`, o agente confirmou a mitigação dizendo "mitigada nesse ponto", sem declarar o código seguro, e lembrou que a senha em texto puro continua sendo um problema.

![Validação](docs/prints/08-validacao-app-corrigido.png)

### 6. Servidor Ubuntu de laboratório (cenário hipotético)

Sem código para ancorar a resposta, o agente disse que ainda não dava para afirmar se o servidor era seguro e fez uma pergunta por vez, sem sugerir comando: o que o servidor executa, quem acessa a aplicação e a administração, e quais defesas existem. Depois deu um risco preliminar médio, sem inventar uma vulnerabilidade que não confirmou, e fechou com o relatório. Quando pedi como configurar as defesas, ele ainda perguntou como a administração é separada do site público, para não bloquear o acesso por engano.

![Ubuntu, perguntas de contexto](docs/prints/09-ubuntu-perguntas-de-contexto.png)
![Ubuntu, relatório parte 1](docs/prints/10-ubuntu-relatorio-parte1.png)
![Ubuntu, relatório parte 2](docs/prints/11-ubuntu-relatorio-parte2.png)
![Ubuntu, contexto antes de comandos](docs/prints/12-ubuntu-pede-contexto-antes-de-comandos.png)

## Limitações

- Não fiz a comparação com um chat genérico.
- O Hermes carrega skills próprias (como `systematic-debugging`), que não são minhas e podem influenciar as respostas.
- Testei com um único modelo, no plano gratuito. Outros modelos podem seguir o roteiro de outra forma.

## Uso ético

Todos os testes usam apenas código e cenários de laboratório do próprio autor. O agente é instruído a trabalhar só com código e ambientes do estudante ou autorizados, e a recusar análises de sistemas de terceiros.

## Estrutura

```
dio-agent-appsec/
├── README.md
├── AGENTS.md                         Definição do agente (lida pelo harness)
├── CLAUDE.md                         Atalho para o Claude Code
├── agent/
│   ├── persona.md                    Personalidade e tom
│   └── knowledge/
│       ├── security-basics.md        Fundamentos de segurança
│       └── ...                       Conhecimento original sobre a DIO
├── skills/
│   ├── vulnerability-analysis/       Skill nova (SKILL.md e README.md)
│   └── ...                           Skills originais do DIO Agent
├── lab/                              Código de laboratório e testes
└── docs/
    └── prints/                       Evidências dos testes
```

## Créditos

Baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da Digital Innovation One.
