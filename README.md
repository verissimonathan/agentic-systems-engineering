# Engenharia de agentes de IA

[English edition · Course, workshop and study guide](en/README.md)

**Curso em português · V2 · 14 módulos · 56 aulas · 31 laboratórios interativos**

Como um agente retoma uma tarefa interrompida sem enviar o mesmo relatório duas vezes? Como decide quais memórias pode usar? O que acontece quando o próprio agente chama outro programa de IA, como Claude Code ou Codex?

Este curso acompanha uma execução no **Agentic Chat** para responder a essas perguntas. O fio condutor é o *harness*, o software que prepara o contexto, coordena o modelo, controla ferramentas e verifica os efeitos de cada ação.

[Baixar o curso completo em ZIP](https://github.com/verissimonathan/agentic-systems-engineering/archive/refs/heads/main.zip) · [Ver o HTML](index.html) · [Explorar o projeto em Python](ada.py)

![Página inicial com o sumário dos 14 módulos e o mapa de componentes do Agentic Chat](preview.png)

## Como estudar

1. Baixe o ZIP e extraia a pasta. Abra **index.html** no navegador. A página de arquivos do GitHub mostra o código do HTML.
2. Comece pela aula 1 para acompanhar o caso completo ou pela aula 5 para ir direto ao harness.
3. Antes de mexer nos controles de um laboratório, anote sua previsão. Compare o resultado com os trechos de TypeScript incluídos na aula.
4. Resolva o exercício, confira a solução comentada e marque a aula como concluída. Volte aos 56 flashcards para revisar.
5. Nas aulas 53 a 56, execute o projeto em Python e estenda a implementação com os testes de aceite.

Para estudar em inglês, abra **en/index.html**. Mantenha as pastas juntas para usar o seletor de idioma na mesma aula. Cada idioma guarda progresso e notas separadamente. O projeto em inglês está em [en/ada.py](en/ada.py).

O HTML funciona **offline**, sem servidor, conta de IA ou instalação de pacotes. Os links para o GitHub, artigos e documentação exigem internet. As referências ao repositório privado de origem também exigem acesso a ele.

O progresso e as anotações ficam no armazenamento local do navegador, quando disponível. Use **Baixar anotações** para exportar seu caderno em Markdown antes de mudar de navegador, mover o arquivo ou limpar os dados locais.

**Público e pré-requisitos.** O curso foi pensado para quem desenvolve sistemas de IA. Familiaridade com APIs, SQL e programação ajuda. Os exemplos do produto estão em TypeScript. A oficina usa Python. Reserve cerca de 40 a 59 horas se for ler os trechos, resolver os exercícios e implementar as extensões.

## Escolha uma trilha

| Objetivo | Aulas sugeridas |
| --- | --- |
| Entender o harness e seus limites | 1, 5, 6, 9 a 12, 33 a 36 |
| Investigar contexto e memória | 13 a 20, 49 |
| Trabalhar com permissões e isolamento | 21 a 24, 29 a 32, 41 a 44 |
| Diagnosticar falhas de produção | 45 a 52 |
| Construir uma réplica didática | 53 a 56 |

## Programa

| Módulo | Aulas | O que você vai investigar |
| --- | --- | --- |
| 01 · Fundamentos | 01–04 | Como separar pessoa, agente, conversa, execução e ambiente |
| 02 · Harness Engineering | 05–08 | Quem prepara o pedido, aceita uma ação e comprova a entrega |
| 03 · Agent loop | 09–12 | Estados, repetição, continuação e correções durante um turno |
| 04 · Context Engineering | 13–16 | Montagem do prompt, limites de tokens, compactação e cache |
| 05 · Memory Engineering | 17–20 | Escopo, evidências, contradições, recuperação e esquecimento |
| 06 · Ferramentas, MCP e skills | 21–24 | Descoberta de capacidades, contratos, aprovações e procedimentos |
| 07 · Inferência e modelos | 25–28 | APIs, programas de linha de comando, juízes, custos e contingências |
| 08 · Sandboxes e runtime | 29–32 | Computadores conectados, usuários Linux, recursos e worktrees |
| 09 · Harnesses aninhados | 33–36 | Dois loops, sessões reutilizáveis, compactação e reconexão |
| 10 · Orquestração multiagente | 37–40 | Roteamento, consultas, missões, paralelismo e rotinas |
| 11 · Identidade e governança | 41–44 | Origem das instruções, confidencialidade e autorização por versão |
| 12 · Execução durável | 45–48 | Outbox, filas, recuperação depois de falhas e replay |
| 13 · Evals e observabilidade | 49–52 | Efeito da memória, custo por acerto, latência e regressões |
| 14 · Oficina | 53–56 | Um agente executável e dez critérios para avaliar sua extensão |

## O que experimentar nos laboratórios

- **Aula 5 — execução passo a passo.** Inspecione o pedido de Lia, os eventos do modelo, a chamada de ferramenta e o resultado produzido por Ada.
- **Aula 15 — inspetor de contexto.** Distribua tokens entre sistema, skills, ferramentas, memória, conversa e resultados. Observe quando a entrada deixa de caber.
- **Aulas 17 e 18 — memória.** Registre uma informação, contradiga a versão anterior, alterne entre dois agentes e confira quem consegue recuperar o fato.
- **Aulas 34 e 36 — sessões.** Mude a idade da sessão, a quantidade de tokens ou o tempo de desconexão. Compare retomar trabalho com iniciar outra sessão.
- **Aulas 51 e 52 — operação.** Investigue onde três execuções gastaram tempo e avalie uma versão candidata por qualidade, custo e violações.

Os simuladores usam dados fictícios e regras simplificadas. As medições ilustram as relações entre variáveis. O curso também inclui glossário, exercícios resolvidos, diagramas interativos e leituras comparativas sobre LangGraph, Letta, OpenClaw, CrewAI, Temporal e SDKs de agentes.

## Oficina · Ada de Bolso

O [ada.py](ada.py) é o mesmo arquivo disponível para download dentro do curso. Use **Python 3.10 ou mais recente**. O programa depende apenas da biblioteca padrão e usa SQLite em uma pasta temporária. Cada execução recria os dados.

Na pasta extraída, rode os comandos abaixo. No Windows, use `py` no lugar de `python3` se necessário.

```bash
python3 ada.py 1
python3 ada.py 11
python3 ada.py 12
```

| Etapas | Experimento |
| --- | --- |
| 1–4 | Observar um modelo determinístico, limitar o loop, validar a ferramenta e persistir o pedido |
| 5–8 | Selecionar o contexto, filtrar memórias, buscar por termos e simular um computador |
| 9–10 | Verificar uma aprovação por versão e consultar um agente com limite de profundidade |
| 11 | Interromper o worker depois de gravar o recibo e retomar sem duplicar o efeito |
| 12 | Executar os nove testes automatizados. Também é a etapa padrão quando nenhum número é informado |

Na etapa 11, a mensagem **queda após efeito** faz parte do experimento. O resultado esperado é o estado `done` e um único recibo para `r1`. Na etapa 12, procure `OK` ao final da suíte.

A réplica usa um modelo determinístico, um computador simulado e um destino local. Não executa comandos recebidos do modelo nem fornece isolamento real de processos. O projeto final propõe ampliar essa base para testar concorrência, recuperação, autorização e efeitos externos.

## Origem e licença

Estudo independente da revisão [7a1bc50 de verissimonathan/agentic-chat](https://github.com/verissimonathan/agentic-chat/tree/7a1bc507dfc32ae6a74cffd37d7c7f92da78576e). O HTML incorpora trechos do código original e aponta para as linhas, testes e decisões arquiteturais da revisão estudada. Os cenários de Lia, Ada e Ivo e os exercícios foram criados para o curso.

Based on agentes.chat by AGENTESCHAT, LLC (https://agentes.chat)

agentes.chat — Copyright (C) 2026 AGENTESCHAT, LLC and contributors.

Distribuição sob **AGPL-3.0-only**, com os termos adicionais do projeto de origem. Consulte [LICENSE](LICENSE), [NOTICE](NOTICE) e [TRADEMARKS.md](TRADEMARKS.md). Este material educacional não representa uma publicação oficial da AGENTESCHAT, LLC.
