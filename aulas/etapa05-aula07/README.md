# Aula 7 — A Aula 6, com a turma: o servidor da ação, revisado; e a régua antes do detector

!!! warning "Os exemplos mudaram de nome em 30/11"
    As pastas e os pacotes dos exemplos deixaram de usar o número da aula da turma presencial: `aula03_visao` agora é `ex02_visao`, `aula06_percepcao` é `ex03_percepcao`, `aula07_acoes` é `ex04_acoes`, e `aula09-metrica` é `ex05-banco-de-provas`. **Esta página já está com os nomes novos.** Se você copiou ou compilou algum exemplo antes de 30/11, veja [a tabela de nomes e o que fazer](../../recursos/nomes-dos-exemplos.md) — nada do que você fez se perde.

**Segunda, 30/11/2026 · Zoom · 1h30 · Etapa 5 · turma live**

[:material-file-pdf-box: Slides da Aula 7 (PDF)](apresentacao-aula07.pdf){ .md-button .md-button--primary }
[:material-book-open-variant: Página da Aula 6](../etapa04-aula06/index.md){ .md-button }
[:material-clipboard-check: Tarefa: o servidor da sua ação](../../tutoriais/tarefa-aula06-servidor-acao.md){ .md-button }
[:material-file-document-check: TP2 — enunciado, checklist e gates](../../recursos/tp2.md){ .md-button }
[:material-code-tags: Exemplo `ex05-banco-de-provas`](../../exemplos/ex05-banco-de-provas/index.md){ .md-button }

## Como esta página funciona

A aula **demonstra**; a tarefa **executa**. Esta aula teve dois papéis: **revisar com a turma** o conteúdo da Aula 6 — que foi publicado em 23/11 e estudado pelo material, sem encontro ao vivo — e **abrir o assunto seguinte**. Os três primeiros blocos seguem a [página da Aula 6](../etapa04-aula06/index.md), que continua sendo a referência: aqui ficam o roteiro da revisão e as perguntas. O quarto bloco é novo, e está inteiro nesta página.

Sobre os blocos de comando: cada bloco diz, na primeira linha, **em qual terminal** ele roda, e pode ser **colado inteiro de uma vez**. Abaixo de cada bloco, **Tem de aparecer** diz o que você deve ver.

## Cenas dos últimos episódios

**O que a Aula 6 deixou — no material.** Um servidor de ação tem **três funções** (aceitar o pedido, aceitar parar, executar). Dentro do laço há uma **ordem**: cancelamento primeiro, trabalho depois, feedback por último. Uma tarefa aceita termina de **três jeitos** — concluída, cancelada, abortada —, e rejeitar acontece antes. **Duas linhas** fazem o servidor ouvir; sem elas ele compila, roda, e fica surdo. O servidor do seu projeto nasce de uma **cópia** do exemplo, com quatro nomes trocados. E o TP2 pede **quatro coisas**, das quais as tarefas das Aulas 4, 5 e 6 entregam metade.

**As peças antigas que voltam hoje.**

| Peça | De onde vem | Onde entra hoje |
|---|---|---|
| O servidor e o cliente do exemplo `ex04-acoes` | Aulas 5 e 6 | os três casos, ao vivo |
| O pacote de interfaces do projeto, com a sua ação | tarefas das Aulas 4 e 5 | é de onde o **seu** servidor importa |
| A segmentação por cor, e a oclusão | Aula 3 | hoje se mede onde ela falha |
| A mensagem de detecção (`Deteccao`, `Deteccoes`) | Aulas 4 e 5 | é o que o detector treinado vai publicar |

## A ideia em uma frase

Hoje a turma **confere junto** o que estudou sobre o servidor da ação — e dá o passo seguinte: antes de trocar o detector, a **régua** que diz se ele presta.

## O que você sai sabendo hoje, e o que isso vale no seu projeto

