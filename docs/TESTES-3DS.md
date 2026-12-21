# Testes no 3DS: teste-local7

Build: `E:\GitHub\emerald3ds-dev\build\teste-local7.3dsx` (20/12/2026). Ela
substitui a `teste-local6`. Nada disto tem PR ainda: só depois deste teste e
da sua autorização.

Os itens seguem a ordem do jogo, a partir da ida ao 3º ginásio (MAUVILLE).
Anote numa foto o que estiver errado.

## Na próxima build (ainda não compilada)

- [ ] **BOLSA → MTs E MOs → usar uma MT** (menu HD): "Ela tem o golpe…"
      sozinho na caixa; depois do toque, "Ensinar … a um POKéMON?" inteiro,
      com SIM/NÃO.
- [ ] **BOLSA → FRUTAS → ver a etiqueta**: PICANTE, SECO, DOCE, AMARGO e
      AZEDO, cada um dentro do seu círculo.
- [ ] **POKéNAV → CONDIÇÃO → equipe**: ESTILO, BELEZA, FOFURA, ESPERTEZA e
      FORÇA em volta do gráfico.
- [ ] **Misturador de FRUTAS** (salões de concurso): JÁ! depois de 3, 2, 1.
- [ ] **Estojo de POKéBLOCK**: PICANTE inteiro na lista de sabores e MACIEZ
      ao lado do número.
- [ ] **Usar um POKéBLOCK** (quando tiver um): o mesmo gráfico, a aba
      CONDIÇÃO e SUBIU em cada condição que aumentar.
- [ ] **SALÃO DE JOGOS de MAUVILLE → roleta**: FICHAS no lugar de CREDIT.
- [ ] **Dar apelido a um POKéMON** (tela clássica): ABC, abc e 123!? no
      botão de SELECT, e VOLTAR no botão B.
- [ ] **FALA FÁCIL** (perfil, entrevista ou carta): MODO A-Z, MODO GRUPO,
      APAGAR e VOLTAR.
- [ ] **Concurso, na apresentação** (quando liberar): a categoria, APELO,
      ATRAP., APLAUSOS e PRÓX. VEZ.
- [ ] **PASSE DA FRONTEIRA** (pós-jogo): o título, VOLTAR e FRONTEIRA DE
      BATALHA no mapa; na CÚPULA, VOLTAR e SAIR na tabela do torneio.
- [ ] **Bate-papo da SALA UNIÃO** (precisa de dois consoles): VOLTAR,
      TROCAR, ENVIAR e REGISTRO.
- [ ] **OPÇÕES → MUNDO → AJUDAS**: ligar EFICÁCIA e MUDANÇAS ATRIB. (vêm
      desligadas); o **?** de cada uma explica o que faz.
- [ ] **EFICÁCIA, em batalha → LUTAR**: ×2, ×4, ×1/2, ×1/4, ×0 ou ×1 no
      canto de cada golpe de dano, contra uma espécie já capturada; nada
      contra uma que você nunca capturou. Em batalha dupla, também na
      escolha do alvo.
- [ ] **MUDANÇAS ATRIB., em batalha**: depois de um golpe que mude
      atributos, o atributo e o número no menu (os do inimigo em cima, os do
      seu POKéMON no meio); some quando ele é trocado.
- [ ] **OPÇÕES → MUNDO → CAMPO → NOMES DOS NPCS** (vem desligada): ligar e
      falar com a MAMÃE, o PROF. BIRCH ou WALLY: o nome em uma etiqueta
      acima da caixa, à esquerda, e não no começo da fala.
- [ ] **NOMES DOS NPCS, os casos**: a etiqueta muda quando outro personagem
      fala, some com a caixa e não aparece em quem não tem nome nem em
      "… recebeu…". Olhar também com SIM/NÃO aberto e no modo HD.
- [ ] **OPÇÕES → MUNDO → GOLPES → RELEMBRAR GOLPES** (vem desligada):
      ligar e abrir o menu de um POKéMON que já esqueceu algum golpe:
      RELEMBRAR antes de VOLTAR, na interface HD e no menu clássico.
- [ ] **RELEMBRAR, a tela**: escolher um golpe, trocar por outro e conferir
      no RESUMO; na HD, o jogo volta ao mapa, com a tela de cima normal; no
      menu clássico, volta para a equipe. Repetir desistindo com B.
- [ ] **ESQUECER MOS** (mesma aba, vem desligada): trocar um golpe de MO por
      outro, com uma MT e ao subir de nível; desligada, o jogo recusa.
- [ ] **Versão 0.6.1** nas opções.

## Logo ao abrir (qualquer ponto do jogo)

- [x] **Equipe** (menu START → POKéMON): o nível de cada POKéMON aparece
      como "Nv" e não "Lv", sem cortar o número.
- [x] **Resumo** de um POKéMON: "Nv" ao lado do nome.
- [x] **Cartão de treinador clássico**: "Nº ID 08106", com espaço antes do
      número.
- [x] **Cartão de treinador do menu novo (HD)**: o "Nº ID" continua certo.
- [x] **POKéNAV → CONDIÇÃO → equipe**: "Nv" na lista.

Visto nas fotos de 21/12. Achado nelas: no gráfico de CONDIÇÃO do POKéNAV,
COOL, BEAUTY, CUTE, SMART e TOUGH em inglês (parte do desenho, não texto).
Já redesenhado para a próxima build.

## Em qualquer CENTRO POKéMON

- [x] **PC → ORGANIZAR CAIXAS**: "Nv" no POKéMON selecionado, à esquerda.

## Nas batalhas a caminho de MAUVILLE (ROTA 110, treinadores, GINÁSIO)

- [x] **Quadro de cada POKéMON** na tela de cima: "Nv" com dois dígitos
      (Nv12, Nv25) cabe sem encostar na borda.
- [ ] O mesmo no **modo GBA** e no **modo HD** (se você alterna nas
      opções).
- [x] **Tela de baixo na batalha**: os níveis da equipe com "NV", como o
      "LV" do menu HD em inglês.
- [ ] **Vídeo, no modo 2D (sem o voxel)**: o começo de uma batalha
      selvagem e um POKéMON derrotado. Serve para achar a causa do quadro
      de PS que se adianta e do resto de imagem no canto direito.
- [ ] **Primeira batalha depois de abrir o jogo**: a transição ainda dá
      aquela travada? (Ainda não foi corrigida, só observar.)

## Quando acontecer

- [ ] **Evolução que quer aprender um golpe com quatro já conhecidos**
      (GROVYLE, COMBUSKEN, MARSHTOMP e outros): o SIM/NÃO de esquecer um
      golpe aparece como botões na tela de toque, e não nas duas telas.
- [x] **Subida de nível na batalha**: a janela de atributos continua
      inteira.

## Depois do 3º ginásio

- [ ] **CENTRO DE CUIDADOS** (ROTA 117): o nível dos POKéMON deixados
      aparece como "Nv".

## Opcional

- [ ] **Beta 0.6.1 oficial** do autor: o 3DSX em português abre só com o
      pacote em português, e o 3DSX em inglês recusa o pacote em português.
