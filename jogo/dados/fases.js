/* Fases do Torneio das Lendas. Uma ficha por monstro do bestiário (ele é o chefe no fim).
   Coordenadas em pixels de jogo (tela virtual de 960×540; o chão fica em y = 460).
   O comportamento de cada chefe fica no motor (CHEFES em jogo.js); aqui ficam só os números. */

/* Tipos de inimigo comuns. mov: 'patrulha' (anda de um lado a outro entre x1 e x2) ou
   'voo' (flutua em volta do ponto x, y). resist: multiplicador de dano por elemento (0 = imune).
   luz: raio da luz que o inimigo espalha no escuro; corLuz: cor dela em 'R,G,B'. */
window.INIMIGOS = {
  brasa: { nome: 'Brasa', mov: 'patrulha', w: 26, h: 26, dano: 8, xp: 10, sprite: 'inimigos/brasa', luz: 90, corLuz: '255,140,50',
    resist: { agua: 1.5, fogo: 0, terra: 1, ar: 1, espada: 1 } },
  vagalume: { nome: 'Vaga-lume de fogo', mov: 'voo', w: 22, h: 22, dano: 6, xp: 15, sprite: 'inimigos/vagalume', luz: 80, corLuz: '255,200,90',
    resist: { agua: 1.5, fogo: 0, terra: 1, ar: 1.2, espada: 1 } },
  // pasto (fase da Vaca): besouro que anda pelo chão e pombo bravo que voa em volta (desenhados pelo
  // jogo até chegar a arte do PixelLab em inimigos/besouro e inimigos/pombo)
  // besouro grande (2026-11-20, "paz e amor"): não ataca; encostar deixa o herói com 1 de vida; bater nele
  // provoca uma investida (1 de vida) e bater de novo, uma investida mortal. Mais alto que o pulo.
  // Um trecho de mato alto no caminho de cada besouro (moita: [x, largura]): escondido, ele passa na frente.
  besouro: { nome: 'Besouro-chifrudo', mov: 'patrulha', paz: true, w: 130, h: 140, dano: 0, xp: 0, sprite: 'inimigos/besouro', luz: 0,
    resist: { agua: 1, fogo: 1.2, terra: 0.8, ar: 1, espada: 1 } },
  // pombo (2026-11-20): mesma regra do besouro (não ataca; encostar = 1 de vida; bater = investida)
  pombo: { nome: 'Pombo bravo', mov: 'voo', paz: true, w: 26, h: 22, dano: 0, xp: 0, sprite: 'inimigos/pombo', luz: 0,
    resist: { agua: 1, fogo: 1, terra: 1, ar: 1.3, espada: 1 } },
  // guardião de sala secreta: parece um baú; acorda quando o herói chega perto e pula atrás dele.
  // Vencido, solta o prêmio da sala (sala.guardiao.premio). Cada sala pode ter um guardião diferente.
  // sonho do Fobétor (2026-11-28): mão de sombra que mora embaixo do chão (só a mancha escura aparece); surge quando
  // o herói chega perto, agarra para a frente e afunda de novo. Só dá para bater nela enquanto está para fora.
  mao: { nome: 'Mão de sombra', mov: 'mao', w: 44, h: 96, dano: 10, xp: 18, sprite: 'inimigos/mao_sombra', luz: 50, corLuz: '140,100,230',
    resist: { agua: 1, fogo: 1.3, terra: 1, ar: 1, espada: 1 } },
  // floresta do arqueiro (2026-12-02): bandido do bando do Robin Hood, com estilingue (para e atira uma pedra em arco
  // quando vê o herói; pedra = dano da pedrada), e corvo que voa em volta. Desenhados pelo jogo até chegar a arte.
  bandido: { nome: 'Bandido do bando', mov: 'atirador', w: 28, h: 50, dano: 8, pedra: 6, xp: 16, sprite: 'inimigos/bandido', luz: 0,
    resist: { agua: 1, fogo: 1.2, terra: 1, ar: 1, espada: 1 } },
  corvo: { nome: 'Corvo', mov: 'voo', w: 30, h: 20, dano: 6, xp: 12, sprite: 'inimigos/corvo', luz: 0,
    resist: { agua: 1, fogo: 1, terra: 1, ar: 1.3, espada: 1 } },
  // (2026-12-12) guardião da sala secreta da floresta do arqueiro: dorme no canto, acorda, raspa o chão e dispara
  // em linha reta; batendo na parede fica tonto (apanha 60% a mais). Só machuca correndo. Arte do Gemini (seção 4.23).
  javali: { nome: 'Javali do bosque', mov: 'javali', w: 92, h: 56, dano: 12, xp: 90, sprite: 'inimigos/javali', luz: 0,
    resist: { agua: 1, fogo: 1, terra: 1, ar: 1, espada: 1 } },
  // (2026-12-12) a chegada ao mundo espiritual (fase da Mula): lobo da névoa (anda de um lado para o outro, rápido;
  // arte do Gemini) e fogo-fátuo (luz azul que voa em volta; desenhado pelo jogo)
  lobo: { nome: 'Lobo da névoa', mov: 'patrulha', w: 50, h: 40, dano: 9, xp: 14, sprite: 'inimigos/lobo', luz: 0,
    resist: { agua: 1, fogo: 1.2, terra: 1, ar: 1, espada: 1 } },
  fatuo: { nome: 'Fogo-fátuo', mov: 'voo', w: 22, h: 22, dano: 7, xp: 10, luz: 80, corLuz: '120,200,255',
    resist: { agua: 1.3, fogo: .5, terra: 1, ar: 1, espada: 1 } },
  // (2026-12-12) guardião da sala secreta da chegada (fase da Mula): pula numa perna só e vira redemoinho
  saci: { nome: 'Saci', mov: 'saci', w: 34, h: 62, dano: 9, xp: 90, sprite: 'inimigos/saci', luz: 0,
    resist: { agua: 1, fogo: 1, terra: 1, ar: .5, espada: 1 } },
  // (2026-12-12) o lago da Nessie: caranguejo (anda de lado na margem) e gaivota (voa em volta); arte do Gemini
  caranguejo: { nome: 'Caranguejo', mov: 'patrulha', w: 44, h: 30, dano: 8, xp: 14, sprite: 'inimigos/caranguejo', luz: 0,
    resist: { agua: .6, fogo: 1.2, terra: 1, ar: 1, espada: 1 } },
  gaivota: { nome: 'Gaivota', mov: 'voo', w: 30, h: 22, dano: 6, xp: 12, sprite: 'inimigos/gaivota', luz: 0,
    resist: { agua: 1, fogo: 1, terra: 1, ar: 1.3, espada: 1 } },
  // (2026-12-12) a clareira do grifo: águia (voa em volta; arte do Gemini)
  aguia: { nome: 'Águia', mov: 'voo', w: 34, h: 24, dano: 8, xp: 14, sprite: 'inimigos/aguia', luz: 0,
    resist: { agua: 1, fogo: 1, terra: 1, ar: .7, espada: 1 } },
  // (2026-12-12) guardiões das salas do lago e da clareira: o Kelpie dispara como o javali; a Fada pula e vira
  // redemoinho de folhas e brilhos, como o Saci (arte do Gemini, seção 4.28)
  kelpie: { nome: 'Kelpie', mov: 'javali', grito: 'Um kelpie!', w: 96, h: 60, dano: 13, xp: 100, sprite: 'inimigos/kelpie', luz: 0,
    resist: { agua: .4, fogo: 1, terra: 1.3, ar: 1, espada: 1 } },
  fada: { nome: 'Fada do bosque', mov: 'saci', grito: 'Hihihi!', giro: 'Redemoinho de folhas!', corGiro: ['rgba(190,255,170,.6)', 'rgba(255,240,150,.9)'],
    w: 30, h: 54, dano: 9, xp: 100, sprite: 'inimigos/fada', luz: 40, corLuz: '220,255,180',
    resist: { agua: 1, fogo: 1.2, terra: 1, ar: .5, espada: 1 } },
  mimico: { nome: 'Mímico', mov: 'mimico', w: 46, h: 40, dano: 9, xp: 70, luz: 0,
    resist: { agua: 1, fogo: 1, terra: 1, ar: 1, espada: 1 } },
};

