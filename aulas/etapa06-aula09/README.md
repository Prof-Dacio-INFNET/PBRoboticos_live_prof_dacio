# Aula 9 — O rastreador e os parâmetros; e o TP2 que aterrissa

**Segunda, 14/12/2026 · Zoom · 1h30 · Etapa 6 · turma live · última aula antes do recesso**

[:material-file-pdf-box: Slides da Aula 9 (PDF)](apresentacao-aula09.pdf){ .md-button .md-button--primary }
[:material-book-open-variant: Página da Aula 8 (os comandos)](../etapa05-aula08/index.md){ .md-button }
[:material-clipboard-check: Tarefa: o rastreamento do seu projeto](../../tutoriais/tarefa-aula08-rastreamento-parametros.md){ .md-button }
[:material-file-document-check: TP2 — enunciado, checklist e gates](../../recursos/tp2.md){ .md-button }
[:material-code-tags: Exemplo `ex09-rastreamento`](../../exemplos/ex09-rastreamento/index.md){ .md-button }

!!! warning "A entrega do TP2 foi adiada para sexta, 18/12"
    Era 11/12. O calendário novo está na [página do TP2](../../recursos/tp2.md). O que se pede não mudou.

## Como esta página funciona

A aula **demonstra**; a tarefa **executa**. Esta aula fechou os dois blocos que não couberam na Aula 8 — o rastreador e os parâmetros —, mostrou o caminho do exemplo até o **seu** pacote, e abriu espaço para as dúvidas da entrega. Os comandos dos dois blocos, com o que tem de aparecer, estão na [página da Aula 8](../etapa05-aula08/index.md), que continua sendo a referência; aqui ficam o roteiro do que foi mostrado, os números, e o que levar para o projeto.

## Cenas dos últimos episódios

**O que a Aula 8 deixou.** A **régua**: taxa de alvo mantido e falso positivo, medidos sobre o mesmo vídeo. Três detectores por cor (66,2%, 94,8% e 100,0%), e a média que esconde onde cada um falha. Um **detector treinado** (YOLOv4-tiny) rodando pelo OpenCV que já está instalado. Na régua, ele manteve o alvo em **32,9%** dos quadros — e não inventou nenhum (0,0% de falso positivo). E a pergunta que ficou: qual das 80 classes do modelo é o **seu** objeto?

**As peças antigas que voltam hoje.**

| Peça | De onde vem | Onde entra hoje |
|---|---|---|
| O detector treinado, e o número dele na régua | Aula 8 | é o ponto de partida: o rastreador é medido contra ele |
| O banco de provas `ex05-banco-de-provas` | Aulas 7 e 8 | a mesma régua, agora para o rastreador |
| A mensagem de detecção (`Deteccao`, `Deteccoes`) | Aulas 4 e 5 | é o que o nó de rastreamento publica |
| O servidor da ação `VarrerCena` | Aulas 5 e 6 | funciona com o detector novo, sem mudar uma linha |
| O seu pacote de interfaces, e o pacote dos seus nós | tarefas das Aulas 4 a 6 | é para onde o exemplo é copiado |

## A ideia em uma frase

O detector vê **um quadro**; o rastreador **lembra** — e tudo o que é número sai do código e vai para um arquivo.

## O que você sai sabendo hoje, e o que isso vale no seu projeto

| Você sai sabendo | No seu projeto, isso vale |
|---|---|
| o que um rastreador faz além de detectar: prever, associar, sustentar | o "filtro para suavizar a trajetória", com a trilha e a caixa |
| ler o que o filtro compra e o que ele cobra | a justificativa da sua escolha, com dois pares de números |
| pôr os parâmetros num YAML, e trocar um com o nó no ar | a parametrização dinâmica do TP2, com a evidência |
| levar o exemplo para o seu pacote com um bloco de comandos | o nó de rastreamento do **seu** projeto, publicando a **sua** mensagem |
| a ordem do que falta para entregar | saber por onde começar, e o que declarar |

