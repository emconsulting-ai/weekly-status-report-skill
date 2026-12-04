---
name: weekly-status-report
description: "Gera o status report semanal de um projeto em .pptx no formato de 3 colunas (Realizado, Previsto para a próxima semana, Bloqueios e pontos de atenção), uma frente por slide e uma capa com semáforo. Use quando o usuário pedir 'faça o status desta semana', status report, report semanal ou atualização de projeto para cliente ou diretoria."
---

# Status report semanal (3 colunas)

## Entrada

O usuário costuma mandar os itens soltos ("terminamos X, semana que vem Y, travado em Z"). Organize por **frente** (ex.: RH/DP, Operações, TI) e por coluna:

- **Realizado nas últimas semanas**: entregas concluídas, com verbo no passado e resultado ("Skill X em produção com 2 competências").
- **Previsto para a próxima semana**: compromissos verificáveis, com verbo no infinitivo.
- **Bloqueios e pontos de atenção**: o que depende do cliente ou de terceiros, com o que precisa e de quem.

Atribua o semáforo de cada frente: verde (no prazo), amarelo (risco), vermelho (bloqueado). Se não der para inferir, pergunte.

## Gerar

1. Monte o `status.json` (formato no topo de `scripts/status_report.py` e em `status_exemplo.json`).
2. Rode `python3 scripts/status_report.py --dados status.json --saida Status_Report_<projeto>_<AAAA-MM-DD>.pptx` (requer `python-pptx`).
3. Abra o PDF/imagens dos slides e confira se nada transbordou. Mais de 6 itens numa coluna: resuma.

## Regras de texto

- Itens curtos (até 2 linhas), sem jargão interno.
- Não repita na coluna "Realizado" o que já foi reportado semana passada, a menos que tenha mudado de status.
- Todo bloqueio diz **o que** falta e **de quem**.
- Mantenha a semana no formato "dd/mm a dd/mm/aaaa".

Responda com o arquivo e uma linha com o principal ponto de atenção da semana.
