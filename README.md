# Weekly Status Report Skill

> Gera o status report semanal em .pptx no formato de 3 colunas: realizado, previsto e bloqueios, com semáforo por frente.

**Gestão de projetos · Apresentações** · Open source por [Movimento.ai](https://www.movimento.ai)

*English:* Generates a weekly 3-column status report deck (done, next, blockers) with a traffic-light cover.

## O que faz

- Gerador em Python (`scripts/status_report.py`, python-pptx)
- Uma frente por slide e capa com semáforo
- Regras de texto para itens curtos e bloqueios acionáveis

## Como usar

Este repositório é uma **Agent Skill** (formato `SKILL.md`), pronta para o Claude e outros agentes compatíveis.

1. Baixe o repositório como `.zip` (ou `git clone`).
2. No Claude, adicione a pasta como skill (Configurações → Capabilities → Skills), ou copie para `~/.claude/skills/` no Claude Code.
3. Peça a tarefa em linguagem natural; a skill é acionada pela descrição no `SKILL.md`.

Os scripts também rodam isoladamente; veja o `SKILL.md` para comandos e dependências.

## Arquivos

- `SKILL.md`
- `scripts/status_report.py`
- `status_exemplo.json`

## Privacidade

Todos os exemplos, parâmetros e nomes deste repositório são fictícios ou foram anonimizados. Nenhum dado de cliente está incluído.

## Sobre a Movimento.ai

A [Movimento.ai](https://www.movimento.ai) é uma consultoria de estratégia e implementação de IA: assessment, governança, agentes, skills e treinamento. Quer adaptar este material para a sua operação? [Agende uma conversa](https://calendly.com/eniomoraes/30min).

Veja todos os projetos abertos em [movimento-ai-open-skills](https://github.com/emconsulting-ai/movimento-ai-open-skills).

## Licença

[MIT](LICENSE) © 2026 Movimento.ai
