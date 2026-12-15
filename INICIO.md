---
hide:
  - navigation
---

# PB Sistemas Robóticos — INFNET · Turma Live 26T4/27T1

Material da disciplina **Projeto de Bloco: Sistemas Robóticos**, turma **GRLEDCR3C2-N2-L1** (live).
Aulas às **segundas-feiras à noite, pelo Zoom** (1h30, gravadas) · Prof. Dácio Moreira de Souza · comunicação pelo **Infnet.Online** · entregas e conceitos no **Moodle**.

<div class="pb-hero" markdown>
**Ao longo de dois trimestres você vai construir um sistema robótico seu, do zero até a demonstração.** Não são cinco trabalhos avulsos: são cinco cortes do *mesmo* projeto, que cresce de um nó publicando imagem (TP1) até um robô que percebe, mapeia, navega, manipula e aprende (TP5). Escolher bem o projeto na primeira semana é a decisão mais barata e mais valiosa do bloco.
</div>

## Comece por aqui

<div class="grid cards" markdown>

-   :material-console:{ .lg .middle } **1. Monte o ambiente — na sua máquina**

    ---

    Ubuntu 22.04 + ROS 2 Humble + Python 3.10. Nesta turma **não há laboratório**: o seu computador é o único ambiente. **Escolha uma rota:** WSL2 (padrão, Windows 10/11), Ubuntu 22.04 nativo, ou VirtualBox (quem não consegue WSL2). Mac com chip Apple: rota *best-effort* (UTM arm64) — avise no formulário. Os tutoriais validam cada pré-requisito antes de instalar.

    [:octicons-arrow-right-24: Setup ROS 2 Humble no WSL2](tutoriais/setup-ros2-humble-wsl2.md)

    [:octicons-arrow-right-24: Rota alternativa: VirtualBox](tutoriais/setup-ros2-humble-virtualbox.md)

-   :material-github:{ .lg .middle } **2. Receba e prepare o seu repositório**

    ---

    Preencha o **formulário de cadastro** com o seu usuário do GitHub; o professor cria o seu `pb-live-<usuario>` e te convida. **Aceite o convite por e-mail**, clone **dentro do Linux** (na home do Ubuntu — nunca numa pasta do Windows) e rode `init-branches.sh`. O repositório é parte da entrega, não um anexo dela.

    [:octicons-arrow-right-24: Manual do aluno: GitHub e entregas](tutoriais/manual-do-aluno-github.md)

-   :material-lightbulb-on:{ .lg .middle } **3. Escolha o seu projeto**

    ---

    Sete famílias no catálogo, dezenas de derivações possíveis. Escolha o domínio que te interessa — o esqueleto técnico é o mesmo. **Projetos com montagem em hardware são bem-vindos e recomendados** — leia antes *simulação × hardware real*: as mesmas reflexões valem para esta turma.

    [:octicons-arrow-right-24: Catálogo de projetos](recursos/catalogo-projetos.md)

    [:octicons-arrow-right-24: Simulação × hardware real](recursos/simulado-vs-hardware.md)

-   :material-flag-checkered:{ .lg .middle } **4. Consulte os gates**

    ---

    Cada TP tem pontos de verificação que se conferem com um comando. Eles são **referência para você se localizar**, e não prazos rígidos: o único prazo formal de cada TP é a entrega no Moodle. Copie a lista para o seu `PROJETO.md` e marque o que já tem evidência.

    [:octicons-arrow-right-24: Gates de cada TP](recursos/gates-tps.md)

</div>

!!! warning "Os exemplos mudaram de nome em 30/11"
    As pastas e os pacotes dos exemplos deixaram de usar o número da aula da turma presencial (`aula07_acoes` agora é `ex04_acoes`; `aula09-metrica` é `ex05-banco-de-provas`). O site inteiro já está com os nomes novos. **Se você já tinha copiado ou compilado algum exemplo**, veja [a tabela de nomes e o que fazer](recursos/nomes-dos-exemplos.md): é um bloco de comandos, e nada do que você fez se perde.

## Aula mais recente

**Aula 9 — segunda, 14/12/2026 — O rastreador e os parâmetros; e o TP2 que aterrissa** <span class="pb-tag ok">dada</span>

A última aula antes do recesso. Fechou os dois blocos que não couberam na Aula 8: o **rastreador** (o filtro que sustenta o alvo quando o detector falha — e o que ele cobra por isso) e os **parâmetros no arquivo**, trocados com o nó no ar. Depois, o caminho do exemplo até o **seu** pacote, o que falta para entregar, e as dúvidas da turma.

[Conteúdo e slides da Aula 9](aulas/etapa06-aula09/index.md){ .md-button .md-button--primary }
[Tarefa (a da Aula 8)](tutoriais/tarefa-aula08-rastreamento-parametros.md){ .md-button }
[TP2 — enunciado, checklist e gates](recursos/tp2.md){ .md-button }

!!! warning "TP2: a entrega foi adiada para sexta, 18/12, no Moodle"
    Era 11/12. A página [TP2 — enunciado, checklist e gates](recursos/tp2.md) está com o calendário novo. **Não vai dar tempo de tudo?** Entregue o que funciona, e declare o que não funciona — e por quê.

## Recesso: de 21/12 a 24/01

**[Roteiro do recesso](tutoriais/roteiro-recesso.md) — revisar o que foi, e adiantar o que vem.** <span class="pb-tag next">opcional</span>