/* Armas (o espaço de ataque do herói; regra do caderno, p. 34: no máximo 2 itens e um deles de
   ataque). alcance = comprimento do golpe à frente do herói; recarga em segundos; bonus = dano a mais. */
window.ARMAS = {
  espada: { nome: 'Espada', alcance: 54, altura: 'corpo', recarga: .34, bonus: 0 },
  lanca: { nome: 'Lança', alcance: 96, altura: 'fina', recarga: .42, bonus: 2,
    texto: 'Lança! Golpe bem mais longo que a espada' },
};

window.FASES = {
  boitata: {
    // escuridão do estilo Lanterna: 0 = sem escuro, 1 = breu (só se vê onde há luz)
    escuridao: 0.78,
    // (2026-11-28, Erick) chão pintado como o do pasto: imagens prado e prado_vala em fundos/boitata
    // (Gemini, prompts na seção 4.15). pradoPes: px da imagem acima dos pés; pv: o buraco na prado_vala.
    chaoPintado: true, pradoPes: 64, pradoFundo: '#140c10',
    pv: { centro: 530, abre: 120, meio: 110, fade: 220, subida: 0 },
    // texto do pergaminho da placa antes do chefe: quem é, sem dica de como derrotar
    placa: {
      titulo: 'Boitatá',
      subtitulo: 'A guardiã da floresta',
      texto: 'Uma cobra de fogo flamejante que mora na parte mais densa da floresta. Nasceu de um grande incêndio que tomou sua vida: a floresta aprisionou sua alma em um corpo em chamas e a fez sua guardiã. Desde então, nenhum lenhador sai daqui.',
    },
    luaNoCeu: [0.52, 0.38],   // onde está a lua na imagem do céu (fração da largura e da altura)
    id: 'boitata',
    nome: 'A floresta do Boitatá',
    imagemTitulo: '../web/locais/03-a-chegada-ao-mundo-espiritual.jpg',
    descricao: '"Uma cobra de fogo flamejante que mora na parte mais densa da floresta. Ela começou a ser desse jeito após um grande incêndio florestal que tomou sua vida. A floresta aprisionou sua alma em um corpo incendiado e a tornou guardiã da mesma, desde então ela protege a região de lenhadores."',
    fonte: 'do bestiário da Milena',

    // cenário desenhado (usado quando não há imagens de fundo em sprites/fundos/boitata)
    cores: { ceu: ['#160c22', '#4a1f1f', '#8a3a18', '#2a120c'], lua: 'rgba(255,205,160,.55)', morros: '#2a1520',
      arvoreLonge: '#24121a', arvorePerto: '#170c0c', chao: '#1b120e', chaoTopo: '#5a4034', brasas: true },
    fundo: 'fundos/boitata',

    // 10 telas de 960 px (decisão do Erick, 2026-11-14): 9 de exploração + a arena do chefe
    fim: 9600,
    solidos: [
      { x: -300, y: 460, w: 1200, h: 140 },
      { x: 1000, y: 460, w: 700, h: 140 },
      { x: 1800, y: 460, w: 800, h: 140 },
      { x: 2700, y: 460, w: 1200, h: 140 },
      { x: 4030, y: 460, w: 670, h: 140 },
      { x: 4840, y: 460, w: 660, h: 140 },
      { x: 5640, y: 460, w: 920, h: 140 },
      { x: 6690, y: 460, w: 610, h: 140 },
      { x: 7440, y: 460, w: 2260, h: 140 },
    ],
    plataformas: [
      { x: 420, y: 362, w: 160 }, { x: 650, y: 292, w: 140 },
      { x: 1200, y: 352, w: 150 }, { x: 1420, y: 282, w: 150 },
      { x: 1600, y: 185, w: 130 },   // galho alto da árvore do baú: só se alcança pulando do galho de 282
      { x: 2000, y: 362, w: 140 }, { x: 2250, y: 300, w: 160 },
      { x: 2900, y: 362, w: 160 }, { x: 3120, y: 300, w: 140 },
      { x: 3500, y: 362, w: 150 }, { x: 3720, y: 292, w: 140 },
      { x: 4300, y: 352, w: 150 }, { x: 4520, y: 270, w: 140 },
      { x: 5000, y: 362, w: 140 },
      { x: 5900, y: 352, w: 150 }, { x: 6120, y: 282, w: 150 },
      { x: 6900, y: 362, w: 140 }, { x: 7100, y: 292, w: 160 },
      { x: 7700, y: 352, w: 150 }, { x: 7950, y: 290, w: 140 },
    ],
    // baús escondidos: x = centro do baú, y = topo do chão/galho onde ele fica.
    // xp e cura são o prêmio; texto aparece ao abrir.
    baus: [
      { x: 1660, y: 185, xp: 40, cura: true, texto: 'Baú escondido! +40 XP e vida cheia' },
    ],
    // sala secreta (teste de 2026-11-14): embaixo de um dos buracos há uma sala com um baú; nada
    // indica isso lá em cima. Quem cai nesse buraco desce para a sala (a câmera acompanha) e sai
    // pulando no cogumelo-mola. x0..x1 = largura da sala (uma tela); chao = y do piso da sala.
    sala: { x0: 5090, x1: 6050, chao: 1020, mola: 5570,
      guardiao: { tipo: 'mimico', x: 5210, vida: 70, premio: 'lanca' } },
    perigos: [ // chão em chamas (longe dos troncos e raízes das árvores, dos buracos e dos altares)
      { x: 1080, w: 90 }, { x: 2400, w: 100 }, { x: 2760, w: 80 },
      { x: 3400, w: 90 }, { x: 4080, w: 90 }, { x: 5300, w: 90 },
      { x: 6300, w: 100 }, { x: 6740, w: 80 }, { x: 7500, w: 100 },
    ],
    // 3 altares por fase (padrão para todas as fases, decisão do Erick, 2026-11-14): o do começo,
    // um no meio e um antes do chefe. O herói volta ao último altar aceso.
    controles: [80, 4250, 8300],
    inimigos: [
      { tipo: 'brasa', x: 600, x1: 500, x2: 860, vel: 60, vida: 15 },
      { tipo: 'brasa', x: 1250, x1: 1050, x2: 1650, vel: 70, vida: 15 },
      { tipo: 'brasa', x: 2100, x1: 1850, x2: 2550, vel: 80, vida: 20 },
      { tipo: 'brasa', x: 2850, x1: 2750, x2: 3350, vel: 85, vida: 20 },
      { tipo: 'brasa', x: 3450, x1: 3300, x2: 3850, vel: 85, vida: 20 },
      { tipo: 'brasa', x: 4450, x1: 4100, x2: 4650, vel: 90, vida: 22 },
      { tipo: 'brasa', x: 5200, x1: 4900, x2: 5450, vel: 90, vida: 22 },
      { tipo: 'brasa', x: 6200, x1: 5700, x2: 6500, vel: 95, vida: 25 },
      { tipo: 'brasa', x: 7700, x1: 7500, x2: 8200, vel: 100, vida: 25 },
      { tipo: 'vagalume', x: 1500, y: 240, vida: 10, t: 0 },
      { tipo: 'vagalume', x: 2300, y: 220, vida: 12, t: 2 },
      { tipo: 'vagalume', x: 3200, y: 230, vida: 12, t: 4 },
      { tipo: 'vagalume', x: 3950, y: 230, vida: 12, t: 1 },
      { tipo: 'vagalume', x: 5000, y: 220, vida: 14, t: 3 },
      { tipo: 'vagalume', x: 6620, y: 240, vida: 14, t: 5 },
      { tipo: 'vagalume', x: 7350, y: 230, vida: 14, t: 2 },
      { tipo: 'vagalume', x: 8100, y: 220, vida: 15, t: 4 },
    ],

    arena: { x0: 8640, x1: 9600 },
    gatilhoChefe: 8780,
    chefe: {
      tipo: 'boitata',   // versão 6: esqueleto do laboratório; 'boitata_v5' = rolo antigo; 'boitata_terra' = a cobra que entra e sai da terra
      nome: 'BOITATÁ',
      vida: 150,
      rotuloVida: 'fogo',
      sprite: 'chefes/boitata',
      // (só a versão 5) de onde saem o pescoço [x, y, raio] e o rabo [x, y] na imagem do rolo antigo
      ancoras: { pescoco: [.191, 0, .153], rabo: [.017, .723] },
      // versão 6: o texto de "Copiar poses" do laboratório (jogo/laboratorio/cobra.html), das poses do
      // Erick (2026-11-14). Para trocar, cole aqui o texto novo (sem "versao"). Posições em px de tela,
      // relativas a onde nascem o pescoço e o rabo no rolo; ossos do mais perto da ponta para a base.
      esqueleto: {"ossos":{"pescoco":3,"rabo":3},"corpo":{"pescoco":42,"rabo":38,"voltas":3,"tamanho":1,"grossura":1},"ajustes":{"f":0.3,"z":0.05,"r":-1.2,"ondulacao":24,"dobra":10},"poses":{"descanso":{"cab":[-221,-204],"rabo":[-132,-97],"op":[[-154,-239],[-87,-242],[51,-45],null,null],"or":[[-226,5],[-129,17],[-31,-41]]},"cospe":{"cab":[-287,-191],"rabo":[-90,-191],"op":[[-91,-208],[-22,-215],[10,-81],null,null],"or":[[-72,-135],[-62,-72],[1,-28]]},"prepara":{"cab":[-140,-140],"rabo":[-230,30],"op":[[-115,-215],[-35,-240],[51,-45],null,null],"or":[[-115,30],null,null]},"bote":{"cab":[-505,145],"rabo":[-70,-96],"op":[[-468,25],[-177,-130],null,null,null],"or":[[-56,-53],null,null]},"rabada_cima":{"cab":[-150,-150],"rabo":[-315,-68],"op":[[-60,-175],[5,-110],null,null,null],"or":[[-315,-45],[-239,6],[-92,19]]},"rabada_chao":{"cab":[-150,-150],"rabo":[-250,-40],"op":[[-60,-175],[5,-110],null,null,null],"or":[[-290,10],[-230,70],[-100,62]]}}},
      resist: { agua: 1.2, fogo: 0, terra: 0.8, ar: 0.8, espada: 1 }, // fogo: ele absorve e recupera
      frase: ['"A floresta aprisionou sua alma em um corpo incendiado', 'e a tornou guardiã da mesma."'],
      dica: 'Apague o fogo com a água · perto do rolo vem a rabada: pule! · Bata na cabeça cravada no chão',
      dano: { mordida: 9, veneno: 8, venenoSeg: 3, bolaDeFogo: 12, corpo: 8, chama: 5, rabada: 10 },
    },
    vitoria: {
      citacao: '"Após a morte, novamente eles viram pó prateado e um pingente com o Boitatá aparece no chão."',
      fonte: 'do caderno, página 11',
      premio: 'Pingente do Boitatá',
    },
    proximas: 'Mula sem cabeça, Robin Hood, Nessie... (em breve)',
  },

  vaca: {
    // O pasto da Vaca (2026-11-15): meio da tarde com sol (Erick, 2026-11-21: a noite e o pesadelo vêm
    // depois, então aqui ainda é dia claro), 10 telas como a do Boitatá, 3 altares, árvores vivas
    // como plataformas, cardos no lugar do chão em chamas, besouros e pombos. Sem sala secreta por
    // enquanto. Cenário desenhado pelo jogo até chegarem as imagens de fundos/vaca (ver prompts).
    tema: 'pasto',
    escuridao: 0,   // meio da tarde, sol alto: sem escuridão (era 0,3 no fim de tarde)
    placa: {
      titulo: 'Ageláda',
      subtitulo: 'A vaca sagrada',
      texto: 'Na Índia as vacas são consideradas deusas, entidades sagradas. Para eles a vaca representa a vida, a fertilidade, a generosidade e a pureza. Ela também é associada à bondade e à maternidade.',
    },
    id: 'vaca',
    nome: 'O pasto',
    imagemTitulo: '../web/locais/08-o-pasto-da-vaca-e-o-ovni.jpg',
    descricao: '"Em sua frente tem uma vaca com pequenas asas de pombo brancas. Ela não deixa vocês passarem. Ela muge."',
    fonte: 'do caderno da Milena, página 17',

    // meio da tarde: céu azul que clareia perto do horizonte, nuvens brancas, morros longe azulados
    cores: { ceu: ['#3f86d6', '#6aa8e6', '#9ccbf0', '#d6ecf7'], nuvem: ['#ffffff', '#c9dcec'],
      morroLonge: ['#7fa6b8', '#9dbccb'], colina: ['#4f7a4a', '#6a9a58', '#5a8a46', '#3a5e36'],
      pasto: ['#4a7034', '#6a9a46', '#5a8a3c', '#34522a'], folhaLuz: '#a3b84a', cerca: '#4a3424',
      chao: '#5e412c', chaoTopo: '#8cc152' },
    fundo: 'fundos/vaca',
    luaNoCeu: [0.78, 0.16],   // o sol alto na imagem do céu (meio da tarde). Conferir quando chegar o céu novo

    fim: 9600,
    // 7 trechos de chão e 6 buracos (110 a 130 px): o pasto é mais aberto que a floresta
    solidos: [
      { x: -300, y: 460, w: 1400, h: 140 },
      { x: 1220, y: 460, w: 1080, h: 140 },
      { x: 2420, y: 460, w: 1380, h: 140 },
      { x: 3910, y: 460, w: 1290, h: 140 },
      { x: 5330, y: 460, w: 1300, h: 140 },
      { x: 6760, y: 460, w: 820, h: 140 },
      { x: 7700, y: 460, w: 2000, h: 140 },
    ],
    // (2026-11-21, Erick) objetos do pasto no lugar das árvores-plataforma (arte do pôr do sol): as
    // plataformas saem deles (platsDosObjetos em jogo.js). Pilha de feno: degraus a 42, 7 e 39 px da arte.
    objetos: [
      { tipo: 'feno', x: 450 }, { tipo: 'cerca', x: 760 },
      { tipo: 'feno_pilha', x: 1420 }, { tipo: 'tronco_caido', x: 1800 },
      { tipo: 'carroca', x: 2520 }, { tipo: 'pedra', x: 3080 }, { tipo: 'feno', x: 3500 },
      { tipo: 'tronco_caido', x: 4420 }, { tipo: 'cerca', x: 4920 },
      { tipo: 'feno', x: 5420 }, { tipo: 'feno_pilha', x: 5760 }, { tipo: 'pedra', x: 6260 },
      { tipo: 'carroca', x: 6880 }, { tipo: 'feno', x: 7330 },
      { tipo: 'pedra', x: 7760 }, { tipo: 'feno_pilha', x: 8020 },
    ],
    // (2026-11-28, Erick) Gibão de couro escondido no feno da 2ª carroça (▼ em cima dela para entrar no feno)
    escondidos: [{ tipo: 'gibao', carroca: 6880 }],
    baus: [   // no alto da pilha de feno do meio
      { x: 5900, y: 330, xp: 45, cura: true, texto: 'Baú escondido! +45 XP e vida cheia' },
    ],
    // sala secreta (2026-11-21, Erick): embaixo do buraco 3800–3910, caverna de cogumelos verdes
    sala: { x0: 3375, x1: 4335, chao: 1020, mola: 3855, guardiao: { tipo: 'mimico', x: 3500, vida: 70, premio: 'lanca' } },
    perigoTipo: 'cardo',
    perigos: [],   // cardos retirados (Erick, 2026-11-20): o pasto é "paz e amor"
    controles: [80, 4250, 8300],
    inimigos: [
      // besouros grandes: caminho longo (longe dos buracos, passando pelas raízes) e um trecho de mato no meio
      // (2026-11-28, Erick) mato fora de cima dos objetos: 1º entre a pilha de feno e o tronco, 2º entre a
      // carroça e a pedra, 3º longe da beirada do buraco (perto do tronco), 4º entre a pilha de feno e a pedra
      { tipo: 'besouro', x: 1700, x1: 1350, x2: 2040, vel: 55, vida: 999, moita: [1660, 120] },
      { tipo: 'besouro', x: 2900, x1: 2540, x2: 3540, vel: 55, vida: 999, moita: [2870, 130] },
      { tipo: 'besouro', x: 4600, x1: 4030, x2: 4940, vel: 60, vida: 999, moita: [4250, 120] },
      { tipo: 'besouro', x: 5800, x1: 5450, x2: 6370, vel: 60, vida: 999, moita: [6100, 120] },
      { tipo: 'besouro', x: 7950, x1: 7820, x2: 8400, vel: 55, vida: 999, moita: [8310, 120] },
      { tipo: 'pombo', x: 1150, y: 300, vida: 10, t: 0 },
      { tipo: 'pombo', x: 2350, y: 240, vida: 12, t: 2 },
      { tipo: 'pombo', x: 3850, y: 260, vida: 12, t: 4 },
      { tipo: 'pombo', x: 5250, y: 240, vida: 14, t: 1 },
      { tipo: 'pombo', x: 6700, y: 250, vida: 14, t: 3 },
      { tipo: 'pombo', x: 7650, y: 230, vida: 15, t: 5 },
      { tipo: 'pombo', x: 8200, y: 210, vida: 15, t: 2 },
    ],

    arena: { x0: 8640, x1: 9600 },
    gatilhoChefe: 8780,
    chefe: {
      tipo: 'vaca',
      nome: 'AGELÁDA',
      vida: 9999,   // (Erick, 2026-11-21, script dos 5 min) não se vence brigando: bater só a deixa brava
      rotuloVida: 'PS',
      sprite: 'chefes/vaca',   // arte do PixelLab (quando houver); sem ela, o jogo desenha a vaca
      resist: { agua: 1, fogo: 1, terra: 1, ar: 1, espada: 1 },
      frase: ['"Em sua frente tem uma vaca com pequenas asas de pombo brancas.', 'Ela não deixa vocês passarem. Ela muge."'],
      dica: 'Atacar ou esperar?',
      textoFim: 'A vaca não aguenta mais!',
      dano: { terremoto: 12, gas: 4, gasSeg: 3, corpo: 6 },
      // o outro jeito de vencer (p. 35, "pelo cansaço"): cada ataque cansa; desviar sem levar dano cansa mais
      cansaco: { ataque: 4, desvio: 4, avisos: [[35, 'A vaca está ofegante'], [65, 'A vaca mal se aguenta em pé'], [88, 'A vaca vai cair de cansaço!']] },
      premioForma: 'dogtag', corPremio: 'ouro',
    },
    vitoria: {
      citacao: '"Quando a vaca finalmente parece cansada, uma luz verde começa a pairar sobre ela e depois de alguns instantes ela é levada para cima. Quem estava levando ela era um OVNI. Sim. Aliens."',
      fonte: 'do caderno, página 17',
      premio: 'Dog tag dourada',
      conquista: 'Dog tag dourada conquistada',
    },
    proximas: 'Mula sem cabeça, Robin Hood, Nessie... (em breve)',
  },
  // A floresta do arqueiro (2026-12-02, Erick e Milena): o Robin Hood. Floresta verde e viva (o oposto da queimada do
  // Boitatá), entre o pasto e a caverna no mapa. Cenário desenhado pelo jogo até chegarem as imagens de fundos/robin
  // (prompts na seção 4.20 de 04-prompts-sprites.md). Bandidos do bando dele (estilingue) e corvos no caminho. O Sapato
  // alado (pulo duplo) fica num baú no alto das árvores (galho de 200) e ajuda a alcançar os galhos do Robin na arena.
  // O lago e a "ilha" (2026-12-12, Claude; a Milena e o Erick avaliam): a margem de um lago na tempestade, até o píer
  // que leva à "ilha" (o dorso da Nessie). Imagens do Gemini geradas pelo Claude (seção 4.26); chão e árvore (um
  // salgueiro) são edições dos da floresta do arqueiro (mesmas medidas). A luta tem a escolha da Milena: ficar amigo
  // da Nessie (esperar quando ela fica exausta) ou matar (bater nela exausta).
  nessie: {
    id: 'nessie',
    nome: 'O lago e a "ilha"',
    subtitulo: 'Onde dorme o monstro do lago',
    escuridao: 0.22,
    // texto da placa: escrito pelo Claude a partir do bestiário e da placa do caderno; falta a Milena aprovar
    placa: {
      titulo: 'O lago',
      subtitulo: 'Cuidado com a ilha',
      texto: 'Dizem que um monstro vindo das profundezas protege todos os seres vivos deste lago. Ninguém nunca o viu de verdade. Se um dia ele aparecer, lembre: a morte nem sempre é o caminho.',
    },
    imagemTitulo: '../web/bestiario/nessie.jpg',
    descricao: '"Segundo as várias lendas desse lago, um monstro vindo das profundezas protege todos os seres vivos do lago."',
    fonte: 'do bestiário da Milena',
    cores: { ceu: ['#1c2230', '#2e3a4a', '#7a6a78', '#1a2028'], lua: 'rgba(220,230,255,.3)', morros: '#1e2a30',
      arvoreLonge: '#1a2a2e', arvorePerto: '#121e22', chao: '#22282a', chaoTopo: '#3a4a48' },
    semFrente: true,
    fundo: 'fundos/nessie', chaoPintado: true, pradoPes: 72, pradoFundo: '#0e1214',
    pv: { centro: 530, abre: 110, meio: 80, fade: 220, subida: 0 },
    emenda: 1 / 3, emendaSuave: .1,
    // (2026-12-12) sala secreta: a gruta embaixo do 3º buraco (3900–4030), guardada pelo Kelpie
    sala: { x0: 3485, x1: 4445, chao: 1020, mola: 3965, guardiao: { tipo: 'kelpie', x: 3640, vida: 120 } },

    fim: 9600,
    solidos: [
      { x: -300, y: 460, w: 1550, h: 140 },
      { x: 1380, y: 460, w: 1170, h: 140 },
      { x: 2680, y: 460, w: 1220, h: 140 },
      { x: 4030, y: 460, w: 1070, h: 140 },
      { x: 5230, y: 460, w: 1170, h: 140 },
      { x: 6530, y: 460, w: 1070, h: 140 },
      { x: 7730, y: 460, w: 1970, h: 140 },
    ],
    plataformas: [],
    objetos: [
      { tipo: 'carvalho', x: 600 }, { tipo: 'carvalho', x: 1900, esp: true }, { tipo: 'carvalho', x: 3300 },
      { tipo: 'carvalho', x: 4500 },   // o baú no galho alto
      { tipo: 'carvalho', x: 5700, esp: true }, { tipo: 'carvalho', x: 7000 },
    ],
    baus: [
      { x: 4820, y: 242, xp: 45, cura: true, texto: 'Baú escondido! +45 XP e vida cheia' },
      { x: 4160, y: 1020, xp: 70, cura: true, texto: 'O tesouro da gruta! +70 XP e vida cheia' },
    ],
    perigos: [],
    controles: [80, 4250, 8300],
    inimigos: [
      { tipo: 'caranguejo', x: 900, x1: 700, x2: 1150, vel: 50, vida: 18 },
      { tipo: 'caranguejo', x: 2100, x1: 1800, x2: 2450, vel: 55, vida: 20 },
      { tipo: 'caranguejo', x: 3500, x1: 3100, x2: 3800, vel: 60, vida: 22 },
      { tipo: 'caranguejo', x: 5900, x1: 5500, x2: 6300, vel: 60, vida: 24 },
      { tipo: 'caranguejo', x: 7300, x1: 6900, x2: 7550, vel: 65, vida: 26 },
      { tipo: 'gaivota', x: 1500, y: 230, vida: 10, t: 0 },
      { tipo: 'gaivota', x: 2900, y: 210, vida: 12, t: 2 },
      { tipo: 'gaivota', x: 4400, y: 240, vida: 12, t: 4 },
      { tipo: 'gaivota', x: 6800, y: 220, vida: 14, t: 1 },
      { tipo: 'gaivota', x: 7900, y: 210, vida: 15, t: 3 },
    ],

    arena: { x0: 8640, x1: 9600 },
    gatilhoChefe: 8780,
    chefe: {
      tipo: 'nessie',
      nome: 'NESSIE',
      vida: 200,
      rotuloVida: 'PS',
      sprite: 'chefes/nessie',
      resist: { agua: .5, fogo: 1, terra: 1.2, ar: 1, espada: 1 },
      premioForma: 'dogtag',
      frase: ['"Um monstro gigante que nunca', 'se fez presente diante de ninguém."'],
      dica: 'Fuja do jato e pule a onda · a cabeça é o ponto fraco · a morte nem sempre é o caminho',
      textoFim: 'A Nessie afundou no lago...',
      dano: { jato: 12, onda: 12, tufao: 8, mordida: 14 },
    },
    vitoria: {
      citacao: '"Ninguém nunca viu ele (até agora), ninguém sabe a real aparência dele, apenas sabem que é um monstro gigante."',
      fonte: 'do bestiário da Milena',
      premio: 'Dog tag da Nessie',
    },
    vitoriaAmiga: {
      citacao: 'A Nessie baixou a cabeça na areia, olhou para você e não atacou mais. Antes de voltar para o fundo do lago, deixou uma bolha brilhante e a dog tag na margem.',
      fonte: 'a Nessie agora é sua amiga',
      premio: 'Dog tag da Nessie',
      conquista: 'Uma amiga no lago (e a Bolha de ar)',
    },
    proximas: 'O pasto, a floresta do arqueiro... (em breve)',
  },
  // A clareira do grifo (2026-12-12, Claude; a Milena e o Erick avaliam): floresta antiga na manhã dourada, que abre
  // numa clareira com o ninho. Imagens do Gemini geradas pelo Claude (seção 4.27); chão e árvore são edições dos da
  // floresta do arqueiro. O grifo pode virar amigo, mais difícil que a Nessie (10 s sem bater, e ele ainda grita).
  grifo: {
    id: 'grifo',
    nome: 'A clareira do grifo',
    subtitulo: 'Onde o grifo faz o ninho',
    escuridao: 0.08,
    placa: {   // texto do Claude a partir do bestiário; falta a Milena aprovar
      titulo: 'O grifo',
      subtitulo: 'Meio águia, meio leão',
      texto: 'No meio da floresta antiga vive um grifo de três metros e meio, com cabeça e asas de águia e corpo de leão. Ele é orgulhoso e desconfiado. Dizem que até dá para fazer amizade com ele, mas não é fácil.',
    },
    imagemTitulo: '../web/bestiario/grifo.jpg',
    descricao: '"No chão vocês veem um grifo, ele parece ter 3,5 metros de altura."',
    fonte: 'do bestiário da Milena',
    cores: { ceu: ['#3a5a3a', '#7aa05a', '#e8d890', '#3a5a30'], lua: 'rgba(255,245,200,.4)', morros: '#2a4c30',
      arvoreLonge: '#1f4228', arvorePerto: '#16321c', chao: '#3a2a1c', chaoTopo: '#6a9a3a' },
    semFrente: true,
    fundo: 'fundos/grifo', chaoPintado: true, pradoPes: 72, pradoFundo: '#1a140c',
    pv: { centro: 530, abre: 110, meio: 80, fade: 220, subida: 0 },
    emenda: 1 / 3, emendaSuave: .1,
    // (2026-12-12) sala secreta: a toca embaixo das raízes, no 5º buraco (6350–6480), guardada pela Fada do bosque
    sala: { x0: 5935, x1: 6895, chao: 1020, mola: 6415, guardiao: { tipo: 'fada', x: 6700, vida: 100 } },

    fim: 9600,
    solidos: [
      { x: -300, y: 460, w: 1600, h: 140 },
      { x: 1430, y: 460, w: 1120, h: 140 },
      { x: 2680, y: 460, w: 1170, h: 140 },
      { x: 3980, y: 460, w: 1120, h: 140 },
      { x: 5230, y: 460, w: 1120, h: 140 },
      { x: 6480, y: 460, w: 1120, h: 140 },
      { x: 7730, y: 460, w: 1970, h: 140 },
    ],
    plataformas: [],
    objetos: [
      { tipo: 'carvalho', x: 700 }, { tipo: 'carvalho', x: 1900, esp: true }, { tipo: 'carvalho', x: 3150 },
      { tipo: 'carvalho', x: 4500 },   // o baú no galho alto
      { tipo: 'carvalho', x: 5700, esp: true }, { tipo: 'carvalho', x: 6900 },
    ],
    baus: [
      { x: 4820, y: 242, xp: 50, cura: true, texto: 'Baú escondido! +50 XP e vida cheia' },
      { x: 6020, y: 1020, xp: 80, cura: true, texto: 'O baú da fada! +80 XP e vida cheia' },
    ],
    perigos: [],
    controles: [80, 4250, 8300],
    inimigos: [
      { tipo: 'lobo', x: 1000, x1: 800, x2: 1250, vel: 90, vida: 22 },
      { tipo: 'lobo', x: 2200, x1: 1900, x2: 2500, vel: 95, vida: 24 },
      { tipo: 'lobo', x: 3500, x1: 3100, x2: 3800, vel: 100, vida: 26 },
      { tipo: 'lobo', x: 5900, x1: 5500, x2: 6300, vel: 105, vida: 28 },
      { tipo: 'lobo', x: 7300, x1: 6900, x2: 7550, vel: 110, vida: 30 },
      { tipo: 'aguia', x: 1600, y: 220, vida: 14, t: 0 },
      { tipo: 'aguia', x: 2900, y: 200, vida: 14, t: 2 },
      { tipo: 'aguia', x: 4400, y: 230, vida: 16, t: 4 },
      { tipo: 'aguia', x: 6800, y: 210, vida: 16, t: 1 },
      { tipo: 'aguia', x: 7900, y: 200, vida: 18, t: 3 },
    ],

    arena: { x0: 8640, x1: 9600 },
    gatilhoChefe: 8780,
    chefe: {
      tipo: 'grifo',
      nome: 'GRIFO',
      vida: 220,
      rotuloVida: 'PS',
      sprite: 'chefes/grifo',
      resist: { agua: 1, fogo: 1, terra: 1.2, ar: .6, espada: 1 },
      premioForma: 'dogtag',
      frase: ['"Na batalha do grifo eles também têm', 'a opção de fazer amizade com ele."'],
      dica: 'Fuja dos mergulhos e bata quando ele pousar · a cabeça é o ponto fraco',
      textoFim: 'O grifo caiu!',
      dano: { investida: 13, pena: 7, ruido: 9 },
    },
    vitoria: {
      citacao: '"No chão vocês veem um grifo, ele parece ter 3,5 metros de altura."',
      fonte: 'do bestiário da Milena',
      premio: 'Dog tag do grifo',
    },
    vitoriaAmiga: {
      citacao: 'O grifo ficou te olhando por um bom tempo, sem atacar. Então abaixou a cabeça, deixou uma pena dourada e a dog tag na grama e foi embora voando por cima das árvores.',
      fonte: 'o grifo agora é seu amigo',
      premio: 'Dog tag do grifo',
      conquista: 'Um amigo nas alturas (e a Pena de grifo)',
    },
    proximas: 'O campo do arco-íris, a espada na pedra... (em breve)',
  },
  // A chegada ao mundo espiritual (2026-12-12, Claude; a Milena e o Erick avaliam): a 1ª fase da história. Começa no
  // portal da chegada (floresta mágica ao entardecer, duas luas) e termina no pasto onde a Mula sem cabeça protege as
  // fazendas. Imagens do Gemini geradas pelo Claude (seção 4.24): o chão e o carvalho são edições dos da floresta do
  // arqueiro (mesma forma), por isso valem as mesmas medidas (pradoPes, pv, galhos).
  mula: {
    id: 'mula',
    nome: 'A chegada ao mundo espiritual',
    subtitulo: 'Onde a Mula sem cabeça vigia',
    escuridao: 0.2,
    // texto da placa: escrito pelo Claude a partir do bestiário; falta a Milena aprovar
    placa: {
      titulo: 'Mula sem cabeça',
      subtitulo: 'A guardiã dos pastos',
      texto: 'Uma mula amaldiçoada que perdeu a cabeça e ganhou no lugar uma chama que quase nada apaga. Protege os campos e as fazendas de ladrões e bandidos. Dizem que água é a única coisa que a assusta.',
    },
    imagemTitulo: '../web/bestiario/mula-sem-cabeca.jpg',
    descricao: '"Uma mula que por conta de uma maldição teve a cabeça arrancada e substituída por uma espécie de bola de fogo mágica que é quase impossível de ser apagada."',
    fonte: 'do bestiário da Milena',
    cores: { ceu: ['#1c1c44', '#3a2e6a', '#b07ab0', '#2a2050'], lua: 'rgba(235,235,255,.5)', morros: '#26244a',
      arvoreLonge: '#1e2a48', arvorePerto: '#141c30', chao: '#2a2230', chaoTopo: '#4a6a7a' },
    semFrente: true,
    fundo: 'fundos/mula', chaoPintado: true, pradoPes: 72, pradoFundo: '#120e1a',
    pv: { centro: 530, abre: 110, meio: 80, fade: 220, subida: 0 },
    emenda: 1 / 3, emendaSuave: .1,   // perto em sequência (perto ... perto8)
    // (2026-12-12) sala secreta: a toca do Saci, embaixo do 3º buraco (3800–3930). O Saci guarda a Ferradura.
    sala: { x0: 3385, x1: 4345, chao: 1020, mola: 3865, guardiao: { tipo: 'saci', x: 4150, vida: 90, premio: 'ferradura' } },

    fim: 9600,
    // 7 trechos de chão e 6 buracos de 130 px
    solidos: [
      { x: -300, y: 460, w: 1650, h: 140 },
      { x: 1480, y: 460, w: 1070, h: 140 },
      { x: 2680, y: 460, w: 1120, h: 140 },
      { x: 3930, y: 460, w: 1170, h: 140 },
      { x: 5230, y: 460, w: 1070, h: 140 },
      { x: 6430, y: 460, w: 1070, h: 140 },
      { x: 7630, y: 460, w: 2070, h: 140 },
    ],
    plataformas: [],
    objetos: [
      { tipo: 'carvalho', x: 760 }, { tipo: 'carvalho', x: 1700, esp: true }, { tipo: 'carvalho', x: 3100 },
      { tipo: 'carvalho', x: 4500 },   // o baú no galho alto
      { tipo: 'carvalho', x: 5600, esp: true }, { tipo: 'carvalho', x: 7000 },
      // arena: um carvalho em cada canto (subir no galho é um jeito de fugir da investida)
      { tipo: 'carvalho', x: 8620 }, { tipo: 'carvalho', x: 9250, esp: true },
    ],
    baus: [
      { x: 4820, y: 242, xp: 40, cura: true, texto: 'Baú escondido! +40 XP e vida cheia' },
      { x: 3480, y: 1020, xp: 60, cura: true, texto: 'O baú do Saci! +60 XP e vida cheia' },
    ],
    perigos: [],
    controles: [80, 4250, 8300],
    inimigos: [
      { tipo: 'lobo', x: 1100, x1: 900, x2: 1300, vel: 80, vida: 18 },
      { tipo: 'lobo', x: 2100, x1: 1800, x2: 2450, vel: 85, vida: 18 },
      { tipo: 'lobo', x: 3500, x1: 3200, x2: 3750, vel: 90, vida: 20 },
      { tipo: 'lobo', x: 5800, x1: 5500, x2: 6200, vel: 95, vida: 22 },
      { tipo: 'lobo', x: 7200, x1: 6900, x2: 7450, vel: 100, vida: 24 },
      { tipo: 'fatuo', x: 1600, y: 260, vida: 10, t: 0 },
      { tipo: 'fatuo', x: 2900, y: 230, vida: 10, t: 2 },
      { tipo: 'fatuo', x: 4300, y: 250, vida: 12, t: 4 },
      { tipo: 'fatuo', x: 6800, y: 240, vida: 12, t: 1 },
      { tipo: 'fatuo', x: 7900, y: 230, vida: 14, t: 3 },
    ],

    arena: { x0: 8640, x1: 9600 },
    gatilhoChefe: 8780,
    chefe: {
      tipo: 'mula',
      nome: 'MULA SEM CABEÇA',
      vida: 180,
      rotuloVida: 'PS',
      sprite: 'chefes/mula',
      resist: { agua: 1.4, fogo: .3, terra: 1, ar: 1, espada: 1 },
      frase: ['"Uma mula que teve a cabeça arrancada', 'e substituída por uma bola de fogo mágica."'],
      dica: 'Pule a investida e bata quando ela cansar · a chama é o ponto fraco',
      textoFim: 'A chama da Mula se apagou!',
      dano: { bola: 9, investida: 14, coice: 16, casco: 10 },
    },
    vitoria: {
      citacao: '"Hoje em dia ela protege os campos e fazendas de bandidos e ladrões que tentam roubar ou matar os animais dos fazendeiros."',
      fonte: 'do bestiário da Milena',
      premio: 'Pingente da Mula sem cabeça',
    },
    proximas: 'Boitatá, Nessie, o pasto... (em breve)',
  },
  robin: {
    id: 'robin',
    nome: 'A floresta do arqueiro',
    subtitulo: 'Onde mora o Robin Hood',
    escuridao: 0.12,
    // texto da placa: escrito a partir do bestiário (p. 23); falta a Milena aprovar
    placa: {
      titulo: 'Robin Hood',
      subtitulo: 'O arqueiro da floresta',
      texto: 'Um arqueiro famoso, sempre de verde, que ninguém sabe onde vive. Dizem que rouba dos ricos para dar aos pobres e necessitados. Mas, quando rouba de um rico desgraçado, não deixa ele sair vivo da floresta.',
    },
    imagemTitulo: '../web/bestiario/robin-hood.jpg',
    descricao: '"Um arqueiro famoso que usa muito a cor verde. Segundo as lendas, ele vive na floresta e rouba dos ricos para dar aos pobres e necessitados."',
    fonte: 'do bestiário da Milena, página 23',
    cores: { ceu: ['#24443a', '#3f6e4a', '#9cc27a', '#2e4e30'], lua: 'rgba(255,245,200,.45)', morros: '#2a4c30',
      arvoreLonge: '#1f4228', arvorePerto: '#16321c', chao: '#3a2a1c', chaoTopo: '#5a8a3a' },
    // imagens do Gemini (2026-12-02, seção 4.20): céu, longe, perto, chão pintado e as 4 peças da árvore
    semFrente: true,   // sem as moitas pretas da frente
    fundo: 'fundos/robin', chaoPintado: true, pradoPes: 72, pradoFundo: '#1a120c',
    pv: { centro: 530, abre: 110, meio: 80, fade: 220, subida: 0 },
    arvoreGorda: 1.4,   // (2026-12-02, Erick) a árvore inteira 40% mais larga
    // (2026-12-12, Erick) perto em sequência (perto, perto2...; seção 4.22): cada continuação repete o último terço
    // da anterior, e a transição acontece logo no começo dele
    emenda: 1 / 3, emendaSuave: .1,
    // (2026-12-12) sala secreta: o esconderijo do bando, embaixo do buraco 6200–6330 (o 5º). O javali guarda o baú do
    // tesouro roubado; sai pelo cogumelo-mola (embaixo do buraco). Prêmio de item: a Milena decide (fica só XP).
    sala: { x0: 5785, x1: 6745, chao: 1020, mola: 6265, guardiao: { tipo: 'javali', x: 5930, vida: 110 } },

    fim: 9600,
    // 7 trechos de chão e 6 buracos de 130 px (dá para pular sem o sapato)
    solidos: [
      { x: -300, y: 460, w: 1450, h: 140 },
      { x: 1280, y: 460, w: 1070, h: 140 },
      { x: 2480, y: 460, w: 1220, h: 140 },
      { x: 3830, y: 460, w: 1070, h: 140 },
      { x: 5030, y: 460, w: 1170, h: 140 },
      { x: 6330, y: 460, w: 1070, h: 140 },
      { x: 7530, y: 460, w: 2170, h: 140 },
    ],
    // (2026-12-02, Erick) todas as árvores são o carvalho (objeto com 2 galhos pintados em rampa: o da esquerda baixo,
    // o da direita alto; esp: espelhado). Na arena, os galhos altos dos dois carvalhos são os poleiros do Robin.
    plataformas: [],
    objetos: [
      { tipo: 'carvalho', x: 420 }, { tipo: 'carvalho', x: 1340 }, { tipo: 'carvalho', x: 1900, esp: true },
      { tipo: 'carvalho', x: 2750 }, { tipo: 'carvalho', x: 3300, esp: true },
      { tipo: 'carvalho', x: 4400 },   // o baú do sapato no galho alto
      { tipo: 'carvalho', x: 5290, esp: true }, { tipo: 'carvalho', x: 5750 },
      { tipo: 'carvalho', x: 6600 },   // o baú de XP no galho alto
      { tipo: 'carvalho', x: 7690 },
      // arena
      { tipo: 'carvalho', x: 8620 }, { tipo: 'carvalho', x: 9250, esp: true },
    ],
    baus: [
      { x: 4720, y: 242, item: 'sapato', texto: 'Baú escondido!' },   // o Sapato alado (pulo duplo)
      { x: 6540, y: 1020, xp: 90, cura: true, texto: 'O tesouro do bando! +90 XP e vida cheia' },
      { x: 6920, y: 242, xp: 45, cura: true, texto: 'Baú escondido! +45 XP e vida cheia' },
    ],
    perigos: [],
    controles: [80, 4250, 8300],
    inimigos: [
      { tipo: 'bandido', x: 950, x1: 800, x2: 1100, vel: 45, vida: 20 },
      { tipo: 'bandido', x: 1950, x1: 1700, x2: 2300, vel: 45, vida: 20 },
      { tipo: 'bandido', x: 3200, x1: 2950, x2: 3600, vel: 50, vida: 22 },
      { tipo: 'bandido', x: 5700, x1: 5400, x2: 6150, vel: 50, vida: 24 },
      { tipo: 'bandido', x: 6900, x1: 6450, x2: 7350, vel: 55, vida: 24 },
      { tipo: 'bandido', x: 8100, x1: 7800, x2: 8450, vel: 55, vida: 28 },
      { tipo: 'corvo', x: 1500, y: 230, vida: 10, t: 0 },
      { tipo: 'corvo', x: 2600, y: 210, vida: 12, t: 2 },
      { tipo: 'corvo', x: 3700, y: 240, vida: 12, t: 4 },
      { tipo: 'corvo', x: 5200, y: 220, vida: 14, t: 1 },
      { tipo: 'corvo', x: 6450, y: 230, vida: 14, t: 3 },
      { tipo: 'corvo', x: 7600, y: 210, vida: 15, t: 5 },
    ],

    arena: { x0: 8640, x1: 9600 },
    gatilhoChefe: 8780,
    chefe: {
      tipo: 'robin',
      nome: 'ROBIN HOOD',
      vida: 160,
      rotuloVida: 'PS',
      sprite: 'chefes/robin',   // arte do PixelLab (quando houver); sem ela, o jogo desenha
      resist: { agua: 1, fogo: 1, terra: 1, ar: 1, espada: 1 },
      frase: ['"Um arqueiro famoso que usa muito a cor verde.', 'Rouba dos ricos para dar aos pobres."'],
      dica: 'Bata quando ele recarregar ou errar a facada · a cabeça é o ponto fraco',
      textoFim: 'O Robin Hood caiu!',
      dano: { flecha: 8, tripla: 6, facada: 12 },
    },
    vitoria: {
      citacao: '"Após a morte dos dois, novamente eles viram pó prateado e um pingente com Robin Hood e outro com o Boitatá aparecem no chão."',
      fonte: 'do caderno, página 11',
      premio: 'Pingente do Robin Hood',
    },
    proximas: 'Grifo, Nessie, Leprechaun... (em breve)',
  },
  // A caverna à noite (2026-11-28, Erick): fase em dois mundos. Esta é a caverna acordada (curta): a entrada no
  // fim do dia, duas fendas no chão e a fogueira do acampamento, que é o altar. Na fogueira, ↓ = dormir: a tela
  // escurece e o jogo segue para o sonho (fase 'sonho'), onde mora o Fobétor. Imagens em fundos/caverna (Gemini).
  caverna: {
    tema: 'caverna',
    id: 'caverna',
    nome: 'A caverna à noite',
    subtitulo: 'Um abrigo para a noite',
    escuridao: 0.62, escuridaoFora: 0.3,   // fora (fim do dia) mais claro que dentro da caverna
    entrada: 1900, entradaAncora: .37,   // (2026-11-28, Erick) a boca da caverna (o pilar da imagem fica aqui): antes dela, a floresta no fim do dia
    semFrente: true, pertoAltura: 520, pertoDesce: 30,   // as paredes da caverna cobrem a tela inteira
    // (2026-11-28, Erick: "o fundo ficou esquisito") pelos buracos da parede, a escuridão da caverna funda (sem céu
    // nem floresta) e a parede mais escura que o chão, para o chão ficar na frente
    fundoEscuro: ['#06040a', '#140c18'], pertoTom: ['14,8,20', .42],
    chaoPintado: true, pradoPes: 64, pradoFundo: '#120b0c',
    pv: { centro: 540, abre: 90, meio: 80, fade: 220, subida: 0 },
    imagemTitulo: '../web/locais/09-a-caverna-a-noite.jpg',
    descricao: '"Os dias no mundo espiritual são muito mais longos do que na terra e finalmente está escurecendo. Vocês resolvem procurar uma caverna para se abrigarem e se aquecerem durante a noite."',
    fonte: 'do caderno da Milena, página 18',
    cores: { ceu: ['#1a1030', '#2e1a46', '#4a2c5e', '#1a0f18'], lua: 'rgba(220,210,255,.4)', morros: '#1a1020',
      arvoreLonge: '#140c18', arvorePerto: '#0e080c', chao: '#2a1a12', chaoTopo: '#6a4a30' },
    fundo: 'fundos/caverna',
    // (2026-11-28, Erick) 5 telas: 2 na floresta até a boca da caverna (1900) e 3 dentro, até a fogueira
    fim: 4800,
    solidos: [
      { x: -300, y: 460, w: 1550, h: 140 },
      { x: 1360, y: 460, w: 1490, h: 140 },
      { x: 2960, y: 460, w: 640, h: 140 },
      { x: 3720, y: 460, w: 1300, h: 140 },
    ],
    plataformas: [],
    baus: [],
    perigos: [],
    controles: [80, 2300, 4400],
    fogueira: 4400,   // o último altar é a fogueira (acende quando o herói chega)
    dormir: 'sonho',  // ↓ na fogueira: vai para esta fase
    inimigos: [
      { tipo: 'vagalume', x: 900, y: 300, vida: 10, t: 0 },
      { tipo: 'vagalume', x: 2650, y: 290, vida: 12, t: 2 },
      { tipo: 'vagalume', x: 3300, y: 280, vida: 12, t: 4 },
      { tipo: 'vagalume', x: 4000, y: 300, vida: 14, t: 1 },
    ],
    arena: { x0: 4800, x1: 4800 },
    gatilhoChefe: 1e9,
    chefe: null,
  },

  // O sonho (2026-11-28, Erick): o mundo do Fobétor. Escadas e livros flutuando são as plataformas, caldeirões de
  // veneno no lugar do chão em chamas, mãos de sombra saindo do chão e vãos para o vazio. 10 telas, 3 altares.
  sonho: {
    tema: 'sonho',
    id: 'sonho',
    nome: 'O pesadelo',
    subtitulo: 'Dentro do sonho',
    escuridao: 0.4,
    soCeu: true, semFrente: true, semVala: true,   // semVala: o vão mostra o fundo do sonho (o abismo)   // o fundo inteiro é a pintura do céu (sem as camadas longe e perto)
    chaoPintado: true, pradoPes: 64, pradoFundo: '#06120f',
    pv: { centro: 542, abre: 190, meio: 110, fade: 220, subida: 0 },
    placa: {
      titulo: 'Fobétor',
      subtitulo: 'O deus dos pesadelos',
      texto: 'Um ser dos pesadelos que ataca quando os aventureiros dormem. Entra nos sonhos e transforma o descanso em medo. Dentro do sonho ele controla praticamente tudo... ou é o que ele quer que vocês pensem.',
    },
    imagemTitulo: '../web/locais/09-a-caverna-a-noite.jpg',
    descricao: '"Ele transforma os sonhos das pessoas nos maiores pesadelos delas, onde ele é capaz de controlar praticamente tudo, e suas vítimas ficam extremamente vulneráveis."',
    fonte: 'do bestiário da Milena, página 27',
    cores: { ceu: ['#06221e', '#0c3a32', '#1c4a4a', '#0a1a18'], lua: 'rgba(160,255,230,.3)', morros: '#0a2a26',
      arvoreLonge: '#08201c', arvorePerto: '#061612', chao: '#1a2a2a', chaoTopo: '#3a6a6a' },
    fundo: 'fundos/sonho',
    fim: 9600,
    solidos: [
      { x: -300, y: 460, w: 1500, h: 140 },
      { x: 1350, y: 460, w: 1150, h: 140 },
      { x: 2650, y: 460, w: 1050, h: 140 },
      { x: 3850, y: 460, w: 1250, h: 140 },
      { x: 5250, y: 460, w: 1150, h: 140 },
      { x: 6550, y: 460, w: 1150, h: 140 },
      // (2026-12-02, Erick) buraco largo 8400–8800 (400, o máximo da vala pintada): só se passa pelas escadas
      { x: 7850, y: 460, w: 550, h: 140 },
      { x: 8800, y: 460, w: 640, h: 140 },    // buraco 9440–9590 (embaixo da escada da direita)
      { x: 9590, y: 460, w: 110, h: 140 },
    ],
    // escadas e livros flutuando (y = topo da imagem; os degraus e as páginas são plataformas)
    objetos: [
      { tipo: 'escada', x: 700, y: 300 }, { tipo: 'livro', x: 1030, y: 250 },
      { tipo: 'livro', x: 1880, y: 330 },
      { tipo: 'escada', x: 2330, y: 290 }, { tipo: 'livro', x: 2700, y: 230 },
      { tipo: 'livro', x: 3260, y: 330 }, { tipo: 'escada', x: 3560, y: 300 }, { tipo: 'livro', x: 3900, y: 250 },
      { tipo: 'livro', x: 4650, y: 320 }, { tipo: 'escada', x: 4980, y: 300 }, { tipo: 'livro', x: 5330, y: 240 },
      { tipo: 'escada', x: 6230, y: 300 }, { tipo: 'livro', x: 6600, y: 250 },
      { tipo: 'livro', x: 7080, y: 330 }, { tipo: 'escada', x: 7540, y: 300 }, { tipo: 'livro', x: 7900, y: 250 },
      // arena (Erick, 2026-11-30): uma escada em cada canto, subindo do meio para a parede, com buraco embaixo
      // (2026-12-02, Erick) antes da arena: uma escada sobe da esquerda (8332), a placa no degrau de cima; um vão de
      // 90 px no alto (pula de uma para a outra) e desce pela escada do canto da arena (a espelhada)
      { tipo: 'escada', x: 8332, y: 300 },
      { tipo: 'escada', x: 8640, y: 300, esp: true }, { tipo: 'escada', x: 9282, y: 300 },
    ],
    baus: [   // no livro mais alto, depois da 2ª escada; e o da sala secreta (no fundo do caldeirão)
      { x: 2870, y: 246, xp: 45, cura: true, texto: 'Baú escondido! +45 XP e vida cheia' },
      { x: 3540, y: 1020, xp: 80, cura: true, texto: 'O fundo do caldeirão! +80 XP e vida cheia' },
    ],
    // (2026-11-28, Erick) sala secreta dentro de um caldeirão (não num buraco): cair de cima dentro do caldeirão de
    // 3150 leva para a sala; o cogumelo-mola joga o herói de volta para fora pela boca. Os outros caldeirões envenenam.
    // O mímico guarda o baú; o prêmio de item fica para quando a Milena decidir o item da caverna.
    sala: { x0: 2700, x1: 3660, chao: 1020, mola: 3300, caldeirao: 3150, guardiao: { tipo: 'mimico', x: 2830, vida: 80 } },
    perigoTipo: 'caldeirao',
    placaX: 8578, placaY: 310,   // no topo do morro de escadas (2026-12-02, Erick)
    arenaVolta: 9000,            // caiu num buraco da arena: volta no chão do meio
    perigos: [{ x: 1650, w: 82 }, { x: 3150, w: 82 }, { x: 4600, w: 82 }, { x: 5800, w: 82 }, { x: 6950, w: 82 }, { x: 7960, w: 82 }],
    controles: [80, 4250, 8300],
    inimigos: [
      { tipo: 'mao', x: 950, vida: 20 }, { tipo: 'mao', x: 2050, vida: 20 }, { tipo: 'mao', x: 3000, vida: 22 },
      { tipo: 'mao', x: 3450, vida: 22 }, { tipo: 'mao', x: 4850, vida: 24 }, { tipo: 'mao', x: 5600, vida: 24 },
      { tipo: 'mao', x: 6150, vida: 26 }, { tipo: 'mao', x: 7250, vida: 26 }, { tipo: 'mao', x: 8150, vida: 28 },
    ],
    arena: { x0: 8640, x1: 9600 },
    gatilhoChefe: 8780,
    chefe: {
      tipo: 'fobetor',
      nome: 'FOBÉTOR',
      vida: 170,
      rotuloVida: 'pesadelo',
      sprite: 'chefes/fobetor',   // arte do PixelLab (quando houver); sem ela, o jogo desenha
      resist: { agua: 1, fogo: 1, terra: 1, ar: 1, espada: 1 },
      frase: ['"Ele transforma os sonhos das pessoas', 'nos maiores pesadelos delas."'],
      dica: 'Quando ele desce para arranhar, fica ao alcance · fuja do chão que borbulha',
      dano: { dardo: 7, venenoSeg: 3, arranhao: 12, caldeirao: 14, corpo: 6 },
    },
    vitoria: {
      citacao: '"Após a intensa batalha contra o monstro vocês se recuperam e partem rumo à próxima batalha."',
      fonte: 'do caderno, página 18',
      premio: 'Pingente do Fobétor',
    },
    proximas: 'O Grifo, o Kallikántzaros... (em breve)',
  },
};