## Bloco 1 — O rastreador

Comandos e saídas: [Aula 8, bloco 3](../etapa05-aula08/index.md#bloco-3-o-rastreador). O que foi mostrado:

- **De onde paramos.** `python3 medir.py --video`: o detector sozinho mantém o alvo em 32,9% dos quadros, sem inventar nenhum. Ele olha um quadro por vez; quando falha, o alvo some.
- **Detectar não é rastrear.** O rastreador guarda um estado — onde o alvo está, e para onde vai. A cada quadro ele **prevê**; se chega uma detecção perto da previsão, **corrige**; se não chega, **sustenta** o alvo só com a previsão, por um tempo. O filtro é o de Kalman, com modelo de velocidade constante.
- **Na régua.** O mesmo detector, com o rastreador: o alvo mantido vai de 32,9% para **65,2%** — e o falso positivo, de 0,0% para **16,7%**. Em 87 dos 240 quadros o detector não viu nada, e o filtro sustentou o alvo; durante a oclusão, ele continuou dizendo que o alvo estava lá.
- **Não existe almoço grátis.** Sustentar por mais tempo (`--max-perdidos 15`) leva o alvo mantido a 71,4% e o falso positivo a 50,0%. Quantos quadros sustentar é decisão de projeto: quanto o **seu** alvo pode sumir?

| | taxa de alvo mantido | falso positivo |
|---|---|---|
| detector treinado, sozinho | 32,9% | 0,0% |
| com o rastreador (`max_perdidos=5`) | 65,2% | 16,7% |
| com o rastreador (`max_perdidos=15`) | 71,4% | 50,0% |

## Bloco 2 — Tudo isso, no grafo

Comandos e saídas: [Aula 8, bloco 4](../etapa05-aula08/index.md#bloco-4-tudo-isso-no-grafo). O que foi mostrado:

- **O arquivo.** Tudo o que era número virou uma linha de YAML: o limiar de confiança, a frequência, o modelo, quantos quadros sustentar — e duas classes, a do modelo (`person`) e a publicada (`pessoa`), que é o rótulo do seu domínio.
- **No ar.** O nó `rastreador` publica em `/vision/deteccoes` a mesma mensagem das Aulas 4 e 5; a confiança agora é a do modelo.
- **A troca ao vivo.** `ros2 param set /rastreador limiar_confianca 0.99`, e as detecções somem; `2.0`, e o nó **recusa**, dizendo por quê; `frequencia_hz 10.0`, e a taxa do tópico dobra. É isso que o TP2 chama de alteração dinâmica em tempo de execução — e a evidência são essas linhas, gravadas num arquivo.
- **O contrato fica.** O servidor da ação da Aula 6 conta pessoas com o detector novo, sem mudar uma linha: foi para isso que a mensagem veio antes do detector.

## Bloco 3 — Do exemplo para o seu projeto

Tudo o que a aula mostra roda no pacote do exemplo. A entrega é no **seu** pacote, e o caminho é a [tarefa da Aula 8](../../tutoriais/tarefa-aula08-rastreamento-parametros.md), em sete passos — os cinco primeiros levam cerca de uma hora e meia:

1. Um bloco copia o detector, o rastreador e o YAML para o seu pacote, e baixa o modelo. Você informa dois nomes: o pacote dos seus nós e o seu pacote de interfaces.
2. Compilar, e ver o nó no ar ainda com o vídeo de teste — rodar **antes** de mudar.
3. Adaptar: a classe do modelo, o rótulo publicado, o seu vídeo.
4. Medir, sem o filtro e com o filtro. O bloco monta o `metrica-tracking.md` com os números; você escreve três trechos.
5. Trocar um parâmetro com o nó no ar, e guardar a evidência (uma troca aceita, uma recusada).
6. O URDF, pelo tutorial [URDF, TF e RViz2](../../tutoriais/urdf-tf-rviz2.md).
7. Verificação, commit e push.

**As quatro decisões que são suas:** a classe do modelo que é o seu objeto; o rótulo que o seu nó publica; o vídeo do seu objeto (dez a vinte segundos, do celular, bastam — e ele fica fora do repositório); e por quantos quadros sustentar o alvo.

**As saídas honestas, que valem como entrega:**

| A sua situação | O que fazer |
|---|---|
| o objeto não está entre as 80 classes | usar uma classe **próxima**, dita como aproximação — ou manter o seu detector por cor, medido na régua |
| não deu para gravar um vídeo do objeto | usar o vídeo de teste, com a limitação **declarada** no relatório |
| o RViz2 não abre no seu ambiente | a árvore de TF em PDF (`frames.pdf`), com a explicação |

O que se confere é a medida **feita** e a limitação **dita**.

## Bloco 4 — O que falta para entregar

**A ordem** — que é também a ordem de prioridade, para quem está atrás:

1. O **servidor da ação**, cancelando — [tarefa da Aula 6](../../tutoriais/tarefa-aula06-servidor-acao.md).
2. O **detector** sobre o seu objeto — ou o achado de que nenhuma classe serve.
3. O **rastreador**, com a trilha e os dois pares de números.
4. O **nó** publicando a sua mensagem, com os parâmetros no arquivo e uma troca ao vivo.
5. O **URDF**, e o relatório.

**A entrega.** No **Moodle**, a entrega oficial: o PDF do relatório, o ZIP do código e os links. No **GitHub**, complementar e obrigatório: `main`, a branch de entrega e a tag. As evidências em `docs/evidencias/tp2/`; o vídeo, de até cinco minutos. O roteiro está em [TP2 — o que se entrega](../../recursos/tp2.md#o-que-se-entrega).

!!! tip "Não vai dar tempo de tudo?"
    Entregue o que **funciona**, e **declare** o que não funciona — e por quê. Um relatório honesto sobre metade vale mais que um silêncio sobre o todo.

## A tarefa da semana

É a [tarefa da Aula 8](../../tutoriais/tarefa-aula08-rastreamento-parametros.md), que fecha com a entrega.

**O que fazer.** O detector e o rastreador sobre o **seu** objeto, medidos sem e com o filtro; o nó do **seu** pacote com os parâmetros num YAML e um deles trocado ao vivo; e o URDF do seu robô.

**O que usar.** O exemplo `ex09-rastreamento`, copiado para o seu pacote pelo bloco do passo 1; a régua do `ex05-banco-de-provas`; o tutorial de URDF.

**Como adequar ao seu projeto.** A classe do modelo; o rótulo publicado; o seu vídeo; e por quantos quadros sustentar o alvo.

**Como saber que terminou.** Em `docs/evidencias/tp2/`: `metrica-tracking.md` (sem nenhum `ESCREVA AQUI`), `rastreamento.png`, `rastreamento-topico.txt` e `parametros.txt` — o passo 7 da tarefa confere.

## Socorro rápido

As tabelas estão onde os comandos estão: [Socorro rápido da Aula 8](../etapa05-aula08/index.md#socorro-rapido) e [Se der errado, na tarefa](../../tutoriais/tarefa-aula08-rastreamento-parametros.md#se-der-errado).

Travou, e nada lá bate? **Infnet.Online**, com três coisas: o comando exato, a saída completa e o passo em que você está.

## Próximo encontro: Aula 10, segunda 25/01/2027

**Depois do recesso, o robô sai do lugar.** Um comando sobe o sistema inteiro, um mundo produz o dado dos sensores, e aparece o erro que não se cancela — com a leitura do TP3. A [página da Aula 10](../etapa06-aula10/index.md) já está no ar, e o [roteiro do recesso](../../tutoriais/roteiro-recesso.md) traz uma trilha de revisão e outra, opcional, para adiantar. Antes disso: a entrega do TP2, na sexta, 18/12, no Moodle. Boa entrega, e bom descanso.