Nada nele é cobrado. São duas trilhas independentes: **revisar** (quatro sessões curtas, com perguntas e respostas, sobre tudo o que foi dado até aqui) e **adiantar** (três sessões que mostram o começo do TP3: um comando que sobe o sistema inteiro, um mundo que produz o dado dos sensores, e a árvore de TF). Quem fizer chega em 25/01 com metade do caminho andada; quem preferir descansar, descanse.

[Roteiro do recesso](tutoriais/roteiro-recesso.md){ .md-button .md-button--primary }
[Aula 10 (25/01), já publicada](aulas/etapa06-aula10/index.md){ .md-button }
[Tarefa da Aula 10](tutoriais/tarefa-aula10-bringup-mundo-tf.md){ .md-button }

!!! note "Na volta: Aula 10, segunda 25/01/2027"
    O robô sai do lugar: um comando sobe tudo, o mundo, a árvore de TF e a deriva — com a leitura do TP3, cuja entrega é na sexta, 12/02/2027.

!!! note "O TP2 ficou com alguma parte declarada?"
    O TP3 é construído em cima do TP2. A ordem para fechar o que faltou: [tarefa da Aula 6](tutoriais/tarefa-aula06-servidor-acao.md) (o servidor da ação) → [tarefa da Aula 8](tutoriais/tarefa-aula08-rastreamento-parametros.md) (detector, rastreador e parâmetros) → [URDF, TF e RViz2](tutoriais/urdf-tf-rviz2.md).

!!! warning "TP1: entregou, ou não entregou?"
    A devolutiva do TP1 sai pelo Moodle. Quem não entregou, ou entregou pela metade, escreve no **Infnet.Online** com o que existe: o TP2 é construído em cima do TP1, e o caminho se combina por lá.

## Calendário de entregas

Todas as entregas são no **Moodle**, na sexta-feira indicada, com o repositório atualizado e a tag correspondente empurrada.

| Entrega | Data | Tema |
|---|---|---|
| **TP1** | sexta, 13/11/2026 | ambiente, comunicação básica e pipeline inicial de visão |
| **TP2** | sexta, 18/12/2026 (adiada de 11/12) | interfaces próprias, ações e parametrização |
| **TP3** | sexta, 12/02/2027 | integração, mapeamento (SLAM) e percepção avançada |
| **TP4** | sexta, 12/03/2027 | navegação autônoma, registro e percepção veicular |
| **TP5** | sexta, 19/03/2027 | manipulação, aprendizado e validação |
| **Entrega final** | sexta, 26/03/2027 ⚠️ | sistema integrado, vídeo e relatório |
| Apresentações | segundas, 29/03 e 05/04/2027 | banca e arguição (remotas) |

Prazo que cai em feriado passa para **meio-dia do dia seguinte** — regra da disciplina. ⚠️ 26/03/2027 é Sexta-feira Santa: a regra aplicada à entrega final será confirmada no enunciado.

## Como as entregas funcionam

A entrega **oficial e formal** de todo TP é no **Moodle**: ZIP dos códigos, PDF do relatório e os links. É o que gera registro acadêmico, e sem ela não há nota.

O **GitHub é complementar e obrigatório**, e também é critério de avaliação. O repositório é onde o processo fica visível: histórico de commits, branches `dev` → `main` → `entrega-tpN`, a tag `tpN` que congela o código corrigido, e as evidências commitadas. Um TP entregue só no Moodle, com repositório vazio ou com um único commit "projeto final", perde pontos — porque a disciplina avalia como você chegou lá, não apenas onde chegou.

Arquivos grandes (vídeos, datasets, bags, pesos de modelo) **não** vão para o Git. Publique em link acessível — YouTube **público ou não-listado**, nunca privado — e coloque o link no relatório e no README. A regra é dura de propósito: **se o avaliador não consegue abrir, não existe**. Teste cada link em uma janela anônima antes de entregar.

## Onde encontrar cada coisa

O material está organizado por uso, não por data. Em **[Aulas](aulas/index.md)** ficam o roteiro e os slides de cada encontro — e o calendário completo da turma. Em **[Tutoriais](tutoriais/index.md)** ficam os guias que você segue passo a passo, de setup a tarefa da semana. Em **[Projeto](recursos/index.md)** ficam as decisões estruturais: catálogo, derivações, simulação × hardware e os gates. Em **[Exemplos](exemplos/index.md)** ficam os pacotes ROS 2 prontos para rodar e adaptar (licença MIT — pode copiar). E em **[Consulta rápida](cheatsheets/index.md)** ficam as referências de comando para o dia a dia.

!!! info "Este material nasceu da turma presencial 2026.2"
    As páginas marcadas como *herdadas* ainda trazem datas e referências daquela turma; cada uma é adaptada antes da aula correspondente. O conteúdo técnico vale desde já.

!!! tip "Este site é atualizado a cada aula"
    Se preferir trabalhar offline, clone o repositório e rode `git pull` toda semana:
    ```bash
    gh repo clone Prof-Dacio-INFNET/PBRoboticos_live_prof_dacio
    ```
    Espelho e arquivos grandes: [daciosouza.com.br/PB_sistRoboticos_live](https://daciosouza.com.br/PB_sistRoboticos_live/).

## Uso de IA

Ferramentas de IA são **permitidas e incentivadas** — com declaração. O que se avalia é o seu entendimento, e a arguição final vai testar exatamente isso: você precisa saber explicar cada linha que entregou. As regras estão em [orientação sobre uso de IA](tutoriais/orientacao-uso-ia.md).

---

© 2026 Dácio Moreira de Souza. Material didático sob **CC BY-NC-ND 4.0**; códigos em `exemplos/` sob **MIT** e livremente reutilizáveis nos projetos, mantendo o aviso de copyright. Detalhes em [licença](licenca.md).