| Você sai sabendo | No seu projeto, isso vale |
|---|---|
| Ler um servidor de ação: três decisões, três funções | são as três funções que você escreve |
| A ordem dentro do laço, e as duas linhas que fazem o servidor ouvir | o seu robô para na hora — e há evidência disso |
| Levar o exemplo para o seu pacote, e testar sem a câmera | é o passo a passo da tarefa desta semana |
| O que o TP2 pede, e quanto dele você já tem | você sabe por onde começar |
| Dizer com um número se um detector presta | é a medida que acompanha o seu rastreamento no TP2 |

## Blocos 1 a 3 — A Aula 6, revisada

O conteúdo está na [página da Aula 6](../etapa04-aula06/index.md). Na aula, cada parte começou por uma pergunta à turma — use-as para conferir o seu estudo:

| A pergunta | Onde está a resposta |
|---|---|
| Um serviço tem uma função. Um servidor de ação tem quantas, e o que cada uma decide? | [Três decisões, não uma](../etapa04-aula06/index.md#tres-decisoes-nao-uma) |
| Por que o teste do cancelamento é a primeira coisa do laço? | [Decisão 3: executar — e a ordem dentro do laço](../etapa04-aula06/index.md#decisao-3-executar-e-a-ordem-dentro-do-laco) |
| Qual a diferença entre rejeitar, cancelar e abortar? | [Três verbos para terminar](../etapa04-aula06/index.md#tres-verbos-para-terminar-e-um-resultado-sempre) e o [caso 1](../etapa04-aula06/index.md#caso-1-o-servidor-desiste-abortar) |
| Sem as duas linhas, o que o servidor deixa de ouvir? | o [caso 2](../etapa04-aula06/index.md#caso-2-o-servidor-surdo-duas-linhas-a-menos) e [Por que ele ficou surdo](../etapa04-aula06/index.md#por-que-ele-ficou-surdo-uma-fila-uma-linha-de-execucao) |
| Por que "o código existe" não serve de evidência do cancelamento? | o [caso 3](../etapa04-aula06/index.md#caso-3-as-duas-linhas-de-volta-agora-ele-ouve) |
| De onde nasce o servidor do seu projeto, e como testá-lo sem câmera? | [Bloco 2](../etapa04-aula06/index.md#bloco-2-do-exemplo-ao-seu-servidor) e a [tarefa](../../tutoriais/tarefa-aula06-servidor-acao.md) |
| O que o TP2 pede, e o que se entrega? | [Bloco 3](../etapa04-aula06/index.md#bloco-3-o-tp2-lido) e a [página do TP2](../../recursos/tp2.md) |

**O caso 2, como foi mostrado hoje.** Com as duas linhas fora do servidor, o cliente pediu trinta segundos — e ninguém tocou em nada:

```text
objetivo aceito - acompanhando (Ctrl+C cancela)
  ... 2.8s  progresso=9%  vistos=2
RESULTADO: total_visto=2  confianca_media=0.76  quadros=0  |  abortada: percepcao muda ha mais de 3.0s
```

A percepção estava no ar, publicando quinze vezes por segundo, e o servidor não leu nenhuma mensagem: `quadros=0`. Ele fica surdo para a câmera **e** para o cancelamento — o [guia de estudo da Aula 6](../../tutoriais/estudo-aula06-servidor-acao.md#2-reproduza-os-tres-casos-e-um-a-mais-35-min) mostra o pedido de cancelamento sendo ignorado.

## Bloco 4 — O passo seguinte: a régua antes do detector

!!! info "Este bloco não coube na aula de 30/11"
    Os blocos 1 a 3 foram dados ao vivo; este ficou para a **[Aula 8](../etapa05-aula08/index.md)**, que abre com ele e continua com o detector treinado. O texto abaixo segue valendo como referência: é o mesmo conteúdo, com mais detalhe.

### Por que a cor acaba — e por que medir vem antes

A segmentação por cor responde a uma pergunta: **"onde há vermelho?"**. Ela nunca respondeu "onde há um tomate?", e isso não era um problema enquanto a única coisa vermelha na cena era o tomate. O que quebra não é a técnica: é a cena. Entra um pano vermelho ao fundo, a luz da tarde muda, o objeto aparece parcialmente escondido. Cada caso tem conserto, e cada conserto é mais uma condição no código — que ninguém sabe justificar.

Um detector treinado troca as regras por exemplos. Mas "ficou melhor" continua sendo impressão. Por isso a régua vem **antes** do detector: um número, produzido sobre **dado fixo**, por uma regra declarada **antes** de rodar. No TP2, o seu rastreamento vem acompanhado de uma medida do que ele acerta — e de como você mediu.

### Uma métrica é uma decisão — e depende do seu domínio

A régua desta disciplina:

> **taxa de alvo mantido** = quadros em que o detector achou o alvo no lugar certo, dividido pelos quadros em que o alvo **realmente** estava na cena.

"No lugar certo" tem definição: a caixa detectada e a verdadeira se sobrepõem bem — IoU (a área comum dividida pela área que as duas ocupam juntas) de 0,5 ou mais. A outra metade da conta é o **falso positivo**: o detector "achou", e o alvo nem estava na cena.

| Se o seu robô… | o erro que dói é | então priorize |
|---|---|---|
| **freia** ao ver obstáculo | o falso positivo (a freada fantasma) | não ver o que não existe |
| **conta** frutos maduros | perder o alvo (contar a menos) | a taxa de alvo mantido |
| **segue** uma pessoa | trocar de alvo no meio | manter o mesmo alvo |
| **inspeciona** peças | deixar refugo passar | não perder nenhum, sabendo quantos falsos isso custa |

Medir exige **o mesmo dado**: dois detectores comparados em filmagens diferentes não foram comparados. Na prática, é um vídeo gravado, com a resposta certa quadro a quadro (o **rótulo**) — ou, como no exemplo, um vídeo **gerado**, em que o rótulo sai de graça.

### O banco de provas: três detectores, uma régua

Não precisa de ROS 2, nem de câmera: é Python e OpenCV.

```bash
# ── Terminal B · uma vez por terminal ─────────────────
export PB_USER=seu-usuario-github          # ← troque pelo seu usuário do GitHub
export PB_DIR="$HOME/pb-live-$PB_USER"
export PB_WS="$PB_DIR/ros2_ws"

rm -rf /tmp/PBRoboticos_live_prof_dacio
git clone --depth 1 https://github.com/Prof-Dacio-INFNET/PBRoboticos_live_prof_dacio.git /tmp/PBRoboticos_live_prof_dacio
[ -d "$PB_DIR/ex05-banco-de-provas" ] || cp -r /tmp/PBRoboticos_live_prof_dacio/exemplos/ex05-banco-de-provas "$PB_DIR/"
cd "$PB_DIR/ex05-banco-de-provas"
python3 gerar_video.py
python3 avaliar.py
```

**Tem de aparecer:** `cena.avi   240 quadros, 640x480 @ 20 fps` e `rotulos.csv`; depois um bloco por detector, e o placar no fim. Os números das duas primeiras linhas de cada bloco são **determinísticos** — rodando de novo, saem idênticos:

| detector | taxa de alvo mantido | falso positivo |
|---|---|---|
| `hsv_ingenuo` | 66,2% (139 de 210) | 43,3% (13 de 30) |
| `hsv_com_area` | 94,8% | 6,7% |
| `hsv_adaptativo` | 100,0% | 10,0% |

Estes são os números no **Ubuntu 22.04 com o OpenCV do apt** (4.5.4), que é o ambiente da disciplina. Com outra versão do OpenCV eles podem mudar em alguns décimos, porque o vídeo é comprimido; **na mesma máquina**, rodando de novo, saem idênticos.

A linha `custo` (milissegundos por quadro) **muda** a cada rodada e de máquina para máquina: ela é assunto da próxima aula.

A cena tem quatro trechos, e cada um foi construído para quebrar uma coisa diferente:

| Quadros | O que acontece | O que quebra |
|---|---|---|
| 0–59 | normal: o alvo e um distrator azul | nada; é a linha de base |
| 60–89 | **oclusão** atrás de uma barra | o alvo está *ausente*: detectar aqui é falso positivo |
| 90–149 | entra um distrator **vermelho maior** | "a maior mancha" aponta errado |
| 150–239 | a luz cai até cerca de 22% | o limiar fixo de brilho deixa de enxergar |

### Ler o resultado: a média esconde onde falhou

O `hsv_ingenuo` marca 66,2%, o que soa como "funciona quase sempre". O detalhe por trecho conta outra história:

```text
    normal               100.0% mantido
    oclusao              alvo ausente; 13 falso(s) positivo(s) em 30
    distrator vermelho     0.0% mantido
    luz caindo            87.8% mantido
```

Ele não erra um pouco em todo lugar: **funciona perfeitamente até entrar uma mancha vermelha maior, e então erra sempre**. A média é um resumo; o que você precisa saber é o modo de falha.

A segunda leitura: o `hsv_adaptativo` acha o alvo em 100% dos quadros — **e inventa mais**: o falso positivo sobe de 6,7% para 10,0%. Um detector mais sensível enxerga mais, inclusive o que não existe. Onde ficar nesse par é decisão de projeto, e não de programação.

Na [Aula 8](../etapa05-aula08/index.md) o detector treinado entra **nesta** régua: o mesmo vídeo, a mesma regra, um número comparável. Quem quiser ler adiante: a [página herdada da turma presencial](../etapa05-aula09/index.md) cobre o mesmo banco de provas com mais detalhe.

## A tarefa da semana

É a tarefa publicada com a Aula 6: [o servidor da sua ação](../../tutoriais/tarefa-aula06-servidor-acao.md), com o [guia de estudo da Aula 6](../../tutoriais/estudo-aula06-servidor-acao.md) antes dela.

**O que fazer.** O servidor e o cliente da ação do seu projeto — respondendo, e cancelando.

**O que usar.** O servidor e o cliente do exemplo `ex04-acoes`, copiados para o **seu** pacote pelo bloco do passo 1.

**Como adequar ao seu projeto.** Os campos da **sua** ação; o que o seu servidor rejeita; e o que faz a sua tarefa abortar.

**Como saber que terminou.** O seu cliente cancela, e o log do seu servidor mostra `cancelamento pedido - aceitando`, guardado em `docs/evidencias/tp2/acao-servidor.txt`, com a captura de tela de servidor e cliente juntos.

Antes dela vêm o [pacote de interfaces](../../tutoriais/tarefa-aula04-interfaces.md) e o [arquivo da ação](../../tutoriais/tarefa-aula05-acoes.md). As datas estão na [página do TP2](../../recursos/tp2.md).

**Para adiantar (opcional).** Rode o banco de provas no seu ambiente, e escreva no `PROJETO.md`, numa seção "Métrica do projeto", duas linhas: qual erro dói mais no **seu** domínio — perder o alvo, ou ver o que não existe — e por quê.

## Socorro rápido

| Sintoma | O que fazer |
|---|---|
| qualquer sintoma dos três casos | a tabela [Socorro rápido da Aula 6](../etapa04-aula06/index.md#socorro-rapido) |
| apertei `Ctrl+C` no cliente, e nada aconteceu | no Windows Terminal, com texto **selecionado**, `Ctrl+C` copia em vez de interromper: clique no terminal, `Esc`, e `Ctrl+C` de novo |
| `ModuleNotFoundError: No module named 'cv2'` no banco de provas | `sudo apt install -y python3-opencv` (o OpenCV vem do apt, e não do pip) |
| `cd: .../ex05-banco-de-provas: No such file or directory` | a cópia não foi feita: confira `PB_DIR` e repita o bloco do banco de provas |
| os números do `avaliar.py` diferem dos da página em alguns décimos | é a versão do OpenCV (a página usa a do apt do Ubuntu 22.04). O que importa: na **sua** máquina, eles não mudam de uma rodada para a outra |

Travou, e nada aqui bate? **Infnet.Online**, com três coisas: o comando exato, a saída completa e o passo em que você está.

## Próximo encontro: Aula 8, segunda 07/12

[Página da Aula 8](../etapa05-aula08/index.md) — **A régua (que ficou desta aula), o detector treinado e o rastreamento.** Sai a segmentação por cor, entra um detector treinado, e um filtro que suaviza a trajetória; a mensagem continua a mesma. E os parâmetros no arquivo, trocados com o sistema no ar.
