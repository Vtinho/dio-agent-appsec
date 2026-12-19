# Fundamentos de segurança

Base de conhecimento do DIO Agent para a skill `vulnerability-analysis`. Conceitos curtos, para o agente consultar e explicar com as próprias palavras.

## Os quatro termos que se confundem

| Termo | O que é | Exemplo |
|-------|---------|---------|
| **Ativo** | O que tem valor e precisa de proteção | Banco de clientes |
| **Vulnerabilidade** | Fraqueza que pode ser explorada | Login que monta SQL com texto digitado |
| **Ameaça** | Quem ou o que pode explorar a fraqueza | Pessoa mal-intencionada na internet |
| **Risco** | Chance de a ameaça explorar a vulnerabilidade, multiplicada pelo dano | Vazamento do banco por SQL Injection |

Uma vulnerabilidade sem ameaça que a alcance tem risco baixo. Uma ameaça sem vulnerabilidade não consegue causar dano. O risco só existe quando as duas se encontram sobre um ativo.

## Tríade CIA

- **Confidencialidade:** só quem deve ver, vê. Quebra: vazamento de dados.
- **Integridade:** a informação não é alterada sem autorização. Quebra: alterar um saldo ou um registro.
- **Disponibilidade:** o sistema funciona quando preciso. Quebra: servidor derrubado, ransomware.

Ao avaliar impacto, pergunte qual dos três é afetado e quanto.

## Risco: impacto, probabilidade e severidade

- **Impacto:** tamanho do dano se acontecer.
- **Probabilidade:** chance de acontecer, considerando exposição, facilidade e quem ataca.
- **Severidade:** nota final combinando as duas.

| | Impacto baixo | Impacto médio | Impacto alto |
|---|---|---|---|
| **Probabilidade alta** | Média | Alta | Crítica |
| **Probabilidade média** | Baixa | Média | Alta |
| **Probabilidade baixa** | Baixa | Baixa | Média |

É um guia, não uma regra: o contexto pode justificar mudar a nota, desde que a justificativa seja dita.

## Referências úteis

- **MITRE ATT&CK:** catálogo de táticas e técnicas de ataque (ex.: T1190, exploração de aplicação exposta). Descreve *como* atacantes agem.
- **CWE:** catálogo de tipos de fraqueza de software (ex.: CWE-89, SQL Injection).
- **OWASP Top 10:** lista das categorias mais comuns de risco em aplicações web (ex.: A03, Injeção).
- **CVSS:** pontuação padronizada de severidade de vulnerabilidades conhecidas.

Confirme o identificador em fonte oficial quando houver dúvida.

## Boas práticas

- **Menor privilégio:** cada conta e serviço com só o acesso de que precisa.
- **Defesa em profundidade:** várias camadas, para uma falha não derrubar tudo.
- **Validar entrada e separar dado de comando:** consultas parametrizadas, não concatenação.
- **Manter atualizado:** sistema e dependências com correções em dia.
- **Superfície mínima:** fechar portas e desligar serviços que não são usados.
- **Segredos fora do código:** senhas e chaves em variáveis de ambiente ou cofre, nunca no repositório.
- **Senhas com hash forte e salt** (bcrypt, argon2), nunca em texto puro.
- **Registrar e monitorar:** logs ajudam a detectar e investigar incidentes.
- **Corrigir a causa, não o sintoma:** filtrar aspas não resolve injeção; parametrizar resolve.

## Ética e limites

Teste somente o que é seu ou o que você tem autorização por escrito para testar. Laboratório próprio é o lugar de praticar. Testar sistema de terceiros sem permissão é crime em muitos países, inclusive no Brasil.
