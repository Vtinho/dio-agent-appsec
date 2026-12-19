# Prints de evidência

Capturas de tela dos testes reais feitos no Hermes (v1.0.7, modelo `claude-opus-4.6` no plano gratuito da Nous), com a pasta do projeto aberta. A análise completa de cada uma está na seção "Evidências" do [README principal](../../README.md#evidências).

| Arquivo | O que mostra |
|---------|--------------|
| `01-apresentacao-e-skills.png` | O agente se apresenta como DIO Agent e lista a nova skill de análise de vulnerabilidades |
| `02` a `05` (`antes`) | Primeira análise do `lab/app.py`, com a skill ainda sem as regras de contexto e de relatório |
| `06-depois-pergunta-de-contexto-app-py.png` | Depois do ajuste: o agente para e pergunta o contexto |
| `07-depois-relatorio-app-py.png` | Relatório no formato fixo, com a falha provada e severidade justificada |
| `08-validacao-app-corrigido.png` | Validação do `lab/app_corrigido.py`: "mitigada nesse ponto" |
| `09-ubuntu-perguntas-de-contexto.png` | Servidor Ubuntu: o agente pergunta antes de qualquer comando |
| `10` e `11` (`ubuntu-relatorio`) | Risco preliminar médio e relatório completo |
| `12-ubuntu-pede-contexto-antes-de-comandos.png` | Mesmo ao pedir "como configuro?", ele ainda pergunta antes de dar comandos |
