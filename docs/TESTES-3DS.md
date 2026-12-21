# Testes no 3DS: teste-local7

Build: `E:\GitHub\emerald3ds-dev\build\teste-local7.3dsx` (20/12/2026). Ela
substitui a `teste-local6`. Nada disto tem PR ainda: só depois deste teste e
da sua autorização.

Os itens seguem a ordem do jogo, a partir da ida ao 3º ginásio (MAUVILLE).
Anote numa foto o que estiver errado.

## Logo ao abrir (qualquer ponto do jogo)

- [x] **Equipe** (menu START → POKéMON): o nível de cada POKéMON aparece
      como "Nv" e não "Lv", sem cortar o número.
- [x] **Resumo** de um POKéMON: "Nv" ao lado do nome.
- [x] **Cartão de treinador clássico**: "Nº ID 08106", com espaço antes do
      número.
- [x] **Cartão de treinador do menu novo (HD)**: o "Nº ID" continua certo.
- [x] **POKéNAV → CONDIÇÃO → equipe**: "Nv" na lista.

Visto nas fotos de 21/12. Achado nelas: no gráfico de CONDIÇÃO do POKéNAV,
COOL, BEAUTY, CUTE, SMART e TOUGH ainda estão em inglês. São parte do
desenho (`graphics/pokenav/condition/graph.png`), não texto.

## Em qualquer CENTRO POKéMON

- [x] **PC → ORGANIZAR CAIXAS**: "Nv" no POKéMON selecionado, à esquerda.

## Nas batalhas a caminho de MAUVILLE (ROTA 110, treinadores, GINÁSIO)

- [x] **Quadro de cada POKéMON** na tela de cima: "Nv" com dois dígitos
      (Nv12, Nv25) cabe sem encostar na borda.
- [ ] O mesmo no **modo GBA** e no **modo HD** (se você alterna nas
      opções).
- [ ] **Tela de baixo na batalha**: os níveis da equipe com "Nv".
- [ ] **Vídeo, no modo 2D (sem o voxel)**: o começo de uma batalha
      selvagem e um POKéMON derrotado. Serve para achar a causa do quadro
      de PS que se adianta e do resto de imagem no canto direito.
- [ ] **Primeira batalha depois de abrir o jogo**: a transição ainda dá
      aquela travada? (Ainda não foi corrigida, só observar.)

## Quando acontecer

- [ ] **Evolução que quer aprender um golpe com quatro já conhecidos**
      (GROVYLE, COMBUSKEN, MARSHTOMP e outros): o SIM/NÃO de esquecer um
      golpe aparece como botões na tela de toque, e não nas duas telas.
- [ ] **Subida de nível na batalha**: a janela de atributos continua
      inteira.

## Depois do 3º ginásio

- [ ] **CENTRO DE CUIDADOS** (ROTA 117): o nível dos POKéMON deixados
      aparece como "Nv".

## Opcional

- [ ] **Beta 0.6.1 oficial** do autor: o 3DSX em português abre só com o
      pacote em português, e o 3DSX em inglês recusa o pacote em português.
