# Jogo: prompts das imagens (sprites)

Como gerar a arte do jogo. **Desde 2026-11-08 o jogo é em pixel art ("estilo Lanterna")** e os
bonecos animados vêm do PixelLab (seção 0). O retrato pintado (seção 1.1) continua valendo para a
tela de escolha, os diálogos e o HUD. As seções 1.2 em diante são o caminho anterior, de imagens
pintadas pose a pose, e ficam como referência (os prompts do Boitatá, dos inimigos e dos fundos
serão refeitos para pixel art).

Depois de geradas, as imagens passam pela ferramenta `ferramentas/preparar_sprites.py`, que tira
o fundo, corta, iguala o tamanho e monta as folhas que o jogo usa. Enquanto uma imagem não
existe, o jogo continua com o desenho de reserva.

## 0. PixelLab: o herói em pixel art (caminho atual)

Roteiro para quem for operar o PixelLab (a pessoa ou um assistente no navegador).

### O que já existe

- Site: https://www.pixellab.ai (conta do Erick).
- Personagem já criado: **o humano**, 56×56 px, 8 direções, vista lateral (side view). Página:
  https://www.pixellab.ai/create-character/2b4a647c-6967-445a-96de-2dbff453b387
- Descrição usada na criação:

```
Teenage boy adventurer, about 16 years old, fantasy RPG hero. Short messy dark brown hair,
brown eyes, fair skin, determined friendly face. Dark navy blue short hooded cape over the
shoulders (hood down), fastened at the chest. Deep blue knee-length tunic over gray long
sleeves. Golden yellow belt with a square buckle and a hanging strap end. Brown leather
bracers on both forearms. Dark blue trousers. Tall brown leather boots with folded cuffs.
Holds a short steel sword with a simple crossguard in his right hand, pointing down.
No green on the character. Clean readable silhouette, rich colors, 16-bit detailed pixel art.
```

O capuz saiu levantado; ficou aceito (combina com o clima escuro).

### Regras para todas as animações

1. Na página do personagem: **Add Animation**.
2. **Direction: East** (olhando para a direita), só essa. O jogo espelha para a esquerda.
3. Bloco **Template motion**, modelo **Skeleton v3** (segue o esqueleto do personagem, a roupa e a
   espada mudam menos). Evitar o bloco *Free motion*, que redesenha livre e muda detalhes.
4. Quando houver campo de descrição, sempre dizer que a espada fica na mão (o PixelLab tende a
   apagar a espada em movimentos amplos).
5. Conferir o resultado antes de passar para a próxima: mesma roupa, espada na mão em todos os
   quadros. Se sair errado, gerar de novo. Mesmo com defeito, vale baixar: a ferramenta do jogo
   consegue descartar quadros ruins.

### Animações (em ordem de prioridade)

| Jogo | Onde no PixelLab | Quadros | Descrição (se houver campo) |
|---|---|---|---|
| `parado` | Movement → Idle → **Breathing Idle** | 4 | `Idle breathing, standing with the short steel sword held low in the right hand.` |
| `correr` | Movement → **Running** | **6** | `Running, holding the short steel sword in the right hand, sword always visible.` |
| `pular` | Movement → **Jump** | o padrão | `Jumping up and landing, holding the short steel sword firmly in his right hand during the whole jump, sword always visible and attached to the hand, never dropped or released.` |
| `espada` | Combat → **Cross Punch** (vira uma estocada; se a espada estiver na outra mão, **Lead Jab**) | o padrão | `Thrusting the short steel sword forward with the right hand, sword always visible and held firmly in the hand, never dropped.` |
| `poder` | Combat → **Fireball** | o padrão | `Casting a spell with the free left hand, the short steel sword stays in the right hand.` |
| `dano` | Combat → Reactions → **Taking Punch** | o padrão | `Getting hit and recoiling backward, the short steel sword stays in the right hand.` |

Com só `parado` e `correr` o jogo já funciona; o resto o motor improvisa a partir da imagem parada.

### Baixar e salvar

- Em cada animação: **Download/Export** em **PNG** (spritesheet ou quadros soltos), com fundo
  transparente. Se der, baixar também o GIF, que ajuda a conferir o ritmo.
- Nomes (pode ficar na pasta Downloads; o Erick ou o Claude movem para o projeto):

```
parado_folha.png
correr_folha.png
pular_folha.png
espada_folha.png
poder_folha.png
dano_folha.png
```

- Destino final no projeto: `img/sprites/herois/humano/`. Se o PixelLab exportar um .zip ou
  nomes diferentes, deixar como veio e avisar; a ferramenta é ajustada ao formato.

## Regras para todas as imagens

1. **Vista de lado, virado para a direita.** O jogo espelha para a esquerda.
2. **Fundo de cor lisa verde-limão (#00FF00)**, sem sombra no chão, sem cenário. Se o personagem
   tiver verde (ex.: o Leprechaun), use fundo magenta (#FF00FF). A ferramenta detecta a cor
   sozinha.
3. **Corpo inteiro, sem cortar os pés**, com uma margem livre em volta.
4. **Sem texto, sem moldura, sem marca d'água.**
5. **Um personagem por imagem.** Se a IA só fizer várias poses juntas, tudo bem: recorte cada
   pose numa imagem separada antes de salvar.
6. **Sempre anexar a imagem de referência** (o retrato oficial) ao pedir as poses, com a frase
   "mesmo personagem, mesma roupa, mesmas cores".

**Bloco de estilo** (já vem dentro de cada prompt das seções 1 a 4; fica aqui só como referência):

```
Style: 2D side-scrolling video game character art, fantasy RPG, semi-realistic hand-painted look
with clean readable silhouette, rich colors, soft rim light, consistent proportions. Full body,
side view facing right, centered, plain solid #00FF00 green background, no shadow, no ground,
no text, no frame.
```

## Se a IA "viajar" (mudar roupa, rosto ou cores)

Manter o mesmo personagem em várias poses é a parte mais difícil para qualquer IA de imagem. Por
isso o jogo foi preparado para precisar de pouco.

**Caminho mínimo: uma imagem só.** Com apenas o `parado_1` (pode ser o próprio retrato), o jogo
já anima o herói sozinho: inclina para a frente ao correr, quica, estica no pulo, gira no golpe
de espada e recua ao levar dano. A espada e o poder têm efeitos próprios. Cada pose de verdade
que chegar depois substitui a animação feita pelo jogo. Ordem sugerida: `parado`, `correr` (2 ou
4 quadros), `pular`, `espada` e o resto.

**Técnicas que ajudam mais que trocar de IA:**

1. **Todas as poses numa imagem só.** Dentro da mesma imagem a IA mantém o personagem igual com
   muito mais facilidade. Salve como `correr_folha.png` (os quadros da corrida lado a lado) ou
   `poses_folha.png` (as 11 poses na ordem da tabela 1.2). A ferramenta recorta cada pose sozinha
   e mantém o tamanho de uma em relação à outra.
2. **Editar em vez de gerar de novo.** Parta sempre da imagem aprovada e peça uma mudança por vez:
   "mantenha tudo igual, mude só as pernas para a posição de corrida".
3. **Conversa nova quando a IA começar a errar.** Ela "lembra" dos erros anteriores; anexe de
   novo o retrato e recomece.

Prompt da folha de corrida (com o retrato anexado):

```
Same character as the reference image, same outfit, colors and proportions. Sprite sheet of a
4-frame running cycle in a single row, side view facing right, evenly spaced with empty space
between frames, all frames the same size, full body, plain solid #00FF00 green background,
no text, no numbers, no shadows.
```

**Qual IA usar:**

- **ChatGPT (imagens):** a primeira indicação. É o que melhor segue a imagem anexada e edita só o
  que foi pedido. Também faz fundo transparente (aí nem precisa do verde).
- **Gemini:** edita bem, mas tende a trocar detalhes. Se continuar nele, use sempre a técnica 2
  (editar a última imagem boa) e a 3 (conversa nova quando desandar).
- **Ferramentas feitas para jogos:** Scenario e Leonardo (com referência de personagem) mantêm o
  personagem mais estável, mas cobram e dão mais trabalho no começo. O PixelLab gera a animação
  de caminhada pronta, mas em pixel art, o que mudaria o estilo do jogo.

## Onde salvar

Salve no PC, dentro da pasta do projeto, com estes nomes (minúsculos, sem acento):

```
img/sprites/herois/humano/retrato.png      (referência das poses e imagem da tela de escolha de herói)
img/sprites/herois/humano/parado_1.png
img/sprites/herois/humano/correr_1.png ... correr_4.png
img/sprites/herois/humano/pular_1.png
img/sprites/herois/humano/cair_1.png
img/sprites/herois/humano/espada_1.png, espada_2.png
img/sprites/herois/humano/poder_1.png
img/sprites/herois/humano/dano_1.png
img/sprites/herois/humano/correr_folha.png ou poses_folha.png   (opcional: várias poses numa imagem)
img/sprites/chefes/boitata/cabeca.png, gomo.png, rabo.png
img/sprites/inimigos/brasa/andar_folha.png      (ou andar_1.png e andar_2.png)
img/sprites/inimigos/vagalume/voar_folha.png    (ou voar_1.png e voar_2.png)
img/sprites/fundos/boitata/ceu.png, longe.png, perto.png, chao.png
```

Depois é só me avisar (ou rodar `python ferramentas/preparar_sprites.py` e publicar). Não precisa
gerar tudo de uma vez: cada item que chega já aparece no jogo.

## Kit de arte de uma fase (padrão desde o Boitatá, registrado em 2026-11-20)

Toda fase nova recebe o mesmo kit da floresta do Boitatá, para ter o mesmo nível de arte. O Claude
escreve os prompts (uma seção por fase neste arquivo); o Erick gera e salva; o Claude roda a
ferramenta, confere no jogo, ajusta e publica.

| Peça | IA | Formato | Salvar em `img/sprites/...` |
|---|---|---|---|
| Céu | Gemini | 16:9 | `fundos/<fase>/ceu` |
| Morros distantes | Gemini | 21:9, fundo de chroma | `fundos/<fase>/longe` |
| Cenário de perto | Gemini | 21:9, fundo de chroma | `fundos/<fase>/perto` |
| Chão (textura) | Gemini | 1:1 | `fundos/<fase>/chao` |
| Árvore: tronco, raiz, galho (e copa, se tiver) | Gemini | 1:3, 2:1, 4:1 (3:2) | `fundos/<fase>/arvore_*` |
| Chefe | PixelLab (Sidescroller, East) | animações em folha | `chefes/<chefe>/` |
| Inimigos | PixelLab (Sidescroller, East, 32 px) | animações em folha | `inimigos/<nome>/` |
| Prêmio do chefe | PixelLab ou Gemini | 64×64 | `objetos/pingente/<fase>.png` |

**Regras que fizeram a floresta dar certo:**

1. **Peças paradas no Gemini, em estilo pintado.** A ferramenta transforma em pixel art (cada pixel
   da arte vira 2×2 na tela, até 32 cores). Não precisa pedir pixel art ao Gemini.
2. **Personagens e animações no PixelLab**, sempre Sidescroller, direção East.
3. **Cada camada é uma imagem separada**, emendando nas laterais (o jogo repete na horizontal). Se a
   emenda não ficar perfeita, mande assim mesmo: o Claude ajusta.
4. **Cor do fundo de recorte (chroma):** verde-limão `#00FF00`, **exceto quando a arte tem verde**
   (pasto, folhas, capim): aí magenta `#FF00FF`. Com fundo verde, a ferramenta apaga todo o verde
   que sobra na imagem (bom para a floresta queimada, péssimo para o pasto).
5. **Começar pelo céu e usar a pintura do local** (`web/locais/NN-....jpg`) como referência de cores.
   (Conferir antes se a hora do dia da pintura bate com a do caderno: a do pasto era pôr do sol e a
   fase é de tarde; ver 4.14.)
   Depois, anexar o céu aprovado em cada camada seguinte ("same palette and light as the attached
   image"), e anexar o tronco aprovado na raiz, no galho e na copa ("same bark, same colors").
6. **Uma conversa nova no Gemini quando ele começar a errar**, anexando de novo as referências.
7. **Originais em JPG servem** (é o que o Gemini baixa). O nome do arquivo é o da tabela, em
   minúsculas, sem acento.
8. Mandar ao Claude assim que cada peça for salva: ela já entra no lugar do desenho do jogo.

---

## 0.1 Os 4 heróis da mesa (2026-11-28)

Pedido do Erick: os heróis do jogo passam a ser os personagens da mesa da Milena, com o visual das
fichas (`mesa/fichas.js` e os avatares em `mesa/retratos/`). Os dados já estão em `jogo/dados/herois.js`.
Cada herói precisa de duas coisas:

1. **Retrato do cartão** (Gemini ou ChatGPT, pintado como o do humano). **Anexar o avatar da mesa**
   (`mesa/retratos/<nome>-ia.jpg`) para manter o rosto. Salvar em `img/sprites/herois/<pasta>/retrato.png`.
   Só com o retrato o cartão já deixa de ser silhueta.
2. **Boneco no PixelLab** (Create Character, 56 px, vista lateral, como o humano; animações da tabela da
   seção 0, trocando "short steel sword" pela arma de cada um). Salvar em `img/sprites/herois/<pasta>/`.
   Com `parado` e `correr` o herói já pode ser liberado na escolha.

| Herói | Pasta | Signo · elemento | Arma no jogo | Avatar para anexar |
|---|---|---|---|---|
| Sam Seixeira (o humano) | `humano` (substitui o encapuzado) | sem constelação | faca de combate | `mateus-ia.jpg` |
| Jane Vorhood | `jane` | Áries · Água | adaga de gelo | `joao-ia.jpg` |
| Angi Momobami | `angi` | Sagitário · Fogo | espada (o fogo é o poder) | `bia-ia.jpg` |
| José Carlos | `jose` | Capricórnio · Terra | os punhos (enfaixados) | `miguel-ia.jpg` |

**Começo comum dos retratos** (colar antes da descrição de cada um, com o avatar anexado):

```
Create an image. Full-body character art for the hero selection screen of a 2D fantasy RPG
platformer. Same face, hair and colors as the attached portrait. Semi-realistic hand-painted look,
clean readable silhouette, rich colors, soft rim light. Standing in a confident relaxed pose,
three-quarter view, whole body visible from head to boots with free space around, centered, plain
solid #00FF00 green background, no shadow, no ground, no text, no frame. No green on the character.
```

**Sam Seixeira** (anexar `mesa/retratos/mateus-ia.jpg`):

```
The character is Sam Seixeira, a 30-year-old man, ordinary human with no magic marks: short messy
orange-red hair, yellow-green eyes, light freckles, a relaxed half smile. White ribbed turtleneck
sweater under an open black jacket, dark grey trousers, black boots, a simple dark belt with a combat
knife in a sheath. Light on his feet, like a stealthy street fighter.
```

**Jane Vorhood** (anexar `mesa/retratos/joao-ia.jpg`):

```
The character is Jane Vorhood, a kind 82-year-old woman, small and slightly hunched but lively: big
voluminous curly brown hair with a small bun on top, gentle wrinkles, eyes closed in a peaceful happy
smile, rosy cheeks. Pink blouse with a white collar, a long soft lilac skirt, a light knitted shawl,
comfortable brown shoes. She holds a small dagger made of clear blue ice, and a few drops of water
float around her hand. Sweet grandmother look, with a hint of hidden power.
```

**Angi Momobami** (anexar `mesa/retratos/bia-ia.jpg`):

```
The character is Angi Momobami, a 25-year-old woman: long straight black hair with blunt bangs,
striking red eyes, calm confident slight smile. Dark blue high-collared jacket with a small embroidered
symbol on the chest over a black top, dark fitted trousers, tall black boots, a small field medic
pouch on the belt. She holds a slim sword whose blade glows faintly orange like embers, and a golden
bow is slung across her back.
```

**José Carlos** (anexar `mesa/retratos/miguel-ia.jpg`):

```
The character is José Carlos, a mysterious 27-year-old man: a deep hood of rough dark brown cloth
casts a heavy shadow over the upper half of his face, his eyes completely hidden in darkness, only a
strong jaw with short dark stubble visible. Broad athletic build, a weathered sleeveless traveler's
cloak over a simple dark tunic, bare muscular arms with hands wrapped in worn cloth bandages, a
leather strap of a survival pack across the chest, a cord necklace with a small rough stone pendant,
dark trousers and worn boots. No weapon: he fights with his fists.
```

**PixelLab: descrição de cada personagem** (Create Character, 56 px, side view, como o humano):

```
Sam Seixeira: Young adult man, 30, fantasy RPG hero. Short messy orange-red hair, light freckles,
relaxed confident face. White ribbed turtleneck sweater under an open black jacket, dark grey
trousers, black boots, dark belt. Holds a short combat knife in his right hand, pointing down.
No green on the character. Clean readable silhouette, rich colors, 16-bit detailed pixel art.
```

```
Jane Vorhood: Kind old woman, 82, fantasy RPG hero, small and lively. Big voluminous curly brown
hair with a small bun on top, eyes closed with a happy smile, rosy cheeks. Pink blouse with a white
collar, long lilac skirt, light knitted shawl, brown shoes. Holds a small clear blue ice dagger in
her right hand. No green on the character. Clean readable silhouette, rich colors, 16-bit detailed
pixel art.
```

```
Angi Momobami: Young woman, 25, fantasy RPG hero. Long straight black hair with blunt bangs, red
eyes. Dark blue high-collared jacket over a black top, dark trousers, tall black boots, small pouch
on the belt, golden bow on her back. Holds a slim sword with a faint orange ember glow in her right
hand, pointing down. No green on the character. Clean readable silhouette, rich colors, 16-bit
detailed pixel art.
```

```
José Carlos: Strong young man, 27, fantasy RPG hero. Deep rough dark brown hood shadowing his eyes,
short dark stubble. Sleeveless weathered brown cloak over a dark tunic, bare muscular arms, hands
wrapped in cloth bandages, survival pack strap across the chest, small stone pendant, dark trousers,
worn boots. No weapon, fists ready. No green on the character. Clean readable silhouette, rich
colors, 16-bit detailed pixel art.
```

Animações: a tabela da seção 0, trocando a arma no texto. Para o José Carlos, `espada` vira soco:
Combat → **Cross Punch** com `Punching forward hard with the bandaged right fist.`; nas outras, tirar a
frase da espada. Para a Jane, a arma é `small ice dagger`; para o Sam, `short combat knife`; para a
Angi, `slim ember sword`.

## 1. O herói: "o humano"

O humano é o 4º jogador: o "normal", sem constelação e sem atributo forte, com a jogabilidade
mais difícil (na história, é o Câncer escondido). Ele é o primeiro a ganhar imagens porque já
está no jogo. Mais adiante os 3 heróis com constelação terão o seu conjunto, com as mesmas poses.

Cada bloco abaixo é um prompt **completo**: copie o bloco inteiro e cole numa mensagem só. Nos
prompts de pose, **anexe o retrato oficial** na mesma mensagem.

### 1.1 Retrato oficial (fazer primeiro)

Gere de 3 a 5 versões e escolham a preferida. Ela vira a referência de todas as poses. Salvar
como `retrato.png` (e, se quiserem, uma cópia como `parado_1.png`: só com ela o herói já anda).

```
Create an image. An original young adventurer, about 16 years old, ordinary human with no magic
marks. Short messy dark brown hair, determined friendly face. Wears a simple deep blue tunic with
a golden belt, a darker navy short cape, brown leather boots and bracers, and carries a short
steel sword. No green anywhere on the character. Standing in a relaxed neutral pose.

Style: 2D side-scrolling video game character art, fantasy RPG, semi-realistic hand-painted look
with clean readable silhouette, rich colors, soft rim light, consistent proportions. Full body,
side view facing right, centered, plain solid #00FF00 green background, no shadow, no ground,
no text, no frame.
```

### 1.2 Corrida numa folha só (recomendado)

Salvar como `correr_folha.png`. A ferramenta recorta os 4 quadros.

```
Create an image. Same character as the attached reference image, same outfit, colors and
proportions, same art style. Sprite sheet of a 4-frame running cycle in a single row:
frame 1 right leg forward, frame 2 legs passing under the body, frame 3 left leg forward,
frame 4 legs passing under the body with the other arm forward. Evenly spaced with empty space
between frames, all frames the same size, cape flowing behind.
Full body, side view facing right, centered, plain solid #00FF00 green background, no shadow,
no ground, no text, no frame. No numbers.
```

### 1.3 Poses, uma por imagem

**`parado_1.png`**

```
Create an image. Same character as the attached reference image, same outfit, colors and
proportions, same art style.
Idle stance, standing, sword held low in the right hand, slight breathing posture.
Full body, side view facing right, centered, plain solid #00FF00 green background, no shadow,
no ground, no text, no frame.
```

**`pular_1.png`**

```
Create an image. Same character as the attached reference image, same outfit, colors and
proportions, same art style.
Jumping upward, knees bent, one arm raised, cape trailing down.
Full body, side view facing right, centered, plain solid #00FF00 green background, no shadow,
no ground, no text, no frame.
```

**`cair_1.png`**

```
Create an image. Same character as the attached reference image, same outfit, colors and
proportions, same art style.
Falling down, legs slightly apart preparing to land, arms out for balance, cape lifted up.
Full body, side view facing right, centered, plain solid #00FF00 green background, no shadow,
no ground, no text, no frame.
```

**`espada_1.png`**

```
Create an image. Same character as the attached reference image, same outfit, colors and
proportions, same art style.
Sword attack wind-up, sword raised behind the head, body twisted back.
Full body, side view facing right, centered, plain solid #00FF00 green background, no shadow,
no ground, no text, no frame.
```

**`espada_2.png`**

```
Create an image. Same character as the attached reference image, same outfit, colors and
proportions, same art style.
Sword slash finished, arm fully extended forward, sword horizontal in front, lunging.
Full body, side view facing right, centered, plain solid #00FF00 green background, no shadow,
no ground, no text, no frame.
```

**`poder_1.png`**

```
Create an image. Same character as the attached reference image, same outfit, colors and
proportions, same art style.
Casting a spell, free hand stretched forward with open palm, glowing light in the palm.
Full body, side view facing right, centered, plain solid #00FF00 green background, no shadow,
no ground, no text, no frame.
```

**`dano_1.png`** (opcional: o jogo já faz o recuo sozinho; é a pose que menos aparece)

```
Create an image. Same character as the attached reference image, same outfit, colors and
proportions, same art style.
Getting hit, recoiling backward, eyes shut, arms up defensively.
Full body, side view facing right, centered, plain solid #00FF00 green background, no shadow,
no ground, no text, no frame.
```

Se não usar a folha de corrida, dá para gerar os quadros soltos (`correr_1` a `correr_4`) com o
mesmo modelo, trocando a pose pela descrição de cada quadro da seção 1.2.

**Dicas:** se uma pose sair com outra roupa ou outra cor, descarte e gere de novo. Se ficar quase
certa, peça "mesma imagem, mas com a capa azul-marinho" em vez de começar do zero.

---

## 2. Boitatá em 3 partes (Gemini)

O jogo monta a cobra: uma cabeça, vários gomos iguais (que diminuem até o rabo) e a ponta do rabo,
seguindo a cabeça como um trem. As chamas que dançam por cima e a luz são do próprio jogo, então
as peças podem ter só brasas e rachaduras brilhando. Peças paradas: Gemini, e a ferramenta
pixeliza. Gerar a cabeça primeiro e anexar nos pedidos do gomo e do rabo, para as cores baterem.
Salvar em `img/sprites/chefes/boitata/`.

**`cabeca.png`** (1:1)

```
Create an image. The HEAD of the Boitatá, a giant serpent made of living fire from Brazilian
folklore, for a dark fantasy 2D side-scrolling game boss. Side view, facing right. Charred
black-red scaly skin cracked with glowing orange and yellow lava lines, two huge bright burning
eyes like hot coals, mouth slightly open showing sharp ember fangs and a glowing throat, small
flames along the top of the head. Only the head, cut cleanly at the neck on the left side. Plain
solid #00FF00 green background, no shadow, no text, no frame. Painterly 2D game art style. Square
image, aspect ratio 1:1.
```

**`gomo.png`** (1:1, com a cabeça anexada)

```
Create an image. One single round body segment of the same fire serpent as the attached head, like
a thick slice of its body seen from the side: almost circular, charred black-red scales with
glowing orange lava cracks, same colors as the attached head, small embers on top. No head, no
tail, no other segments. Centered, plain solid #00FF00 green background, no shadow, no text.
Painterly 2D game art style. Square image, aspect ratio 1:1.
```

**`rabo.png`** (1:1, com a cabeça anexada)

```
Create an image. The tail tip of the same fire serpent as the attached head: a short piece of body
that tapers to a burning point, pointing LEFT, charred black-red scales with glowing lava cracks,
the very tip turning into a small flame. Same colors as the attached head. Side view, centered,
plain solid #00FF00 green background, no shadow, no text. Painterly 2D game art style. Square
image, aspect ratio 1:1.
```

**Opcional, `cabeca_ataque.png`** (com a cabeça anexada): a mesma cabeça com a boca bem aberta,
para a mordida e a bola de fogo.

```
Create an image. The exact same serpent head as the attached image, same size, same angle and same
colors, but with the mouth WIDE open in an attack roar, fangs fully visible and a bright fireball
glowing deep in the throat. Side view, facing right, plain solid #00FF00 green background, no
shadow, no text. Painterly 2D game art style. Square image, aspect ratio 1:1.
```

### 2.1 Boitatá no PixelLab (pixel art nativo, mais nítido)

A versão do Gemini, reduzida para pixel art, ficou borrada. No PixelLab as peças já nascem em
pixel art. Usar a geração de **imagem** (não "Create Character"): são peças paradas, o jogo é que
mexe a cobra. Fundo **transparente**, vista lateral. Salvar os PNG em `img/sprites/chefes/boitata/`
com os nomes abaixo (a ferramenta usa como vieram, sem reduzir).

**`cabeca.png`** (64×64)

```
Head of a giant fire serpent boss (Boitata from Brazilian folklore), side view facing right,
charred black and dark red scales with glowing orange lava cracks, big burning yellow eye, mouth
slightly open with sharp fangs, small flames on top of the head, cut at the neck on the left.
Dark fantasy, 16-bit detailed pixel art, black outline, transparent background.
```

**`cabeca_ataque.png`** (64×64, usar a cabeça como referência/inpainting se der)

```
Same fire serpent head, side view facing right, mouth wide open roaring, fangs visible, bright
fireball glowing in the throat. 16-bit detailed pixel art, black outline, transparent background.
```

**`gomo.png`** (32×32)

```
One round body segment of the same fire serpent seen from the side, solid and filled (not a ring),
charred black and dark red scales with glowing orange lava cracks, small embers on top.
16-bit detailed pixel art, black outline, transparent background.
```

**`rabo.png`** (32×32)

```
Tail tip of the same fire serpent, side view, tapering to a burning point that points LEFT,
charred black and dark red scales with glowing lava cracks, the tip turning into a small flame.
16-bit detailed pixel art, black outline, transparent background.
```

### 2.3 Boitatá versão 4: cobra de verdade (costas de lava, barriga clara) — 2026-11-14

Desde 2026-11-13 o Boitatá é uma cobra imensa que entra e sai da terra; o movimento é do código.
O Erick achou na internet uma cobra em pixel art mais próxima do que imagina (pescoço em S saindo
de voltas no chão, barriga clara em placas, cabeça de cobra com a boca aberta). Como a imagem é
da internet, **não subir a imagem no PixelLab**: usar só os textos abaixo, que descrevem o
estilo. Mudança em relação à versão 3: a barriga fica clara (creme/areia, em placas), e só as
costas têm as escamas carvão com rachaduras de lava. Fogo e faíscas na cabeça **não** vão no
desenho (o jogo anima por cima).

Geração de **imagem** no PixelLab, fundo transparente, vista lateral. Fazer primeiro a cobra
inteira (A): ela é a referência de estilo para as outras (B, C, D), que podem usá-la como
"style/reference image" dentro do PixelLab. Salvar em `img/sprites/chefes/boitata/` com os nomes
abaixo (as versões anteriores vão para `originais/` com prefixo `v3_`; o Claude adapta a
ferramenta para a faixa nova).

**A. `cobra_inteira.png`** (o maior tamanho disponível, ideal 128×128 ou mais)

```
Giant fire serpent boss (Boitata from Brazilian folklore), full body, side view facing left.
The body rests on the ground in a thick coil, the neck rises in a tall S curve and the head is
raised high, mouth wide open hissing with sharp fangs and a forked tongue, the thin tail curls
out on the ground at the left. Back and sides: charred black and very dark red scales with
glowing orange and yellow lava cracks between the scales. Belly: smooth pale cream and sand
colored ventral plates in wide horizontal bands, clearly separated from the back, running along
the whole underside of the neck and body. Burning yellow eye. No flames, no smoke, no sparks
around it. Dark fantasy boss, 16-bit detailed pixel art, clean black outline, transparent
background.
```

**B. `faixa_corpo.png`** (largo: 128×48 se der; senão 128×128 com a faixa atravessando o meio)

```
A straight horizontal section of the same fire serpent body, seen from the side, crossing the
whole image from the left edge to the right edge with no ends (seamless, tileable left to
right). Top half: charred black and very dark red scales with glowing orange lava cracks. Bottom
quarter: pale cream and sand colored belly plates in vertical bands. Same thickness along the
whole length. 16-bit detailed pixel art, black outline only on the top and bottom edges,
transparent background.
```

**C. `cabeca.png`** (64×64)

```
Head of the same fire serpent, side view facing right, mouth closed, flat snake skull with a
strong jaw line, burning yellow eye, charred black and dark red scales with glowing orange lava
cracks on top, pale cream belly plates under the jaw and throat. Cut at the neck on the left
edge. No flames, no sparks. 16-bit detailed pixel art, black outline, transparent background.
```

**D. `cabeca_ataque.png`** (64×64; usar a C como referência)

```
Same fire serpent head, side view facing right, mouth wide open hissing, long curved fangs,
forked tongue out, glowing orange fire deep in the throat, pale cream belly plates under the
jaw. Cut at the neck on the left edge. No flames outside the mouth, no sparks. 16-bit detailed
pixel art, black outline, transparent background.
```

**Resultado (2026-11-14):** gerado e em uso no jogo. Escolhidas a cabeça fechada e a aberta da
1ª linha e 1ª coluna e a faixa de baixo à esquerda (contorno dos dois lados). O PixelLab fez as
cabeças como busto virado para a esquerda; o Claude espelhou e a ferramenta mede o pescoço.

Conferir antes de seguir: a barriga clara e as costas de lava bem separadas, a mesma cor de
escama nas quatro imagens, e a faixa B sem pontas (deve emendar consigo mesma).

Depois, se o visual for aprovado: animações curtas da cabeça no PixelLab (tipo **Custom**,
câmera **Sidescroller**, direção **East**, criado a partir da C): `sibilar` (língua entrando e
saindo, 4 quadros) e `morder` (boca abrindo e fechando, 4 a 6 quadros).

### 2.4 Rolo do corpo em 2 camadas (pescoço saindo do meio do rolo) — 2026-11-14

Decisão do Erick: o rolo vira desenho fixo (some com as frestas pretas do rolo montado por gomos) e
o pescoço sai **do meio** do rolo, como num desenho de cobra enrolada: a volta de cima passa na
frente do começo do pescoço. O jogo desenha: camada de trás (o rolo inteiro) → pescoço (corrente que
se mexe, com a base escondida dentro do rolo) → camada da frente (só o pedaço da volta de cima que
passa na frente do pescoço). O rabo também é do jogo (nasce atrás da volta de baixo).

PixelLab, geração de **imagem**, o maior tamanho disponível (256×256 se der), fundo transparente.
Usar a `originais/v4_cobra_inteira.png` como referência de estilo (é arte nossa).

```
Giant fire serpent body coiled in a tall round pile, seen from the side: three thick coils stacked
on the ground, the lowest coil the widest and thickest, each coil above a little smaller. The neck
rises from the CENTER of the pile: it comes up from inside, behind the top coil (the top coil passes
in front of the base of the neck), and is cut off flat a short distance above the pile (no head, no
upper neck). No tail visible: the body ends hidden inside the pile. Back and sides: charred black and
very dark red scales with glowing orange lava cracks. Pale cream belly plates only on the lower edge
of each coil and on the front of the neck stub. No flames, no smoke, no sparks. Dark fantasy boss,
16-bit detailed pixel art, clean black outline, transparent background.
```

Depois, no Pixelorama (ou o Claude faz): duplicar a camada; na cópia apagar tudo menos o pedaço
da volta de cima que fica **na frente** do toco do pescoço. Exportar as duas do mesmo tamanho:
`img/sprites/chefes/boitata/rolo_tras.png` (o rolo inteiro, pode ficar com o toco do pescoço; o jogo
cobre) e `rolo_frente.png` (só o pedaço da frente, o resto transparente).

### 2.2 Boitatá enrolado: o corpo (PixelLab, opcional)

Desde 2026-11-08 o Boitatá fica enrolado no lado direito da arena (1/3 da tela) e só a cabeça
ataca. Sem esta imagem, o jogo monta o rolo com os gomos em espiral. Com ela, o rolo fica bem mais
bonito. Geração de imagem no PixelLab, **o maior tamanho disponível** (ideal 128×128 ou mais),
fundo transparente. Salvar como `img/sprites/chefes/boitata/corpo.png`.

```
Giant fire serpent body coiled on itself in a big round pile, seen from the side, three thick
coils stacked on the ground, the neck rising from the top center and cut short (no head),
charred black and dark red scales with glowing orange lava cracks, small flames and embers on top
of the coils. Dark fantasy boss, 16-bit detailed pixel art, black outline, transparent background.
```

---

## 3. Inimigos pequenos

Os dois quadros de cada um vêm numa imagem só:

**`inimigos/brasa/andar_folha.png`**

```
Create an image. Small original fire creature for a 2D platform game, cute but mischievous,
painterly fantasy RPG style, isolated, side view facing right, plain solid #00FF00 green
background, no shadow, no text, no frame.
A living flame blob with two dark eyes and tiny feet. Sprite sheet of 2 walking frames in a
single row with empty space between them: left foot forward, then right foot forward with the
flame leaning the other way. Same size in both frames, no numbers.
```

**`inimigos/vagalume/voar_folha.png`**

```
Create an image. Small original fire creature for a 2D platform game, cute but mischievous,
painterly fantasy RPG style, isolated, side view facing right, plain solid #00FF00 green
background, no shadow, no text, no frame.
A glowing fire firefly with a bright ember body and translucent wings. Sprite sheet of 2 flying
frames in a single row with empty space between them: wings raised up, then wings lowered
down. Same size in both frames, no numbers.
```

---

## 4. Fundo da floresta incendiada (3 camadas e o chão)

Os fundos podem ser gerados em qualquer IA de imagem (ChatGPT, Gemini), até em estilo pintado: a
ferramenta transforma em pixel art (grade de 2×2, 32 cores). Feito para a floresta em 2026-11-08.

As camadas ficam uma na frente da outra e andam em velocidades diferentes, o que dá
profundidade. Precisam **emendar nas laterais** (a borda direita continua na esquerda), porque o
jogo repete a imagem. Se a emenda não ficar perfeita, me mandem assim mesmo que eu ajusto.

**`fundos/boitata/ceu.png`** (16:9)

```
Create an image. 2D side-scrolling game background layer, burned dead forest at dusk, smoky
orange and purple atmosphere, painterly style matching a fantasy RPG, seamless horizontally
tileable (the left and right edges must match), no characters, no text.
Wide 16:9 image. Only the SKY: smoky dusk gradient from deep purple at the top to burning
orange near the horizon, a large pale ember-colored moon, drifting ash. No trees, no ground.
```

**`fundos/boitata/longe.png`** (21:9)

```
Create an image. 2D side-scrolling game background layer, burned dead forest at dusk, smoky
orange and purple atmosphere, painterly style matching a fantasy RPG, seamless horizontally
tileable (the left and right edges must match), no characters, no text.
Very wide 21:9 image. Only DISTANT burned tree silhouettes and low hills, dark purple-brown,
flat bottom edge, on a plain solid #00FF00 green background (the sky area must be pure green).
```

**`fundos/boitata/perto.png`** (21:9)

```
Create an image. 2D side-scrolling game background layer, burned dead forest at dusk, smoky
orange and purple atmosphere, painterly style matching a fantasy RPG, seamless horizontally
tileable (the left and right edges must match), no characters, no text.
Very wide 21:9 image. Only a few CLOSER burned tree trunks with broken branches and faint
glowing embers, sparse with big gaps, flat bottom edge, on a plain solid #00FF00 green background.
```

**`fundos/boitata/chao.png`** (1:1)

```
Create an image. 2D side-scrolling game background layer, burned dead forest at dusk, smoky
orange and purple atmosphere, painterly style matching a fantasy RPG, seamless horizontally
tileable (the left and right edges must match), no characters, no text.
Square 1:1 seamless tileable texture of burnt dark soil and ash with tiny glowing embers, seen
from the side, the top edge slightly lighter like an ash crust.
```

---

## 4.1 Árvores das plataformas (3 peças)

Desde 2026-11-08 não há plataformas soltas: toda plataforma é um galho de uma árvore grande. Como
cada tela tem galhos em alturas e larguras diferentes, a árvore vem em 3 peças que o jogo monta
sozinho: o **tronco** (repetido na vertical até a altura que precisar), a **raiz** (a base) e o
**galho** (esticado até a largura da plataforma e espelhado quando vai para a esquerda). Pode
gerar no Gemini ou no ChatGPT, em estilo pintado: a ferramenta transforma em pixel art.

Salvar em `img/sprites/fundos/boitata/` com estes nomes:

**`arvore_tronco.png`** (vertical, 1:3)

```
Create an image. A straight vertical section of a huge old burned tree trunk from a dark fantasy
forest, charred black-brown bark with deep vertical grooves, a few knots and thin glowing orange
ember cracks. Only the middle of the trunk: no roots, no branches, no top. The top and bottom
edges must match so the image can be repeated vertically (seamless vertical tile). Side view,
straight and centered, plain solid #00FF00 green background on both sides, no shadow, no text.
Painterly 2D game art style. Tall portrait image, aspect ratio 1:3.
```

**`arvore_raiz.png`** (horizontal, 2:1)

```
Create an image. The base of the same huge burned tree trunk with thick roots spreading to both
sides and gripping the ground, charred black-brown bark, faint glowing ember cracks. The trunk is
cut straight at the top (it continues upward in the game) and has the same width as the trunk
section. Side view, centered, plain solid #00FF00 green background, no ground, no shadow, no text.
Painterly 2D game art style. Wide image, aspect ratio 2:1.
```

**`arvore_galho.png`** (bem largo, 4:1)

```
Create an image. One thick horizontal branch of the same burned tree, growing from the left edge
of the image to the right, where it ends in a broken tip. The TOP of the branch must be flat and
straight like a walkable ledge, with nothing sticking up above it. A few small dry twigs and
hanging roots only BELOW the branch. Charred black-brown bark, faint ember cracks. Side view,
plain solid #00FF00 green background, no leaves, no shadow, no text. Painterly 2D game art style.
Very wide image, aspect ratio 4:1.
```

Dicas: anexe o tronco aprovado nos pedidos da raiz e do galho ("same bark, same colors as the
attached trunk"). Se o galho vier com algo saindo para cima, me mande assim mesmo: eu corto.

## 4.2 Ponto de controle: o Altar da Constelação

Ideia original com o clima de "lugar seguro" dos jogos de ação sombrios (luz dourada calma,
faíscas subindo), sem copiar nenhum: uma espada antiga cravada numa pedra com uma constelação
gravada. Duas imagens; o jogo faz a tremulação, as faíscas e a luz. Salvar em
`img/sprites/objetos/altar/`.

**`apagada.png`** (1:1)

```
Create an image. An original ancient checkpoint shrine for a dark fantasy 2D side-scrolling game:
an old straight sword with a worn crossguard plunged vertically into a small round mound of grey
ash and cracked stone. The stone base has faint carved star symbols connected by thin lines, like
a constellation, dark and cold. A few dead embers in the ash, no flame, no glow. Side view,
centered, full object visible, plain solid #00FF00 green background, no shadow, no ground, no
text. Painterly 2D game art style, dark burned forest mood. Square image, aspect ratio 1:1.
```

**`acesa.png`** (1:1, com a apagada anexada)

```
Create an image. The exact same sword shrine as the attached image, same shape, same position and
same size, but now awakened: a soft calm golden flame wraps around the base of the sword, warm
golden light rises along the blade, the carved constellation stars on the stone glow bright gold,
and small golden sparks float upward. Peaceful and sacred feeling, not aggressive fire. Side
view, centered, plain solid #00FF00 green background, no shadow, no ground, no text. Painterly 2D
game art style. Square image, aspect ratio 1:1.
```

## 4.3 Mapa do mundo espiritual (tela de seleção de local)

Uma imagem só, 16:9, sem nenhum texto (os nomes, marcadores e cadeados são do jogo). Os locais
seguem a ordem da história, num caminho que sai do canto de baixo à esquerda e termina no Olimpo,
no alto à direita. A IA não vai acertar as posições exatas; depois eu ajusto os marcadores em
`jogo/dados/mapa.js` para caírem em cima de cada lugar. Salvar como `img/sprites/mapa/mundo.png`.

```
Create an image. An original illustrated fantasy world map of a mysterious spirit world, seen from
above at a slight angle, dark and atmospheric like a night journey, painterly 2D game art. A
winding dirt path crosses the whole map from the bottom-left corner to the top-right corner and
connects these places, in this order:
1. bottom-left: a misty enchanted forest with a glowing swirling portal between giant trees;
2. a little above it, left side: a burned dead forest at the foot of a mountain, with embers;
3. bottom, center-left: a dark lake with a small spiky island in the middle;
4. center: a green pasture with a strange flying saucer hovering above it;
5. upper center-left: the entrance of a dark cave in the rocks;
6. top center: a forest clearing with a huge nest on a rock;
7. center-right: a bright meadow with a rainbow, small ponds and a cauldron of gold coins;
8. bottom-right: a lonely hill with an old sword stuck in a stone;
9. right side: ruins of an ancient Greek temple half covered by vines;
10. top-right corner: a tall mountain above the clouds with golden gates on top (Mount Olympus).
Moonlight, soft fog between the regions, small glowing lights along the path. No text, no labels,
no letters, no numbers, no compass, no frame, no characters. Wide image, aspect ratio 16:9.
```

## 4.4 Baú (Gemini) e inimigos da floresta (PixelLab)

O baú é um objeto parado com dois estados, como o altar: Gemini ou ChatGPT, e a ferramenta tira o
fundo, alinha e pixeliza. Os inimigos se mexem o tempo todo: PixelLab, tipo **Custom**, câmera
**Sidescroller**, 48 px, animações só na direção **East**.

**`objetos/bau/bau_fechado.png`** (1:1)

```
Create an image. A small old wooden treasure chest for a dark fantasy 2D side-scrolling game,
closed, dark weathered wood with tarnished gold metal bands and a round gold lock, a few scratches
and a little moss, slightly mysterious. Side view (seen from the front-side), centered, full object
visible, plain solid #00FF00 green background, no shadow, no ground, no text. Painterly 2D game art
style. Square image, aspect ratio 1:1.
```

**`objetos/bau/bau_aberto.png`** (1:1, com o fechado anexado)

```
Create an image. The exact same treasure chest as the attached image, same size, same position and
same colors, but now open: the lid is lifted back, a warm golden glow comes from inside, gold coins
and a small glowing potion are visible, a few golden sparkles float up. Side view, centered, plain
solid #00FF00 green background, no shadow, no ground, no text. Painterly 2D game art style. Square
image, aspect ratio 1:1.
```

**Brasa** (PixelLab, `inimigos/brasa/`): animações andando (4 a 6 quadros) e parada.

```
Small living flame creature, a round blob of fire with two big dark eyes and tiny stubby black
feet, cute but mischievous. Bright yellow core, orange body, red flickering edges, small sparks.
Clean readable silhouette, black outline, 16-bit detailed pixel art. Side view facing right.
```

**Vaga-lume de fogo** (PixelLab, `inimigos/vagalume/`): animação voando (4 a 6 quadros).

```
Fire firefly creature, small dark insect body with a big round glowing ember abdomen, translucent
amber wings, tiny glowing eyes, leaving little sparks. Clean readable silhouette, black outline,
16-bit detailed pixel art. Side view facing right.
```

Se o tipo Custom não animar bem a brasa, ela pode continuar desenhada pelo jogo (fogo animado no
código fica bom).

## 4.5 Placa do chefe (Gemini)

Placa de aviso antes da arena do chefe, sem palavras: o símbolo queimado na madeira avisa. Para a
floresta, uma cobra de fogo (o Boitatá). Salvar em `img/sprites/objetos/placa/placa.png`.

```
Create an image. An old wooden warning signpost for a dark fantasy 2D side-scrolling game: a single
weathered wooden post stuck in the ground with one rough wooden board nailed to it. The board is
scorched and cracked, with a coiled serpent made of flames burned into the wood as a warning
symbol, deep claw marks across it, and a few glowing orange embers in the burned edges. Small
burned twigs and a little ash at the base of the post. No words, no letters, no numbers. Side view
(front of the board facing the viewer), centered, full object visible, plain solid #00FF00 green
background, no shadow, no text. Painterly 2D game art style, burned forest mood. Portrait image,
aspect ratio 3:4.
```

## 4.6 Barras e medalhão do HUD (Gemini)

O Gemini desenha só a moldura; o jogo enche a barra por dentro (com o rastro do dano). A parte de
dentro vem pintada de magenta lisa (#FF00FF), sobre fundo verde: a ferramenta usa o magenta para
saber onde vai o enchimento, deixa transparente e corta a moldura em 3 pedaços (pontas e meio, que
estica), para servir em barras de qualquer largura. Salvar em `img/sprites/hud/`. Gerar a do chefe
primeiro e anexar nas outras.

**`barra_chefe.png`** (8:1)

```
Create an image. An ornate horizontal boss health bar frame for a dark fantasy game UI: dark
blackened iron with fine gold filigree, small flame-shaped ornaments and a sharp pointed tip at
each end, a small gem socket in the middle of the top edge. The long empty channel inside the frame
(where the health fills) must be painted plain solid flat magenta #FF00FF, perfectly rectangular,
with no gradient and no details inside. Straight and perfectly horizontal, front view, centered,
plain solid #00FF00 green background outside the frame, no text, no numbers, no shadow. Painterly
2D game UI art. Very wide image, aspect ratio 8:1.
```

**`barra_heroi.png`** (8:1, com a do chefe anexada)

```
Create an image. A smaller horizontal health bar frame in the same style as the attached boss bar:
dark blackened iron with fine gold filigree, small diamond-shaped ornaments at each end, simpler
and thinner. The empty channel inside the frame must be painted plain solid flat magenta #FF00FF,
perfectly rectangular, no gradient, no details inside. Perfectly horizontal, front view, centered,
plain solid #00FF00 green background outside the frame, no text, no numbers, no shadow. Painterly
2D game UI art. Very wide image, aspect ratio 8:1.
```

**`medalhao.png`** (1:1, com a do chefe anexada)

```
Create an image. A round ornate medallion frame in the same style as the attached bar: dark
blackened iron ring with fine gold filigree and four small gold points like a compass. The empty
circle in the center must be painted plain solid flat magenta #FF00FF, no details inside. Front
view, centered, plain solid #00FF00 green background outside, no text, no numbers, no shadow.
Painterly 2D game UI art. Square image, aspect ratio 1:1.
```

## 4.7 Pergaminho da placa do chefe (Gemini)

Perto da placa antes de cada chefe abre um pergaminho com quem é o chefe (o texto é do jogo, em
`placa` na ficha da fase). A IA faz só o pergaminho, vazio. Salvar em
`img/sprites/hud/pergaminho.png` (o HUD não é pixelizado).

```
Create an image. An old horizontal parchment scroll for a dark fantasy game UI, front view,
perfectly straight and centered: aged cream and light tan paper with burnt brown edges, small
tears and stains, rolled wooden-and-paper rolls at the top and bottom edges, a thin faded red
ornamental border drawn inside the paper. The center of the paper is EMPTY and clean, plenty of
space for text. No text, no letters, no symbols in the middle. Plain solid #00FF00 green
background, no shadow. Painterly 2D game UI art. Wide image, aspect ratio 16:9.
```

## 4.8 O humano com a lança (PixelLab) — 2026-11-14

A lança (prêmio do Mímico) hoje é desenhada pelo jogo por cima do herói, que continua com a
espada na mão. Para ficar certo: um personagem novo no PixelLab, igual ao humano, mas com a lança.

1. **Create Character**, mesmas opções do humano (56×56, vista lateral, 8 direções), com a
   descrição abaixo. Se o PixelLab permitir partir do personagem atual (editar/duplicar), melhor:
   mantém o rosto e a roupa iguais.
2. Mesmas regras de animação da seção 0 (direção **East**, **Template motion → Skeleton v3**), mas
   em toda descrição trocar a espada pela lança: `holding the bronze spear with both hands, spear
   always visible`.
3. Animações (nomes de arquivo iguais aos do humano, com `_lanca`): `parado`, `correr`, `pular`,
   `estocada` (Combat → **Cross Punch** ou **Lead Jab**, descrição: `Thrusting the bronze spear
   straight forward with both hands, long reach, spear always visible`), `poder`, `dano`.
4. Salvar em `img/sprites/herois/humano_lanca/`. O Claude liga a troca: com a lança equipada, o
   jogo usa este personagem.

```
Teenage boy adventurer, about 16 years old, fantasy RPG hero. Short messy dark brown hair,
brown eyes, fair skin, determined friendly face. Dark navy blue short hooded cape over the
shoulders, fastened at the chest. Deep blue knee-length tunic over gray long sleeves. Golden
yellow belt with a square buckle. Brown leather bracers on both forearms. Dark blue trousers.
Tall brown leather boots with folded cuffs. Holds a long spear in both hands, angled forward:
a straight dark wooden shaft as tall as he is, a leaf-shaped bronze spearhead, and a small red
cloth ribbon tied just below the spearhead. No sword. No green on the character. Clean readable
silhouette, rich colors, 16-bit detailed pixel art.
```

## 4.9 Mímico (PixelLab) — 2026-11-14

Guardião da sala secreta. Fechado, ele **tem de ser idêntico ao baú da fase** (é a graça). Por isso
partir da imagem do baú: `img/sprites/objetos/bau/bau_fechado.jpg` (arte nossa, pode subir).

1. **Create Character** a partir da imagem (ou de imagem de referência), tipo **Custom**, câmera
   **Sidescroller**, 48 px (ou o mais perto disso), direção **East**.
2. Animações (4 a 6 quadros cada), descrevendo sempre `the same wooden treasure chest`:
   - `dormir`: `Closed treasure chest standing still, completely normal, only a tiny glint on the
     gold lock` (2 a 4 quadros, quase parado).
   - `acordar`: `The treasure chest shakes and rattles, the lid lifts a little and two yellow eyes
     glow inside the dark gap`.
   - `pular`: `The treasure chest mimic hops forward, lid wide open like a mouth, rows of sharp
     white teeth, a long red tongue hanging out`.
   - `morder`: `The treasure chest mimic snaps its lid shut hard like a biting mouth, sharp teeth`.
3. Baixar os GIFs (como o besouro e o pombo) e salvar em `img/sprites/inimigos/mimico/` como
   `dormir.gif`, `acordar.gif`, `pular.gif` e `morder.gif` (ou mandar o zip do PixelLab: o Claude
   renomeia). O Claude troca o desenho atual (baú cortado na tampa) pelas animações.
   (2026-11-28) O baú do jogo tem só 23 x 24 px: anexar `jogo/sprites/objetos/bau/fechado.png` ampliado,
   ou o `img/sprites/objetos/bau/bau_fechado.jpg`, e conferir que o mímico fechado ficou igual a ele.

Descrição do personagem (se o PixelLab pedir texto além da imagem):

```
A treasure chest mimic monster from a dark fantasy game: an old dark brown wooden treasure chest
with golden metal straps and a golden lock, exactly like a normal chest when closed. When it
opens, the lid is a mouth with rows of sharp white teeth, a long red tongue and two glowing
yellow eyes inside. Side view, 16-bit detailed pixel art, black outline, transparent background.
```

## 4.10 Pingente do Boitatá (PixelLab) — 2026-11-14

O troféu que o Boitatá deixa ao virar pó (caderno, p. 11: pingente **prateado**). Hoje é um disco
com um S desenhado pelo jogo. Ideia nova: um **amuleto de prata em forma de gota de fogo**, com a
**cobra enrolada em relevo**, do mesmo jeito do chefe (3 voltas e a cabeça subindo do meio), com
as rachaduras de lava nas costas e o olho de **brasa** (uma pedrinha laranja acesa). Prata velha,
argola no alto com um pedaço de corrente. Assim ele lembra a luta: a pose do Boitatá na arena.

1. **Create image** (objeto / map object), 64×64, fundo transparente, vista de frente.
2. Gerar 4 a 8 variações e escolher. Salvar como
   `img/sprites/objetos/pingente/boitata.png` (um arquivo por chefe: o próximo vira
   `pingente/<id da fase>.png`). O Claude roda a ferramenta; o jogo troca o desenho atual pela
   imagem e faz ela balançar de leve no chão.

```
A small silver amulet pendant, a trophy from a dark fantasy game. The pendant is shaped like a
teardrop flame, made of old polished silver with a dark engraved border. On its face, in relief,
a coiled serpent: the body coils in three loops like a spiral at the bottom, and the neck rises in
an S from the middle of the coil, the head on top facing left with the mouth slightly open and two
small fangs. Thin glowing orange lava cracks run along the serpent's back, and its eye is a tiny
glowing ember-orange gem. A small silver loop at the top with a short piece of silver chain. Faint
orange sparks around it. Front view, centered, 16-bit detailed pixel art, black outline,
transparent background, no text.
```

Se vier muito enfeitado ou ilegível em tamanho pequeno, acrescente `simple, bold shapes, readable
at small size` e tire `Faint orange sparks around it`.

## 4.11 Fundo da sala secreta: caverna sem fim de cogumelos (Gemini ou PixelLab) — 2026-11-14

Hoje o jogo desenha por código um campo de cogumelinhos que sobe e some no escuro. Esta imagem
pintada entra no lugar dele: o **fundo** da sala (as paredes, o teto, a mola, os cogumelos que
dançam e o baú continuam por cima, desenhados pelo jogo).

- Formato **largo, 16:7** (ex.: 1920×840). O jogo reduz para pixel art (480×210, 2× na tela).
- **Sem nada no primeiro plano:** a faixa de baixo (o chão onde o herói anda) deve ser só chão
  escuro de terra, sem cogumelos grandes na frente, que o jogo põe os dele.
- Salvar em `img/sprites/objetos/fundo_sala/cogumelos.png` (PNG; sem transparência tudo bem).

```
Pixel art background for a 2D side-scrolling game, wide 16:7. Inside a dark underground cave
that seems endless: thousands of small glowing blue mushrooms carpet the floor and stretch far
into the distance. The floor rises gently toward the back, so the mushroom carpet looks like it
climbs up a wall, but it is really the cave going on forever into darkness. Near rows: bigger
mushrooms with bright cyan spots; far rows: tiny glowing dots fading into a deep blue mist, then
pure black at the top. Soft blue light, a few floating spores, rocky cave ceiling barely visible
at the very top. Dark navy and black palette with cyan and blue glow only. The bottom strip of the
image is plain dark earth floor with no large objects in front. 16-bit detailed pixel art, no
characters, no text.
```

Se o resultado vier muito claro, acrescente `very dark, most of the image in shadow`. Se vier
uma parede reta, reforce `the floor slopes upward into the distance, perspective`.

## 4.12 Fase da Vaca: o pasto (Gemini e PixelLab) — 2026-11-15

> **2026-11-21: a fase passou para o meio da tarde, com sol.** Onde os prompts abaixo dizem
> *sunset* ou *late-afternoon*, use os da seção **4.14** (que também diz o que já mudou no jogo).

A fase da Vaca já roda **sem imagem nenhuma**: o jogo desenha o céu do fim de tarde, os morros, as
árvores redondas, o capim, os cardos, os besouros, os pombos, a Vaca, o OVNI e a dog tag. Cada imagem
abaixo entra no lugar do desenho quando for salva (a ordem é só sugestão). Referência de cores: a
pintura do local, `web/locais/08-o-pasto-da-vaca-e-o-ovni.jpg` (pôr do sol roxo e laranja, pasto
verde, vaca branca com manchas marrons e asinhas brancas de pombo).

**1. Ageláda, a Vaca (PixelLab, a mais importante).** Create Character, tipo Custom (quadrúpede),
câmera **Sidescroller**, direção **East**, uns 96 px de largura. Animações (4 a 8 quadros cada):
`parado` (pastando, abana o rabo), `andar`, `empinar` (fica em pé nas patas de trás e pisa forte),
`gas` (de costas, rabo levantado, nuvem verde saindo), `cansada` (cabeça baixa, língua de fora). Salvar
as folhas em `img/sprites/chefes/vaca/` (`parado_folha.png`, `andar_folha.png`...). O Claude liga no
jogo (o desenho atual sai sozinho quando a arte existe).

```
A sacred cow boss from a fantasy game: a big friendly-looking dairy cow, white with large
reddish-brown patches, pink muzzle and udder, short cream horns, a small golden bell on the neck,
and two SMALL white pigeon wings on its back (tiny compared to the body, with soft grey feather
tips). Calm and stubborn expression. Side view, 16-bit detailed pixel art, black outline,
transparent background.
```

**2. Fundo do pasto (Gemini, 4 camadas).** Refeito em 2026-11-20 no padrão do kit (acima): os morros
e o capim são verdes, então o recorte é em **magenta**. Ordem: **céu primeiro**, com a pintura
`web/locais/08-o-pasto-da-vaca-e-o-ovni.jpg` anexada; depois `longe` e `perto` com o céu aprovado
anexado; depois o chão. Salvar em `img/sprites/fundos/vaca/`.

**`fundos/vaca/ceu`** (16:9; anexar a pintura do local)

```
Create an image. 2D side-scrolling game background layer, peaceful countryside pasture at
sunset, warm purple, pink and orange light, painterly style matching a fantasy RPG, seamless
horizontally tileable (the left and right edges must match), no characters, no animals, no text.
Use the colors and mood of the attached painting.
Wide 16:9 image. Only the SKY: sunset gradient from deep purple at the top through pink to warm
orange and golden yellow near the horizon, a big soft sun low near the horizon in the right
third of the image, long thin pink and orange clouds lit from below, a few faint first stars at
the very top. No ground, no hills, no trees.
```

**`fundos/vaca/longe`** (21:9; anexar o céu aprovado)

```
Create an image. 2D side-scrolling game background layer, peaceful countryside pasture at
sunset, warm purple, pink and orange light, painterly style matching a fantasy RPG, seamless
horizontally tileable (the left and right edges must match), no characters, no animals, no text.
Same palette and light as the attached sky.
Very wide 21:9 image. Only DISTANT rolling hills in two rows: far misty purple-blue hills, and in
front of them soft dark green hills with small round trees in silhouette, a warm orange rim of
sunset light on the hilltops, flat bottom edge, on a plain solid #FF00FF magenta background (the
sky area must be pure magenta).
```

**`fundos/vaca/perto`** (21:9; anexar o céu aprovado)

```
Create an image. 2D side-scrolling game background layer, peaceful countryside pasture at
sunset, warm purple, pink and orange light, painterly style matching a fantasy RPG, seamless
horizontally tileable (the left and right edges must match), no characters, no animals, no text.
Same palette and light as the attached sky.
Very wide 21:9 image. Only CLOSER green meadow hills with a few big round leafy trees, tall
grass tufts, small wildflowers and an old crooked wooden fence, sparse with big gaps, warm
sunset light coming from the right, flat bottom edge, on a plain solid #FF00FF magenta
background (the sky area must be pure magenta).
```

**`fundos/vaca/chao`** (1:1)

```
Create an image. 2D side-scrolling game background layer, peaceful countryside pasture at
sunset, painterly style matching a fantasy RPG, no characters, no text.
Square 1:1 seamless tileable texture of rich brown soil with small pebbles and thin roots, seen
from the side like a cut through the ground, the top edge covered by a strip of bright green
grass with a few tiny wildflowers. Warm sunset tones.
```

**2b. Árvores do pasto (Gemini, 4 peças).** Mesmo sistema da floresta (seção 4.1): o jogo monta
cada árvore com tronco, raiz e galhos; no pasto entra também a **copa** redonda (peça nova: o
Claude liga no motor e na ferramenta quando chegar). Fundo **magenta**. Gerar o tronco primeiro e
anexá-lo nas outras três. Salvar em `img/sprites/fundos/vaca/`.

**`arvore_tronco`** (1:3)

```
Create an image. A straight vertical section of a big old living tree trunk from a peaceful
countryside pasture, warm brown bark with deep vertical grooves, a few knots and small patches of
moss, warm orange sunset light on the right side. Only the middle of the trunk: no roots, no
branches, no leaves, no top. The top and bottom edges must match so the image can be repeated
vertically (seamless vertical tile). Side view, straight and centered, plain solid #FF00FF
magenta background on both sides, no shadow, no text. Painterly 2D game art style. Tall portrait
image, aspect ratio 1:3.
```

**`arvore_raiz`** (2:1; anexar o tronco)

```
Create an image. The base of the same big living tree trunk (same bark, same colors as the
attached trunk) with thick roots spreading to both sides and gripping the ground, a little moss
and a few grass blades between the roots. The trunk is cut straight at the top (it continues
upward in the game) and has the same width as the trunk section. Side view, centered, plain
solid #FF00FF magenta background, no ground, no shadow, no text. Painterly 2D game art style.
Wide image, aspect ratio 2:1.
```

**`arvore_galho`** (4:1; anexar o tronco)

```
Create an image. One thick horizontal branch of the same living tree (same bark, same colors as
the attached trunk), growing from the left edge of the image to the right, where it ends in a
rounded tip with a small cluster of green leaves. The TOP of the branch must be flat and straight
like a walkable ledge, with nothing sticking up above it. A few small leaf clusters and twigs
only BELOW the branch. Side view, plain solid #FF00FF magenta background, no shadow, no text.
Painterly 2D game art style. Very wide image, aspect ratio 4:1.
```

**`arvore_copa`** (3:2; anexar o tronco)

```
Create an image. The round leafy crown of the same tree (same colors as the attached trunk),
seen from the side: a big full cloud-like canopy made of clustered round leaf clumps, dark green
in the shadows, bright yellow-green where the warm sunset light hits the top-right, a few small
gaps. NO trunk and NO branches visible anywhere: the underside of the canopy is a continuous
mass of leaves, darker and shaded at the bottom center (the game draws the trunk entering from
below, behind the leaves). Plain solid #FF00FF magenta background, no shadow, no text. Painterly
2D game art style. Wide image, aspect ratio 3:2.
```

(Versão de 2026-11-20: a primeira pedia um toco de tronco embaixo, e o tronco pintado dentro da copa
ficava mais fino que o do jogo. Para trocar só a copa, anexe a copa atual e use: "Same canopy as the
attached image, same colors, light and shape, but remove the trunk completely: fill the bottom
center with dark shaded leaves so no wood is visible. Plain solid #FF00FF magenta background.")

Dicas: se o Gemini puser chão ou céu atrás, peça "only the object on a flat magenta background,
nothing else". Se o galho vier com folhas por cima, mande assim mesmo: o Claude corta.

**Árvores, versão 2 (2026-11-20): galho mais natural e mais de um tipo de copa.** O Erick achou o
galho esquisito (parece um tronco reto com a ponta serrada) e as copas das árvores do fundo mais
bonitas que a copa da plataforma. O jogo já aceita até três copas (`arvore_copa`, `arvore_copa2`,
`arvore_copa3`): cada árvore usa uma, e o jogo ainda espelha, muda o tamanho e o tom de cada
uma. Anexar no Gemini o tronco (`arvore_tronco.jpg`) e a imagem do fundo `perto.jpg` (árvores
do fundo, para copiar o estilo). Salvar em `img/sprites/fundos/vaca/` com esses nomes.

**`arvore_galho`** v2 (4:1; anexar o tronco)

```
Create an image. One thick living branch of the same tree (same bark and colors as the attached
trunk), growing from the left edge of the image to the right. It starts thick at the left and
gets gradually thinner toward the right, with a gentle natural curve and slightly irregular
bark, and it ends in a tapered tip that splits into two or three small twigs covered by a
generous cluster of leaves (same leaf style as the trees in the attached background). The TOP
edge of the branch must stay smooth and nearly flat, like a walkable ledge, with nothing sticking
up above it except the leaf cluster at the very tip. A few small leaves and twigs hang BELOW the
branch. No sawn or cut ends. Side view, plain solid #FF00FF magenta background, no shadow, no
text. Painterly 2D game art style. Very wide image, aspect ratio 4:1.
```

**`arvore_copa2`** (3:2; anexar o tronco e o `perto.jpg`)

```
Create an image. A leafy tree crown in the same style as the round trees in the attached
background image (same rounded leaf clumps, same soft sunset light from the right), but bigger
and seen up close: a TALL OVAL canopy, a bit taller than wide, made of large rounded leaf clumps,
fresh green with golden highlights on the top-right and deep blue-green shadows at the bottom.
NO trunk and NO branches visible: the underside is a continuous mass of shaded leaves (the game
draws the trunk entering from below). Plain solid #FF00FF magenta background, no shadow, no
text. Painterly 2D game art style. Aspect ratio 3:2.
```

**`arvore_copa3`** (3:2; anexar o tronco e o `perto.jpg`)

```
Create an image. A leafy tree crown in the same style as the trees in the attached background
image, seen up close: a WIDE UMBRELLA-SHAPED canopy, much wider than tall, with an uneven top
made of three or four big rounded leaf clumps, olive and autumn-yellow leaves lit by the warm
sunset on the right, darker shaded leaves underneath. NO trunk and NO branches visible: the
underside is a continuous mass of shaded leaves. Plain solid #FF00FF magenta background, no
shadow, no text. Painterly 2D game art style. Aspect ratio 3:2.
```

**Chão do pasto, versões para testar no laboratório (2026-11-20).** Testar em
`jogo/laboratorio/pasto.html` ("Chão (textura)") antes de salvar. A que for escolhida vai para
`img/sprites/fundos/vaca/chao.jpg`.

- Gramado visto de cima e de lado (o chão é o próprio campo):

```
Create an image. 2D side-scrolling game ground texture, peaceful countryside pasture at sunset,
painterly style matching a fantasy RPG, no characters, no text.
Square 1:1 seamless tileable texture (all four edges must match) of a dense green meadow seen
from the side at ground level: layers of grass blades of different greens, darker and shaded
toward the bottom, a few tiny wildflowers (white, yellow, purple), small clover leaves, warm
golden sunset light touching the grass tips. No soil visible, no sky, no horizon.
```

- Terra com capim por cima, mais rica que a primeira (o corte do chão, como antes):

```
Create an image. 2D side-scrolling game ground texture, peaceful countryside pasture at sunset,
painterly style matching a fantasy RPG, no characters, no text.
Square 1:1 seamless tileable texture (left and right edges must match) of the ground seen from
the side: the top quarter is thick green grass with blades hanging over the edge and a few tiny
wildflowers, warm sunset light on the grass; below it rich dark brown soil with small roots,
pebbles and grass roots fading into darker earth at the bottom. No sky, no horizon above the grass.
```

**Campo aberto: capim alto e folhagem da frente (2026-11-20, pedido do Erick).** O Erick quer o
pasto com cara de campo pintado e cheio de profundidade: capim alto balançando que cobre os pés dos
heróis, chão que some no escuro (sem corte de terra), ar quente entre os planos e silhuetas escuras
de plantas na frente da câmera. O laboratório tem um rascunho disso ("Ver o campo aberto"). Como o piso é feito (análise
das referências do Erick): (1) o campo é visto um pouco de cima, então o herói pisa *dentro* do capim
e não na beirada de um bloco; (2) o capim é claro em cima e escurece para baixo, sem terra; (3) uma
faixa preta de capim e plantas, bem perto da câmera, passa na frente e esconde onde o chão "acabaria".
As duas peças abaixo trocam o rascunho por arte de verdade; testar em "Capim alto (faixa)" e "Folhagem da
frente" (coluna da direita). Anexar o céu e o `perto` aprovados.

- `fundos/vaca/capim` (4:1, magenta): o campo inteiro, da ponta do capim até a sombra de baixo. É o
  piso: não tem corte de terra, o capim só vai escurecendo até encontrar a faixa preta da frente.

```
Create an image. 2D side-scrolling game layer, peaceful countryside pasture at sunset, painterly
style matching a fantasy RPG, same palette and light as the attached images, no characters, no text.
Very wide 4:1 image, seamless horizontally tileable (left and right edges must match). A wide band
of a tall wild grass meadow seen from the side and slightly from above, painted with visible brush
strokes: thousands of long grass blades all leaning to the right in the wind, bright yellow-green
and golden where the sunset light hits the top part of the field, a few lighter strands catching
the light, gradually darker green toward the bottom and finally deep blue-green shadow at the very
bottom edge. NO soil, NO dirt, NO cut through the ground: only grass from top to bottom. The top
edge is ragged with individual blades against a plain solid #FF00FF magenta background.
```

- `fundos/vaca/frente` (4:1, magenta): a faixa preta da frente. No jogo ela é baixa (uns 26 px da
  tela, mais as pontas do capim e uma samambaia de vez em quando), para não esconder o herói.

```
Create an image. 2D side-scrolling game foreground layer, peaceful countryside pasture at sunset,
painterly style matching a fantasy RPG, no characters, no text.
Very wide 4:1 image, seamless horizontally tileable (left and right edges must match). Only a LOW
strip of grass very close to the camera along the bottom edge, as a dark silhouette (very dark
blue-green, almost black), slightly out of focus: a gently rolling mound of thick grass whose top
edge is made of many individual grass blades of different heights leaning in the wind, with a
thin cool blue-green rim light along the top edge, and only two or three small fern fronds or
taller grass tufts sticking up a little higher. The dark mound fills the bottom third of the image
and touches the bottom edge. Everything above it is plain solid #FF00FF magenta background.
```

**Feito em 2026-11-20:** `capim` e `frente` saíram de primeira e estão no jogo (a ferramenta emenda as laterais).

**Feito em 2026-11-20:** as 8 peças acima foram geradas de primeira com estes prompts e estão no
jogo. O chão veio com céu e capim pintados em cima (a ferramenta corta) e o perto não emendava nas
laterais (a ferramenta mistura as bordas). Nada disso precisou de imagem nova.

**3. Inimigos (PixelLab, Sidescroller, East, 32 px).** Pastas `img/sprites/inimigos/besouro/`
(animação `andar`) e `img/sprites/inimigos/pombo/` (animação `voar`).

**Besouro grande (2026-11-20, substitui o prompt pequeno):** o besouro é enorme (no jogo ocupa
~156 x 144 px, mais alto que o pulo do herói, 136 px) e "paz e amor": anda devagar num caminho
longo e não ataca. Se o herói bater nele, ele se prepara e dá uma **investida** (corre de cabeça
baixa com o chifre para a frente). No PixelLab: Sidescroller, East, **64 px** (o jogo amplia),
personagem mais alto que largo por causa do chifre de cima. Animações: `andar` (passos lentos e
pesados), `preparar` (abaixa a cabeça e raspa a pata, 3–4 quadros) e `investida` (corrida rápida,
4–6 quadros). Pasta `img/sprites/inimigos/besouro/`.

```
A giant hercules beetle, calm and majestic, much taller than a person: a big round shiny dark
blue-black shell with a light blue highlight, a long curved horn rising high from the thorax and
curving forward, a smaller upturned horn on the head, small kind yellow eyes, six sturdy legs.
Gentle giant, not angry. Side view facing right, 16-bit pixel art, black outline, transparent
background.
```

Animação `preparar`: "the beetle lowers its head and horns, scrapes the ground with a front leg,
ready to charge". Animação `investida`: "the beetle charges forward fast, head down, horns
pointing forward, legs running".

**Pombo (2026-11-20):** mesma regra do besouro (não ataca; encostar deixa com 1 de vida; se
apanhar, dá uma investida em mergulho). Animações `voar` e `investida` ("the pigeon dives fast
forward, wings folded back, beak first").

```
An angry grey city pigeon enemy: grey body, iridescent green and purple neck, orange eye with an
angry eyebrow, small dark beak, pink feet. Side view, 16-bit pixel art, black outline,
transparent background.
```

**4. Dog tag dourada (PixelLab, Create image 64×64).** Salvar como
`img/sprites/objetos/pingente/vaca.png` (o jogo já procura esse nome).

```
A small golden military dog tag, a trophy from a fantasy game: rounded rectangle of shiny gold
with a darker gold border, a small hole at the top with a short golden ball chain, a tiny
engraved cow head with little wings on its face. Front view, centered, 16-bit detailed pixel
art, black outline, transparent background, no text.
```

**5. OVNI (opcional, PixelLab, Create image 128×64).** Hoje é desenhado pelo jogo. Se quiser
arte: `img/sprites/objetos/ovni.png`.

```
A classic flying saucer UFO: silver metal disc with a glass dome on top, a ring of colorful
round lights (red, yellow, green, blue, purple) around the rim, a green glow underneath. Side
view, 16-bit detailed pixel art, black outline, transparent background.
```

## 4.13 Kit do pasto no estilo Magibot (Gemini) — 2026-11-20

> **2026-11-21: a fase passou para o meio da tarde, com sol.** Onde os prompts abaixo dizem
> *sunset* ou *late-afternoon*, use os da seção **4.14** (que também diz o que já mudou no jogo).

O Erick escolheu o estilo do Magibot para o jogo (em pixel art): fundo claro e enevoado num tom só, o
plano do jogo com cor forte, chão em **barranco** (topo de musgo e capim visto um pouco de cima, onde
se pisa, e a frente de terra em sombra), plataformas que fazem parte do cenário e silhuetas pretas na
frente. No pasto: **sem tijolos e sem raios de sol**; plataformas de fazenda (feno, cerca, carroça,
tronco, pedra). O piso é plano (o herói anda reto). Esboço feito por código: tela de teste
`?fase=vaca&limpo`, tecla 7.

**Regras para todas as peças:** anexar o `perto.jpg` (para nascer na mesma paleta e luz do fundo);
vista de lado, **um pouco de cima** (o topo aparece como uma faixa onde se pisa); topo **plano**;
fundo magenta liso #FF00FF; sem sombra no chão, sem texto. Salvar em `img/sprites/fundos/vaca/`
com o nome indicado (JPG ou PNG). A ferramenta tira o magenta e reduz para pixel art.

**`bloco_chao`** (chão que se repete; 4:1)

```
Create an image. A long flat ground bank for a 2D side-scrolling platformer, seen from the side
and slightly from above. The TOP is a flat strip of lush green grass and moss with tiny
wildflowers, seen slightly from above, where the character walks. Moss and grass hang over the
front edge in soft drips. Below it, the FRONT FACE of the bank: dark earth in shadow, warm purple-
brown, with vertical streaks, tangled thin roots, patches of moss and a few half-buried small
stones; it gets darker toward the bottom and fades to almost black. No bricks, no carved stones.
The left and right edges must match so it repeats seamlessly. Stylized hand-painted 2D platformer
art, chunky simple shapes, soft painterly gradients, warm late-afternoon light from the right,
same colors and light as the attached image. Plain solid #FF00FF magenta background above the
grass. Very wide image, aspect ratio 4:1.
```

**`bloco_beirada`** (ponta do barranco na beira de um buraco; o jogo espelha para o outro lado; 1:1)

```
Create an image. The RIGHT END of the same grassy earth bank as the attached image, where the
ground ends at a pit: the grass top curves down over a rounded edge, moss and roots hang over the
corner, and the earth face turns slightly inward and gets darker toward the bottom. The left side
of the image continues the flat bank (it will join the repeating ground). Stylized hand-painted 2D
platformer art, chunky simple shapes, soft painterly gradients, warm late-afternoon light from the
right, same colors and light as the attached image. Plain solid #FF00FF magenta background on the
right and above. Square image, aspect ratio 1:1.
```

**`feno`** (um fardo de feno para subir; 4:3)

```
Create an image. One big rectangular hay bale lying on the ground, seen from the side and slightly
from above so the flat top is visible (the character stands on it). Golden straw with darker
shaded sides, two tight twine bands, a few loose straws sticking out, a little moss and grass at
the base. Stylized hand-painted 2D platformer art, chunky simple shapes, soft painterly gradients,
warm late-afternoon light from the right, same colors and light as the attached image. Plain solid
#FF00FF magenta background, no shadow. Aspect ratio 4:3.
```

**`feno_pilha`** (pilha de feno em degraus: dois embaixo, um em cima; 4:3)

```
Create an image. A stack of three rectangular hay bales like steps: two bales side by side on the
ground and one bale on top of them, shifted to the right, so the character can climb. Seen from
the side and slightly from above, flat tops visible. Golden straw, twine bands, loose straws, a
little grass at the base. Stylized hand-painted 2D platformer art, chunky simple shapes, soft
painterly gradients, warm late-afternoon light from the right, same colors and light as the
attached image. Plain solid #FF00FF magenta background, no shadow. Aspect ratio 4:3.
```

**`cerca`** (trecho de cerca de madeira que se repete; o herói pode andar no topo; 3:1)

```
Create an image. A section of old rustic wooden pasture fence: thick weathered posts and two
chunky horizontal rails, the TOP rail is wide and flat like a beam the character can walk on. Some
moss and grass around the posts at the bottom. Seen from the side, slightly from above. The left
and right edges must match so it repeats seamlessly. Stylized hand-painted 2D platformer art,
chunky simple shapes, soft painterly gradients, warm late-afternoon light from the right, same
colors and light as the attached image. Plain solid #FF00FF magenta background, no shadow. Wide
image, aspect ratio 3:1.
```

**`carroca`** (carroça velha de feno; a caçamba é plataforma; 3:2)

```
Create an image. An old abandoned wooden farm cart full of hay, seen from the side and slightly
from above: big wooden wheels (one a bit tilted), a flat wooden bed with a heap of hay on top, a
long wooden pole resting on the ground, moss and grass growing around the wheels. Stylized hand-
painted 2D platformer art, chunky simple shapes, soft painterly gradients, warm late-afternoon
light from the right, same colors and light as the attached image. Plain solid #FF00FF magenta
background, no shadow. Aspect ratio 3:2.
```

**`tronco_caido`** (tronco caído coberto de musgo, topo plano; 3:1)

```
Create an image. A big fallen tree trunk lying on the ground, seen from the side and slightly from
above, thick and slightly curved, with a flat mossy top the character can walk on, bark with deep
grooves, a broken end on the left and a few roots on the right, ferns and grass growing around it.
Stylized hand-painted 2D platformer art, chunky simple shapes, soft painterly gradients, warm
late-afternoon light from the right, same colors and light as the attached image. Plain solid
#FF00FF magenta background, no shadow. Wide image, aspect ratio 3:1.
```

**`pedra`** (pedra grande com topo plano e musgo; 4:3)

```
Create an image. A big rounded boulder sitting in the grass, seen from the side and slightly from
above, with a flat mossy top the character can stand on, warm grey-purple stone with soft
painterly shading, a few cracks, moss and small flowers at the base. Stylized hand-painted 2D
platformer art, chunky simple shapes, soft painterly gradients, warm late-afternoon light from the
right, same colors and light as the attached image. Plain solid #FF00FF magenta background, no
shadow. Aspect ratio 4:3.
```

**`cipos`** (silhuetas pretas da frente da câmera; 2:1)

```
Create an image. Pure black silhouettes for the foreground of a 2D game, very close to the camera:
on the top, two or three thick twisted tree branches and vines hanging down from above with a few
leaves; on the bottom, a few clumps of tall grass and fern silhouettes. Everything is solid flat
black (#000000) with no details, soft organic shapes like in a modern indie platformer. Plain
solid #FF00FF magenta background everywhere else. Wide image, aspect ratio 2:1.
```

Quando chegarem, o Claude registra as peças na ferramenta (alturas e recorte), troca o esboço do
código pelo `bloco_chao`/`bloco_beirada` e monta as plataformas na tela de teste.

### 4.13.1 `bloco_chao` versão 2: gramado de pasto limpo e mais fundo — 2026-11-21

O Erick achou o piso "sujo" (manchas marrons e textura de musgo no topo). Versão nova com o topo de
**gramado de pasto**: capim curto, verde limpo, faixa vista de cima **mais funda** (cerca de um terço
da altura). Anexar o `perto.jpg` e o `bloco_chao.jpg` atual (para manter a frente de terra e a luz).
Salvar como `img/sprites/fundos/vaca/bloco_chao.jpg` (substitui o atual; o antigo fica no git).

```
Create an image. A long flat ground bank for a 2D side-scrolling platformer, same style, colors and
light as the attached images. The TOP is a DEEP flat strip of clean, healthy pasture lawn seen from
above (about one third of the image height), where the character walks: short even green grass with a
soft painterly texture, gentle light and dark green variation, a few tiny white and yellow
wildflowers. NO brown dirt patches, no mud, no moss blotches, no stones on the top. The front edge of
the lawn is a soft row of grass tufts slightly hanging over. Below it, the FRONT FACE of the bank: dark
earth in shadow, warm purple-brown, with vertical streaks and thin roots, getting darker toward the
bottom and fading to almost black. No bricks. The left and right edges must match so it repeats
seamlessly. Stylized hand-painted 2D platformer art, chunky simple shapes, soft painterly gradients,
warm late-afternoon light from the right. Plain solid #FF00FF magenta background above the grass. Very
wide image, aspect ratio 4:1.
```

Quando chegar: o Claude processa, mede de novo a faixa de capim (linhas do topo e da borda) e acerta
`topo`/`CHAO_EXTRA` no `jogo.js` (talvez a faixa já venha funda o bastante e o `CHAO_EXTRA` vire 0).

## 4.14 Pasto no meio da tarde, com sol (Gemini) — 2026-11-21

**Por que mudou:** o caderno não diz a hora da cena da vaca (p. 17), e a página seguinte (p. 18, "A noite e o
pesadelo") começa com "finalmente está escurecendo". Então o pasto é **meio da tarde, sol alto, dia claro**
(Erick, 2026-11-21). O código já mudou (`escuridao: 0`, névoa clara, `luaNoCeu: [0.78, 0.16]`, conferir com o
céu novo); faltam as imagens.

**Regras (Erick, 2026-11-21):**
- **Sem anexar imagem.** Anexo puxou o tom errado mais de uma vez. Cada prompt descreve tudo por escrito e
  repete o mesmo trecho de estilo e de luz, para as peças combinarem entre si.
- **Luz igual da esquerda à direita, sem brilho de sol nas camadas** (o sol fica só no céu). O brilho pintado
  no `perto` antigo e o lado amarelo do `bloco_chao` não saem por ajuste.
- **Sem pixel art por enquanto:** as peças entram lisas (`semPixel` em `img/sprites/ajustes.json`).
- **Backup:** os originais do pôr do sol estão em `img/sprites/fundos/vaca/por_do_sol/`. A pasta
  `img/sprites/fundos/` **não vai para o git**: sem essa cópia, salvar por cima perde o original.

**Ordem:** primeiro os quatro abaixo (céu, morros, perto, prado). Salvar com o mesmo nome em
`img/sprites/fundos/vaca/` (JPG). Depois, com eles no jogo, o Claude manda os das árvores e, se algum objeto
ficar alaranjado ao lado, os dos objetos.

**`ceu`** (o céu; 16:9)

```
Create an image. The sky layer of a 2D side-scrolling game background, sunny mid-afternoon over a
peaceful countryside. Only SKY: clear bright blue, deeper blue at the top fading to a soft pale
blue, almost white, near the bottom. A small bright white-yellow sun HIGH in the sky, in the upper
part of the right third, with a small soft halo. Four or five big fluffy white cumulus clouds spread
across the whole width, lit from above, with soft light-grey and pale blue shading underneath.
Painterly hand-painted 2D game art with soft visible brush strokes, like a cozy modern fantasy indie
platformer. The left and right edges must match so it repeats seamlessly. No ground, no hills, no
trees, no birds, no orange, no pink, no purple. Wide image, aspect ratio 16:9.
```

**`longe`** (morros de longe; 21:9)

```
Create an image. The far background layer of a 2D side-scrolling game: DISTANT rolling hills of a
peaceful countryside, in two rows. The back row: big soft hills in hazy pale blue-green, fading into
a light blue mist at their base. The front row: lower rounded green hills with small round trees
scattered on them, in soft muted greens slightly lighter at the hilltops. A little light blue haze
between the rows. The bottom of the image is a flat band of dark green. The hill tops have a clean
soft edge against the background. Painterly hand-painted 2D game art with soft visible brush strokes
and rich detailed texture (not flat, not vector, not pixel art), like a cozy modern fantasy indie
platformer. Sunny mid-afternoon: bright neutral daylight from high above, equally bright from the
left edge to the right edge (no sun glow, no light rays, no lens flare, no bright or dark spot on
either side), fresh vivid greens with light yellow-green highlights on the tops, short cool blue-
green shadows underneath. No orange, no pink, no purple, no golden sunset tones. No characters, no
animals, no text. The left and right edges must match so it repeats seamlessly. Plain solid #FF00FF
magenta background everywhere above the hills (the whole sky area pure flat magenta). Very wide
image, aspect ratio 21:9.
```

**`perto`** (morros perto, árvores e cercas; 21:9)

```
Create an image. The middle background layer of a 2D side-scrolling game: CLOSER green meadow hills
of a peaceful countryside pasture. Gentle grassy slopes across the whole width, three or four big
round leafy trees spread far apart (one small, the others big), old crooked wooden fences with
broken rails running along the slopes, tall grass tufts and small white, yellow and blue
wildflowers, big empty gaps of open sky between the trees. The trees have full rounded canopies of
clustered leaf clumps, fresh green, light yellow-green on top, cool blue-green underneath, brown
trunks. The grass at the bottom is denser and darker green. Painterly hand-painted 2D game art with
soft visible brush strokes and rich detailed texture (not flat, not vector, not pixel art), like a
cozy modern fantasy indie platformer. Sunny mid-afternoon: bright neutral daylight from high above,
equally bright from the left edge to the right edge (no sun glow, no light rays, no lens flare, no
bright or dark spot on either side), fresh vivid greens with light yellow-green highlights on the
tops, short cool blue-green shadows underneath. No orange, no pink, no purple, no golden sunset
tones. No characters, no animals, no text. The left and right edges must match so it repeats
seamlessly. Plain solid #FF00FF magenta background everywhere above the hills and around the trees
(the whole sky area pure flat magenta, no glow on it). Very wide image, aspect ratio 21:9.
```

**`prado`** (o chão do pasto, onde o herói anda; 4:1)

```
Create an image. A long flat strip of meadow ground for a 2D side-scrolling game, seen from the side
and slightly from above, where the character walks. Thick wild grass all over with visible brush
strokes: patches of lighter and darker green, clumps of long grass blades, little bushes and many
tiny white, yellow, red and blue wildflowers. The top edge is a ragged row of short grass blades. It gets a bit darker green toward the
bottom. Painterly hand-painted 2D game art with soft visible brush strokes and rich detailed texture
(not flat, not vector, not pixel art), like a cozy modern fantasy indie platformer. Sunny mid-
afternoon: bright neutral daylight from high above, equally bright from the left edge to the right
edge (no sun glow, no light rays, no lens flare, no bright or dark spot on either side), fresh vivid
greens with light yellow-green highlights on the tops, short cool blue-green shadows underneath. No
orange, no pink, no purple, no golden sunset tones. No characters, no animals, no text. The same
colors and light on the left side and on the right side, so the left and right edges match and it
repeats seamlessly. Plain solid white background above the grass. Very wide image, aspect ratio 4:1.
```

(A `frente` é silhueta escura e serve de dia; não precisa refazer.)

### Objetos de dia e beirada da vala (2026-11-21)

O Erick achou os objetos enevoados embaixo (a base escura que saía aos poucos) e pediu para refazer; e o buraco
vira **vala de terra** (escolha do Erick). Objetos **sem base de capim e sem sombra**, cortados retos embaixo: o
jogo põe o pé deles no capim. Sem anexo. Quando chegarem, o Claude tira o `baseSuave` deles, mede de novo onde
se pisa (`OBJETOS_PASTO`) e monta a vala com a `vala_beirada` (espelhada do outro lado; escuro no meio).

**`feno`** (um fardo de feno; 4:3)

```
Create an image. One big rectangular hay bale for a 2D side-scrolling game. Golden straw with
slightly darker sides, two tight twine bands, a few loose straws sticking out. Seen from the side
and slightly from above, so the flat top is visible (a character stands on it). The object stands
alone: NO ground, NO grass base, NO moss patch, NO shadow under it; the bottom is clean and cut
straight. Plain solid #FF00FF magenta background everywhere around it. Painterly hand-painted 2D
game art with soft visible brush strokes and rich detailed texture (not flat, not vector, not pixel
art), like a cozy modern fantasy indie platformer. Sunny mid-afternoon: bright neutral daylight from
high above, fresh natural colors, light warm-yellow highlights on the top, short cool shadows
underneath. No orange, no pink, no purple, no golden sunset tones. No characters, no animals, no
text. Aspect ratio 4:3.
```

**`feno_pilha`** (três fardos em degraus; 4:3)

```
Create an image. A stack of three rectangular hay bales like steps for a 2D side-scrolling game: two
bales side by side at the bottom and one bale on top of them, shifted to the right, so a character
can climb. Golden straw, twine bands, a few loose straws. All bales have the same light. Seen from
the side and slightly from above, so the flat top is visible (a character stands on it). The object
stands alone: NO ground, NO grass base, NO moss patch, NO shadow under it; the bottom is clean and
cut straight. Plain solid #FF00FF magenta background everywhere around it. Painterly hand-painted 2D
game art with soft visible brush strokes and rich detailed texture (not flat, not vector, not pixel
art), like a cozy modern fantasy indie platformer. Sunny mid-afternoon: bright neutral daylight from
high above, fresh natural colors, light warm-yellow highlights on the top, short cool shadows
underneath. No orange, no pink, no purple, no golden sunset tones. No characters, no animals, no
text. Aspect ratio 4:3.
```

**`cerca`** (trecho de cerca; 3:1)

```
Create an image. A section of old rustic wooden pasture fence for a 2D side-scrolling game: thick
weathered posts and two chunky horizontal rails; the TOP rail is wide and flat like a beam a
character can walk on. Warm natural brown wood with grain and a few cracks. The left and right edges
must match so it repeats seamlessly. Seen from the side and slightly from above, so the flat top is
visible (a character stands on it). The object stands alone: NO ground, NO grass base, NO moss
patch, NO shadow under it; the bottom is clean and cut straight. Plain solid #FF00FF magenta
background everywhere around it. Painterly hand-painted 2D game art with soft visible brush strokes
and rich detailed texture (not flat, not vector, not pixel art), like a cozy modern fantasy indie
platformer. Sunny mid-afternoon: bright neutral daylight from high above, fresh natural colors,
light warm-yellow highlights on the top, short cool shadows underneath. No orange, no pink, no
purple, no golden sunset tones. No characters, no animals, no text. Wide image, aspect ratio 3:1.
```

**`carroca`** (carroça com feno; 3:2)

```
Create an image. An old wooden farm cart full of hay for a 2D side-scrolling game: two big wooden
wheels, a flat wooden bed with a heap of golden hay on top, a long wooden pole resting on the ground
at the right. Seen from the side and slightly from above, so the flat top is visible (a character
stands on it). The object stands alone: NO ground, NO grass base, NO moss patch, NO shadow under it;
the bottom is clean and cut straight. Plain solid #FF00FF magenta background everywhere around it.
Painterly hand-painted 2D game art with soft visible brush strokes and rich detailed texture (not
flat, not vector, not pixel art), like a cozy modern fantasy indie platformer. Sunny mid-afternoon:
bright neutral daylight from high above, fresh natural colors, light warm-yellow highlights on the
top, short cool shadows underneath. No orange, no pink, no purple, no golden sunset tones. No
characters, no animals, no text. Aspect ratio 3:2.
```

**`tronco_caido`** (tronco caído; 3:1)

```
Create an image. A big fallen tree trunk lying on the ground for a 2D side-scrolling game, thick and
slightly curved, with a flat mossy top a character can walk on, brown bark with deep grooves, a
broken end on the left and a few short roots on the right. Seen from the side and slightly from
above, so the flat top is visible (a character stands on it). The object stands alone: NO ground, NO
grass base, NO moss patch, NO shadow under it; the bottom is clean and cut straight. Plain solid
#FF00FF magenta background everywhere around it. Painterly hand-painted 2D game art with soft
visible brush strokes and rich detailed texture (not flat, not vector, not pixel art), like a cozy
modern fantasy indie platformer. Sunny mid-afternoon: bright neutral daylight from high above, fresh
natural colors, light warm-yellow highlights on the top, short cool shadows underneath. No orange,
no pink, no purple, no golden sunset tones. No characters, no animals, no text. Wide image, aspect
ratio 3:1.
```

**`pedra`** (pedra grande; 4:3)

```
Create an image. A big rounded boulder for a 2D side-scrolling game, with a wide flat mossy top a
character can stand on, natural warm grey stone with soft painterly shading and a few cracks, bright
green moss on top. Seen from the side and slightly from above, so the flat top is visible (a
character stands on it). The object stands alone: NO ground, NO grass base, NO moss patch, NO shadow
under it; the bottom is clean and cut straight. Plain solid #FF00FF magenta background everywhere
around it. Painterly hand-painted 2D game art with soft visible brush strokes and rich detailed
texture (not flat, not vector, not pixel art), like a cozy modern fantasy indie platformer. Sunny
mid-afternoon: bright neutral daylight from high above, fresh natural colors, light warm-yellow
highlights on the top, short cool shadows underneath. No orange, no pink, no purple, no golden
sunset tones. No characters, no animals, no text. Aspect ratio 4:3.
```

**`vala_beirada`** (a beirada do chão na vala; o jogo espelha para o outro lado; 1:2)

```
Create an image. The RIGHT END of a grassy meadow ground where it drops into a deep ditch, for a 2D
side-scrolling game, seen from the side. At the top: a thick band of fresh green grass with tiny
white and yellow wildflowers that curves down over a rounded edge, with a few grass blades and thin
roots hanging over it. Below the grass: the earth wall of the ditch going straight down, brown soil
with thin roots, small stones and bits of moss, getting darker toward the bottom until it is almost
black at the bottom of the image. The left part of the image is the ground (grass on top, earth
below); to the right of the earth wall there is only plain solid #FF00FF magenta, and also magenta
above the grass. Painterly hand-painted 2D game art with soft visible brush strokes and rich
detailed texture (not flat, not vector, not pixel art), like a cozy modern fantasy indie platformer.
Sunny mid-afternoon: bright neutral daylight from high above, fresh natural colors, light warm-
yellow highlights on the top, short cool shadows underneath. No orange, no pink, no purple, no
golden sunset tones. No characters, no animals, no text. Tall image, aspect ratio 1:2.
```

### Prado com a vala pintada (2026-11-21)

A beirada separada (`vala_beirada`) não emenda bem com o chão. O Erick voltou a usar anexo, "só fazer certo":
anexar **só** o `img/sprites/fundos/vaca/prado.jpg` atual (o de dia, que já está no tom certo) e pedir que a vala
seja pintada nele, sem mudar mais nada. Salvar como `prado_vala.jpg`. O jogo usa essa imagem no trecho de
cada vala (a vala da imagem no lugar do buraco) e o prado normal no resto.

```
Create an image. Edit the attached image. Keep EVERYTHING exactly the same: same size, same framing,
same grass texture, same brush strokes, same colors and the same light. Only add one thing: in the
exact center of the image, a narrow ditch that crosses the whole strip from the top edge to the
bottom edge, about one tenth of the image width. On both sides of the ditch the grass curves down
over a rounded edge, with a few grass blades and thin roots hanging into it; inside the ditch, brown
earth walls with small stones and roots, getting darker toward the bottom until almost black. The
left and right edges of the image must stay exactly as in the original. Keep the plain white
background above the grass. Same aspect ratio as the attached image.
```

### Besouro gigante no PixelLab (2026-11-21)

O Erick quer o besouro no **PixelLab** (pixel art, como o herói; o cenário liso fica atrás). Personagem
novo (Create Character), **vista lateral, direção East** (o jogo espelha). Tamanho: no jogo ele ocupa
~156 x 144 px e o herói (56 px no PixelLab) aparece no dobro; para a mesma densidade de pixel, criar com
**~80 px** (se o PixelLab não aceitar, 64 px e o jogo amplia um pouco mais). Cores de dia (o prompt antigo
da seção 4.12 era para o fim de tarde).

**Descrição (criação do personagem):**

```
Giant hercules beetle, calm and majestic gentle giant, not angry. Big round shiny shell in deep
blue-black with soft blue and green reflections on top, a long curved horn rising high from the
thorax and curving forward over the head, a smaller upturned horn on the head, small kind yellow
eyes, six sturdy dark legs with little spikes, all six legs clearly visible. Taller than wide
because of the big horn. Side view. Bright daylight colors, rich readable silhouette, 16-bit
detailed pixel art, same style as a 56 px fantasy RPG hero.
```

**Animações** (só East). O esqueleto pronto (*Skeleton v3*) é de gente; para o besouro usar a animação
por descrição de texto:

| Jogo | Quadros | Descrição |
|---|---|---|
| `andar` | 6–8 | `Walking slowly and heavily to the right, six legs moving in turn, body gently bobbing, horn steady.` |
| `preparar` | 3–4 | `Lowering its head and horns, scraping the ground with a front leg, getting ready to charge.` |
| `investida` | 4–6 | `Charging forward fast, head down, horns pointing forward, legs running.` |

Baixar em PNG (folha ou quadros soltos, fundo transparente) e, se der, o GIF. Salvar em
`img/sprites/inimigos/besouro/` como `andar_folha.png`, `preparar_folha.png`, `investida_folha.png` (ou
como vier; a ferramenta se ajusta). Com só `andar` o jogo já troca o desenho provisório.

### Pombo bravo no PixelLab (2026-11-28)

Mesmo caminho do besouro: **PixelLab**, Create Character, **vista lateral, East** (o jogo espelha), cores de
dia. É pequeno no jogo (caixa 26 x 22 px, desenhado no dobro), então criar com **~40 px** (se não aceitar,
48 px). História do bestiário: os pombos **perderam penas** (foram parar nas asinhas da Vaca) e estão de mau
humor; isso aparece no desenho (falhas nas penas, penas arrepiadas).

**Descrição (criação do personagem):**

```
Grumpy grey pigeon, a fantasy game enemy. Plump body in soft blue-grey, iridescent green and purple
neck, orange eye with a heavy angry eyebrow, small dark beak, pink feet. Some feathers are missing:
a few bald pink patches on the wings and a messy ruffled tail, like it lost feathers to someone and
is very annoyed about it. Cute but bad-tempered, not scary. Side view, flying pose with wings open.
Bright daylight colors, rich readable silhouette, 16-bit detailed pixel art, same style as a 56 px
fantasy RPG hero.
```

**Animações** (só East, por descrição de texto, como o besouro):

| Jogo | Quadros | Descrição |
|---|---|---|
| `voar` | 4–6 | `Flying to the right, flapping its wings up and down, body bobbing slightly, grumpy face.` |
| `investida` | 4–6 | `Diving forward fast, wings folded back, beak first, angry eyes, a few loose feathers flying.` |
| `atordoado` (opcional) | 4 | `Dizzy after a crash, wobbling in the air, eyes spinning, a feather falling.` |

Salvar em `img/sprites/inimigos/pombo/` como `voar_folha.png` e `investida_folha.png` (ou como vier). Com só
`voar` o jogo já troca o desenho provisório; o jogo ainda não usa `atordoado` (precisa de código se vier).

### Sala secreta do pasto: cogumelos verdes (2026-11-21)

O Erick quer a sala do pasto com **cogumelos verdes** e o **chão no mesmo padrão da superfície** (pintura lisa,
sem pixel art). Três imagens no Gemini, uma conversa para cada; salvar nas pastas indicadas, dentro de
`img/sprites/objetos/`. Os cogumelinhos parados e os que dançam (PixelLab) o Claude pinta de verde na
ferramenta, sem prompt.

**`fundo_sala/verdes.jpg`** (o fundo da caverna; 16:7; sem anexo)

```
Create an image. Background of a secret underground cave for a 2D side-scrolling game, wide image.
The cave seems endless: thousands of small glowing GREEN mushrooms carpet the floor and stretch far
into the distance; the floor rises gently toward the back, so the mushroom carpet seems to climb
into the darkness. Near rows: bigger mushrooms with bright lime-green glowing caps and pale stems;
far rows: tiny glowing green dots fading into a soft green-teal mist, then deep dark green and black
at the top. A few floating glowing spores, rocky cave ceiling barely visible at the very top, thin
roots hanging from it. Dark forest-green, teal and black palette with lime and emerald glow only (no
blue, no purple, no orange). The bottom strip of the image is plain dark earth floor with no large
objects in front. Painterly hand-painted 2D game art with soft visible brush strokes and rich
detailed texture (not flat, not vector, not pixel art), like a cozy modern fantasy indie platformer.
No characters, no text. Aspect ratio 16:7.
```

**`fundo_sala/chao_verde.jpg`** (o chão da caverna, onde o herói anda; 4:1; anexar só o prado.jpg)

```
Create an image. Use the attached image only as a reference for the painting style, the brush
strokes and the shape of the strip (same size and framing, a long flat ground strip seen from the
side and slightly from above). Paint instead the floor of a dark underground cave: dark brown earth
with patches of deep green moss, small stones, thin roots and a few tiny glowing lime-green
mushrooms; the top edge is a ragged line of moss and short dark grass where the character walks; it
gets darker toward the bottom until almost black. Lit softly from above by a green glow, the same
light on the left and on the right side, so the left and right edges match and it repeats
seamlessly. No sunlight, no blue, no purple, no orange. Plain solid white background above the
floor. Same aspect ratio as the attached image.
```

**`cogumelo_mola/verde.jpg`** (o cogumelo-mola; 1:1; sem anexo)

```
Create an image. One big bouncy mushroom for a 2D side-scrolling game, the trampoline the hero jumps
on to get out of a secret cave. A wide, flat, soft-looking cap in glowing lime green with pale
yellow-green spots, a little squashed like a cushion, on a short thick pale stem; the cap glows
softly from inside. Seen exactly from the side, centered. NO ground, NO grass, NO shadow under it;
the bottom of the stem is cut straight. Plain solid #FF00FF magenta background everywhere around it.
Painterly hand-painted 2D game art with soft visible brush strokes and rich detailed texture (not
flat, not vector, not pixel art), like a cozy modern fantasy indie platformer. No blue, no purple,
no orange. No text. Aspect ratio 1:1.
```

### Ageláda, a Vaca, no PixelLab (2026-11-21)

Refaz o roteiro do item 1 da seção 4.12 com o que aprendemos no besouro: **vista de lado** (View: **Side**; a
1ª versão do besouro saiu em 3/4 porque ficou no padrão *top-down*), **tamanho grande** (o maior que o
PixelLab permitir, ~172 px ou mais: a vaca é maior que o besouro e com 172 o besouro ficou com pixel fino),
corpo de quatro patas se houver a opção, cores de dia. Animações **por descrição de texto** (o esqueleto
pronto é de gente), só **East**. O jogo já usa os nomes `parado`, `andar`, `empinar`, `gas` e `cansada`.

**Descrição (criação do personagem):**

```
Agelada, a sacred cow boss from a fantasy RPG: a big sturdy dairy cow, white with large reddish-
brown patches, pink muzzle and pink udder, short cream horns, a small golden bell on a leather
collar, a long tail with a dark tuft, and two SMALL white pigeon wings on its back (tiny compared to
the body, soft grey feather tips). Calm, stubborn, a little grumpy expression, not scary. Strict
side view, profile, all four legs under the body, facing right. Bright daylight colors, rich
readable silhouette, 16-bit detailed pixel art, same style as a 56 px fantasy RPG hero.
```

| Jogo | Quadros | Descrição |
|---|---|---|
| `parado` | 4–6 | `Standing and grazing calmly, head slowly going down to the grass and back up, tail swishing, small wings twitching.` |
| `andar` | 6–8 | `Walking slowly and heavily to the right, four legs moving in turn, bell swinging, body steady.` |
| `empinar` | 5–7 | `Rearing up on the hind legs, front legs high in the air, then stomping both front hooves down hard on the ground.` |
| `gas` | 5–7 | `Lifting the tail high and releasing a big puff of green smelly gas from behind, body still, head turned back looking annoyed.` |
| `cansada` | 4–6 | `Exhausted: head hanging low, tongue out, panting, legs trembling, then slowly lying down on the ground.` |

Baixar o zip (ou os GIFs) e salvar em `img/sprites/chefes/vaca/`. Com só `parado` e `andar` o jogo já troca o
desenho; o resto entra quando chegar.

### Pintura do local (site e tela de título da fase)

`web/locais/08-o-pasto-da-vaca-e-o-ovni.jpg` também é do pôr do sol. O prompt novo está em
`03-prompts-imagens.md` (nº 08).

## 4.15 Armas e equipamentos (PixelLab) — 2026-11-28

Ícones dos itens da Mochila (`jogo/dados/itens.js`). Um por imagem, no **PixelLab → Create image**,
**64×64**, fundo transparente. O jogo mostra o ícone na Mochila (até ~60 px) e, mais adiante, no chão quando
o item aparece. Salvar em `img/sprites/objetos/itens/<id>.png` (nomes da tabela). Sem a imagem, o jogo
desenha um ícone simples (espada, lança ou uma pedra dourada).

Todos terminam com o mesmo trecho de estilo, para combinarem entre si:
`Single item icon for a fantasy RPG inventory, centered, slight three-quarter view, 16-bit detailed
pixel art, black outline, rich colors, transparent background, no text.`

| Arquivo | Item |
|---|---|
| `espada.png` | Espada |
| `lanca.png` | Lança |
| `excalibur.png` | Excalibur |
| `brasa.png` | Brasa eterna |
| `ferradura.png` | Ferradura |
| `bolha.png` | Bolha de ar |
| `gibao.png` | Gibão de couro |
| `chocalho.png` | Chocalho |
| `pena.png` | Pena de grifo |
| `trevo.png` | Trevo dourado |

**Espada** (`espada.png`)
```
A short steel sword lying diagonally, blade pointing up-right: simple straight blade with a bright
edge, a plain brass crossguard, a brown leather-wrapped grip and a round brass pommel. Simple and
sturdy, a traveler's first weapon. Single item icon for a fantasy RPG inventory, centered, slight
three-quarter view, 16-bit detailed pixel art, black outline, rich colors, transparent background,
no text.
```

**Lança** (`lanca.png`; igual à que o jogo já desenha)
```
A spear lying diagonally, tip pointing up-right: a long wooden shaft, a small red cloth ribbon tied
just below the head, and a leaf-shaped bronze spearhead with a bright edge. Single item icon for a
fantasy RPG inventory, centered, slight three-quarter view, 16-bit detailed pixel art, black outline,
rich colors, transparent background, no text.
```

**Excalibur** (`excalibur.png`)
```
A legendary longsword lying diagonally, blade pointing up-right: a long gleaming silver blade with a
faint pale-blue glow and a thin engraved line down the middle, an ornate golden crossguard, a deep
blue grip and a golden pommel with a small blue gem. Majestic and ancient. Single item icon for a
fantasy RPG inventory, centered, slight three-quarter view, 16-bit detailed pixel art, black outline,
rich colors, transparent background, no text.
```

**Brasa eterna** (`brasa.png`)
```
A small round clay pot with a cork lid half open, and inside it a glowing ember that never goes out:
bright orange and yellow core, red edges, a few tiny sparks floating up. Warm light on the rim of the
pot. Single item icon for a fantasy RPG inventory, centered, slight three-quarter view, 16-bit detailed
pixel art, black outline, rich colors, transparent background, no text.
```

**Ferradura** (`ferradura.png`)
```
An old iron horseshoe, open side up, worn and slightly rusty, with its nail holes, still glowing a
little red-hot on one end as if it came out of a fire, with a thin wisp of smoke. Single item icon for
a fantasy RPG inventory, centered, slight three-quarter view, 16-bit detailed pixel art, black outline,
rich colors, transparent background, no text.
```

**Bolha de ar** (`bolha.png`)
```
A magical air bubble the size of a fist: a clear sphere with a soft blue-green shimmer and a bright
white highlight, a tiny swirl of fresh air inside and two little bubbles floating next to it, as if
taken from the bottom of a lake. Single item icon for a fantasy RPG inventory, centered, 16-bit
detailed pixel art, black outline, rich colors, transparent background, no text.
```

**Gibão de couro** (`gibao.png`)
```
A thick sleeveless leather vest (a medieval gambeson-style jerkin) in brown cured leather, with
stitched panels, a high collar, three small buckles on the front, and a few straws of golden hay stuck
to it. Single item icon for a fantasy RPG inventory, centered, front view, 16-bit detailed pixel art,
black outline, rich colors, transparent background, no text.
```

**Chocalho** (`chocalho.png`)
```
An old cow bell (a cowbell) made of dark bronze, worn and dented, hanging from a short brown leather
strap, with a small clapper visible inside and two tiny sound lines next to it. Single item icon for a
fantasy RPG inventory, centered, slight three-quarter view, 16-bit detailed pixel art, black outline,
rich colors, transparent background, no text.
```

**Pena de grifo** (`pena.png`)
```
One huge feather of a griffin, lying diagonally: golden-brown with a white tip and darker brown
stripes, a light shimmer of wind around it. Single item icon for a fantasy RPG inventory, centered,
16-bit detailed pixel art, black outline, rich colors, transparent background, no text.
```

**Trevo dourado** (`trevo.png`)
```
A four-leaf clover made of shiny gold, like a pendant, with a small gold ring at the top, sparkling
with two little stars. Single item icon for a fantasy RPG inventory, centered, front view, 16-bit
detailed pixel art, black outline, rich colors, transparent background, no text.
```

### Chão da floresta do Boitatá no jeito do pasto (Gemini) — 2026-11-28

O Erick gostou do chão da Vaca (uma faixa de chão pintada inteira, `prado`, e a mesma faixa com a vala
pintada em cada buraco, `prado_vala`) e quer o Boitatá igual. São 2 imagens, na ordem. Salvar em
`img/sprites/fundos/boitata/` (JPG). O Claude adapta o código (hoje o chão pintado só vale para o pasto) e
mede a linha dos pés quando elas chegarem.

**`prado`** (o chão da floresta queimada, onde o herói anda; 4:1; sem anexo)

```
Create an image. A long flat strip of forest ground for a 2D side-scrolling game, seen from the side
and slightly from above, where the character walks. A forest floor after a great fire, at night: dark
scorched earth and grey ash, burnt grass stubs, charred twigs and small black roots, a few small
stones, scattered glowing embers in orange and red, and here and there a few brave little sprouts of
green grass. The top edge is a ragged row of burnt grass stubs and ash. It gets darker toward the
bottom, almost black. Painterly hand-painted 2D game art with soft visible brush strokes and rich
detailed texture (not flat, not vector, not pixel art), like a dark modern fantasy indie platformer.
Night light: deep purple-blue shadows and a warm orange glow coming only from the embers, equally lit
from the left edge to the right edge (no big bright spot on either side). No characters, no animals,
no text. The same colors and light on the left side and on the right side, so the left and right edges
match and it repeats seamlessly. Plain solid white background above the ground. Very wide image,
aspect ratio 4:1.
```

**`prado_vala`** (o mesmo chão com o buraco; anexar **só** o `prado.jpg` aprovado acima)

```
Create an image. Edit the attached image. Keep EVERYTHING exactly the same: same size, same framing,
same ground texture, same brush strokes, same colors and the same light. Only add one thing: in the
exact center of the image, a narrow pit that crosses the whole strip from the top edge to the bottom
edge, about one tenth of the image width. On both sides of the pit the scorched ground curves down
over a rounded edge, with burnt roots and a few glowing embers hanging into it; inside the pit, dark
earth walls with ash and roots, getting darker toward the bottom until completely black. The left and
right edges of the image must stay exactly as in the original. Keep the plain white background above
the ground. Same aspect ratio as the attached image.
```

## 4.16 Fase da caverna: a noite e o pesadelo (Gemini e PixelLab) — 2026-11-28

Fase em **dois mundos** (caderno, p. 18 e notas da mestre): a **caverna acordada** (curta: entrada no fim do
dia, interior iluminado pela fogueira, que é o altar) e o **sonho**, onde mora o Fobétor (escadas impossíveis,
livros voando, engrenagens, névoa verde e roxa). Referências de cor: a pintura do local
`web/locais/09-a-caverna-a-noite.jpg` e a ilustração do chefe `web/bestiario/fobetor.jpg`.
Salvar tudo em `img/sprites/fundos/caverna/` (Gemini, JPG) ou `img/sprites/inimigos/<nome>/` e
`img/sprites/chefes/fobetor/` (PixelLab). (2026-11-28: as do sonho foram para `img/sprites/fundos/sonho/` com os nomes
que a ferramenta lê: `sonho_fundo` → `ceu`, `sonho_chao` → `prado`, `sonho_vala` → `prado_vala`; escada, livro e
caldeirão com o mesmo nome. Se refizer uma delas, salvar direto lá.) Mesmo esquema do pasto e do chão do Boitatá: **pintado, sem pixel
art** no cenário; personagens em pixel art no PixelLab. Ordem sugerida: as 5 da caverna, depois as 6 do sonho,
depois o PixelLab.

### Caverna (acordado)

**`ceu`** (16:9; o céu visto pela boca da caverna)

```
Create an image. The sky layer of a 2D side-scrolling game background, a fantasy night just after
dusk. Only SKY: deep violet at the top fading to a softer purple and a dusty lavender near the
bottom, a few long thin dark clouds, many small twinkling stars, some brighter ones in cyan and white.
No moon. Painterly hand-painted 2D game art with soft visible brush strokes, like a dark cozy modern
fantasy indie platformer. The left and right edges must match so it repeats seamlessly. No ground, no
trees, no mountains, no text. Wide image, aspect ratio 16:9.
```

**`longe`** (21:9; o que se vê lá fora, ao longe)

```
Create an image. The far background layer of a 2D side-scrolling game at night: a dark pine forest on
rolling hills seen from far away, in layered silhouettes of deep blue-purple, with low silvery mist
lying between the trees and a few rocky outcrops. The tops of the trees make a soft jagged edge.
Painterly hand-painted 2D game art with soft visible brush strokes and rich texture (not flat, not
vector, not pixel art), like a dark cozy modern fantasy indie platformer. Cool night light from the
sky, equally lit from the left edge to the right edge (no moon glow, no bright spot on either side).
No characters, no animals, no text. The left and right edges must match so it repeats seamlessly.
Plain solid #FF00FF magenta background everywhere above the forest (the whole sky area pure flat
magenta). Very wide image, aspect ratio 21:9.
```

**`perto`** (21:9; as paredes da caverna, com aberturas para o céu)

```
Create an image. The middle background layer of a 2D side-scrolling game: the inside walls of a big
rocky cave seen from inside, with huge rough rock pillars and arches in warm brown and grey, thick
twisted tree roots growing through the rock, long strands of pale green moss hanging from above, and
two or three wide openings in the rock where the night sky would show through. Warm orange firelight
softly touches the lower parts of the rock, cooler purple shadows higher up, all evenly lit from the
left edge to the right edge. Faint shadow shapes on the walls that look a little like claws and
reaching hands, very subtle. Painterly hand-painted 2D game art with soft visible brush strokes and
rich detailed texture (not flat, not vector, not pixel art), like a dark cozy modern fantasy indie
platformer. No characters, no animals, no text. The left and right edges must match so it repeats
seamlessly. Plain solid #FF00FF magenta inside the openings and everywhere the sky would be (pure
flat magenta, no glow on it). Very wide image, aspect ratio 21:9.
```

**`prado`** (4:1; o chão da caverna, onde o herói anda)

```
Create an image. A long flat strip of cave floor for a 2D side-scrolling game, seen from the side and
slightly from above, where the character walks. Packed brown earth and flat grey stones, small
pebbles, a few thin roots crossing the ground, little tufts of pale moss and tiny glowing blue
mushrooms here and there. The top edge is a ragged line of stones and moss. It gets darker toward the
bottom, almost black. Painterly hand-painted 2D game art with soft visible brush strokes and rich
detailed texture (not flat, not vector, not pixel art), like a dark cozy modern fantasy indie
platformer. Night inside a cave: warm orange firelight on the top surface, deep purple-brown shadows
below, equally lit from the left edge to the right edge (no big bright spot on either side). No
characters, no animals, no text. The same colors and light on the left side and on the right side, so
the left and right edges match and it repeats seamlessly. Plain solid white background above the
ground. Very wide image, aspect ratio 4:1.
```

**`prado_vala`** (o mesmo chão com uma fenda; anexar **só** o `prado.jpg` aprovado)

```
Create an image. Edit the attached image. Keep EVERYTHING exactly the same: same size, same framing,
same ground texture, same brush strokes, same colors and the same light. Only add one thing: in the
exact center of the image, a narrow crack in the cave floor that crosses the whole strip from the top
edge to the bottom edge, about one tenth of the image width. On both sides the rocky ground breaks
over a rough edge, with roots and moss hanging into it; inside the crack, dark rock walls getting
darker toward the bottom until completely black. The left and right edges of the image must stay
exactly as in the original. Keep the plain white background above the ground. Same aspect ratio as the
attached image.
```

**`fogueira`** (4:3; a fogueira do acampamento, que é o altar da fase; o fogo o jogo desenha)

```
Create an image. A campfire for a 2D side-scrolling game: a ring of round grey stones with a few
crossed logs in the middle, charred at the tips, glowing embers between them, and next to it a rolled
sleeping bag and a small travel backpack. NO flames (the game draws the fire). Seen from the side and
slightly from above. Painterly hand-painted 2D game art with soft visible brush strokes, warm orange
light on the stones. No characters, no text. Plain solid #FF00FF magenta background. Image aspect
ratio 4:3.
```

### Sonho (o mundo do Fobétor)

**`sonho_fundo`** (21:9; fundo inteiro, sem recorte)

```
Create an image. The background layer of a 2D side-scrolling game: a surreal dream world. Endless
impossible stone staircases twisting in every direction and floating in the air, broken stone columns,
giant faint clockwork gears turning in the distance, old books floating with their pages open, spiral
symbols glowing softly, all in a deep teal and green mist with touches of purple and magenta, tiny
stars like dust in the air. Dreamy and a little creepy, not gory. Painterly hand-painted 2D game art
with soft visible brush strokes and rich detail, like a dark modern fantasy indie platformer. Evenly
lit from the left edge to the right edge. No characters, no text. The left and right edges must match
so it repeats seamlessly. Very wide image, aspect ratio 21:9.
```

**`sonho_chao`** (4:1; o chão do sonho)

```
Create an image. A long flat strip of floor for a 2D side-scrolling game, seen from the side and
slightly from above, where the character walks, in a surreal dream world: old dark stone tiles, some
cracked and slightly tilted, thin glowing teal lines in the cracks, small wisps of green mist on top,
a few scattered loose book pages. The top edge is the uneven line of the tiles. It fades into dark
teal and then almost black toward the bottom. Painterly hand-painted 2D game art with soft visible
brush strokes and rich detailed texture (not flat, not vector, not pixel art), like a dark modern
fantasy indie platformer. Cool teal and purple dream light, equally lit from the left edge to the
right edge. No characters, no text. The same colors and light on the left and right sides, so the
edges match and it repeats seamlessly. Plain solid white background above the floor. Very wide image,
aspect ratio 4:1.
```

**`sonho_vala`** (o mesmo chão com um vão; anexar **só** o `sonho_chao.jpg` aprovado)

```
Create an image. Edit the attached image. Keep EVERYTHING exactly the same: same size, same framing,
same texture, same colors and the same light. Only add one thing: in the exact center of the image, a
gap where the stone tiles have broken off and fallen into a bottomless void, crossing the whole strip
from the top edge to the bottom edge, about one tenth of the image width. On both sides the broken
tiles end in a jagged edge with a few small stone pieces floating loose; inside, a dark teal void with
tiny stars, getting darker toward the bottom until black. The left and right edges must stay exactly as
in the original. Keep the plain white background above the floor. Same aspect ratio as the attached image.
```

**`escada`** (2:1; plataforma: um lance de escada flutuando)

```
Create an image. A short floating staircase of old dark stone for a 2D side-scrolling game, seen from
the side and slightly from above: five wide steps going up from left to right, the top of each step
flat and clearly visible (a character stands on them), the underside broken and rough with small
stones crumbling off and a faint teal glow underneath. Painterly hand-painted 2D game art with soft
visible brush strokes. No characters, no text. Plain solid #FF00FF magenta background. Image aspect
ratio 2:1.
```

**`livro`** (2:1; plataforma: um livro enorme aberto, flutuando)

```
Create an image. A huge old open book floating in the air, for a 2D side-scrolling game, seen from the
side and slightly from above, lying open and almost flat so its pages make a wide flat surface a
character can stand on: dark red leather cover, yellowed pages with faint unreadable scribbles (no
real letters), a ribbon bookmark hanging down, a soft teal glow under it. Painterly hand-painted 2D
game art with soft visible brush strokes. No characters, no text, no readable letters. Plain solid
#FF00FF magenta background. Image aspect ratio 2:1.
```

**`caldeirao`** (1:1; perigo no chão: caldeirão de veneno; as bolhas o jogo anima)

```
Create an image. A black iron witch cauldron on three short legs for a 2D side-scrolling game, full of
bubbling bright poison-green liquid with a soft green glow on the rim, a few bubbles on the surface,
green drips running down the outside. Seen from the side and slightly from above. Painterly
hand-painted 2D game art with soft visible brush strokes. No smoke, no characters, no text. Plain solid
#FF00FF magenta background. Image aspect ratio 1:1.
```

### PixelLab

**Mão de sombra** (inimigo; Create Character, Sidescroller, East, ~64 px; pasta `inimigos/mao_sombra`)

```
A creepy shadow hand monster for a dark fantasy game: a long black smoky arm rising from the ground
with a big clawed hand of living shadow, thin bony fingers, wisps of dark purple smoke around it, two
tiny glowing teal eyes on the back of the hand. Spooky but not gory. Side view, 16-bit detailed pixel
art, black outline, transparent background.
```

| Jogo | Quadros | Descrição |
|---|---|---|
| `parado` | 4 | `The shadow hand sways slowly from side to side, fingers twitching.` |
| `surgir` | 5 | `The shadow hand rises out of the ground from nothing, fingers opening.` |
| `agarrar` | 5 | `The shadow hand lunges forward and snaps its fingers shut, grabbing.` |
| `sumir` | 4 | `The shadow hand sinks back into the ground and fades into smoke.` |

**Fobétor** (chefe; Create Character, Sidescroller, East, o maior tamanho possível, ~128 px; pasta
`chefes/fobetor`; anexar `web/bestiario/fobetor.jpg` como referência se o PixelLab aceitar)

```
Fobetor, the god of nightmares, a tall floating ghostly figure for a dark fantasy game boss: a smooth
white porcelain mask with empty black eyes and a sad expression, long wild dark purple hair full of
tiny stars flowing upward like smoke, a tattered dark blue and deep red hooded robe in long ragged
strips, very long thin dark arms with sharp clawed fingers, no visible legs (the robe fades into dark
mist). Eerie and elegant, not gory. Side view, 16-bit detailed pixel art, black outline, transparent
background.
```

| Jogo | Quadros | Descrição |
|---|---|---|
| `flutuar` | 6 | `Floating in place, robe strips and hair drifting slowly, gently bobbing up and down.` |
| `arranhao` | 6 | `Lunges forward and slashes downward with the long clawed hand.` |
| `dardos` | 6 | `Raises one hand and flicks it forward, throwing a fan of small poison darts.` |
| `caldeirao` | 6 | `Spreads both arms wide and pulls them up, as if summoning something from the ground.` |
| `pesadelo` | 6 | `Throws the head back and opens the arms, the hair and robe swelling with darkness.` |
| `fraco` | 4 | `Hunched and flickering, the mask cracked, robe drooping, losing its shape.` |

O dardo, as bolhas do caldeirão, a névoa e as 3 luzes o jogo desenha.

## 4.17 Boca da caverna e névoa do Fobétor (Gemini) — 2026-11-28

Duas imagens que completam a fase da caverna. Enquanto não chegam, o jogo desenha versões provisórias.

**`entrada`** (1:1; salvar em `img/sprites/fundos/caverna/entrada.jpg`). É a borda da boca da caverna: o herói vem
da floresta pela esquerda e entra por baixo dela. O jogo prende a imagem no chão, na entrada; o interior e a
floresta aparecem pelo magenta.

```
Create an image. The rocky rim of a big cave mouth for a 2D side-scrolling game, seen from the side: a thick
rough rock pillar on the left that rises from the ground and curves to the right at the top into a heavy
rock ceiling overhang, like an upside-down L or half of an arch. Warm brown and grey rock with deep cracks,
thick twisted tree roots growing over the edge, long strands of pale green moss and a few vines hanging
from the ceiling edge, a little grass and small ferns at the foot of the pillar. Soft purple dusk light on
the outer (left) face of the rock, warm orange firelight on the inner (right) face. Painterly hand-painted
2D game art with soft visible brush strokes and rich detailed texture (not flat, not vector, not pixel art),
like a dark cozy modern fantasy indie platformer. No characters, no animals, no text. Plain solid #FF00FF
magenta everywhere else: outside the cave on the left and inside the cave under the ceiling (pure flat
magenta, no glow on it). Image aspect ratio 1:1.
```

**`nevoa`** (1:1; salvar em `img/sprites/fundos/sonho/nevoa.jpg`). Um rolo de fumaça preta. O jogo espalha
vários em volta do Fobétor, girando, e o branco do fundo some sozinho. Não precisa recortar.

```
Create an image. A single thick puff of black smoke, like a rolling cloud of dark mist, round and soft, with
wispy curling edges that fade out gently, very dark charcoal black in the middle with hints of deep purple,
centered in the image with plenty of empty space around it. Painterly hand-painted 2D game art with soft
visible brush strokes. Nothing else in the image: no characters, no ground, no text. Plain solid pure white
background (#FFFFFF) all around. Image aspect ratio 1:1.
```

## 4.18 Interior da caverna e sala do caldeirão (Gemini) — 2026-11-28

**`interior`** (21:9; salvar em `img/sprites/fundos/caverna/interior.jpg`). O fundo de dentro da caverna, no lugar
das paredes com buracos (Erick: "olha como referência o fundo dos cogumelos"). **Anexar como referência de estilo**
o `img/sprites/fundos/vaca/sala_fundo.jpg` (a caverna de cogumelos verdes). A imagem inteira aparece, sem recorte;
o jogo repete na horizontal.

```
Create an image. Use the attached image only as a style reference (same painterly look, same sense of depth
and glowing mushrooms), but make a new scene. The background layer of a 2D side-scrolling game: the inside of
a deep cave, seen from inside, looking into its depth. Wide rocky chambers and low tunnels receding into
darkness, rough rock arches and pillars with thick twisted roots and long strands of pale green moss, a few
stalactites, and the floor of the far chambers covered with hundreds of small glowing blue mushrooms that get
smaller and dimmer with distance, some bigger glowing blue mushrooms near the walls. Soft blue and teal glow
from the mushrooms, deep purple-brown shadows, a little warm orange firelight only on the lowest near rocks.
Painterly hand-painted 2D game art with soft visible brush strokes and rich detailed texture (not flat, not
vector, not pixel art), like a dark cozy modern fantasy indie platformer. Evenly lit from the left edge to the
right edge (no big bright spot on either side). No characters, no animals, no text. The left and right edges
must match so it repeats seamlessly. Very wide image, aspect ratio 21:9.
```

**`sala_fundo`** (21:9; salvar em `img/sprites/fundos/sonho/sala_fundo.jpg`; opcional). A sala secreta do sonho, no
fundo do caldeirão. Sem ela, o jogo usa a caverna de cogumelos azuis do Boitatá.

```
Create an image. Use the attached image only as a style reference (same painterly look and depth), but make a
new scene. The background of a secret room in a surreal dream for a 2D side-scrolling game: the inside of a
giant witch's cauldron turned into a hidden cave, with curved black iron walls covered in old rivets, glowing
poison-green pools and puddles on the far floor, small potion bottles and old books floating in the air,
green and purple mist, tiny stars like dust, and a soft green glow coming from above (the mouth of the
cauldron, far up). Dreamy and a little creepy, not gory. Painterly hand-painted 2D game art with soft visible
brush strokes and rich detail, like a dark modern fantasy indie platformer. No characters, no text. Very wide
image, aspect ratio 21:9.
```

## 4.19 Fundo de dentro da caverna, sombrio e de pedra (Gemini) — 2026-11-28

A imagem da seção 4.18 (cogumelos azuis) virou o fundo da sala secreta do sonho, no caldeirão (e, por enquanto,
também da sala do Boitatá). Para dentro da caverna, o Erick pediu algo bem sombrio e rochoso.

**`interior`** (21:9; salvar em `img/sprites/fundos/caverna/interior.jpg`). Pode anexar a `entrada` como
referência de estilo.

```
Create an image. Use the attached image only as a style reference (same painterly look and rock texture), but
make a new scene. The background layer of a 2D side-scrolling game: deep inside a dark, gloomy cave, seen from
inside. Huge jagged rock walls and heavy columns of cracked dark grey and brown stone, sharp stalactites hanging
from a low rocky ceiling, narrow crevices and black tunnels disappearing into total darkness, fallen boulders,
a few dry dead roots coming through the cracks, wet rock with faint cold reflections. Almost no color: cold
grey-blue and deep purple shadows, very dark, with only a faint dim light on the nearest rock edges. Ominous and
oppressive, a little scary but not gory. Painterly hand-painted 2D game art with soft visible brush strokes and
rich detailed rock texture (not flat, not vector, not pixel art), like a dark modern fantasy indie platformer.
Evenly lit from the left edge to the right edge. No characters, no animals, no mushrooms, no text. The left and
right edges must match so it repeats seamlessly. Very wide image, aspect ratio 21:9.
```

**`sala_fundo` do Boitatá** (21:9; salvar em `img/sprites/fundos/boitata/sala_fundo.jpg`; opcional). A sala secreta
da floresta queimada, para não repetir a do sonho. Anexar a imagem dos cogumelos azuis como referência de estilo.

```
Create an image. Use the attached image only as a style reference (same painterly look and glowing mushrooms),
but make a new scene. The background of a secret cave under a burnt forest for a 2D side-scrolling game: a
hollow under the roots of giant charred trees, black burnt roots twisting across the ceiling and walls, glowing
blue mushrooms covering the floor and climbing the roots, a few tiny orange embers floating in the air, ash on
the ground, a deep tunnel in the middle fading into darkness. Blue glow from the mushrooms against warm dark
brown and charcoal. Painterly hand-painted 2D game art with soft visible brush strokes and rich detail, like a
dark cozy modern fantasy indie platformer. No characters, no text. Very wide image, aspect ratio 21:9.
```

## 4.20 Floresta do arqueiro: o Robin Hood (Gemini e PixelLab) — 2026-12-02

Fase nova (Erick e Milena, 2026-12-02), entre o pasto e a caverna no mapa: uma floresta **verde e viva**, o oposto
da floresta queimada do Boitatá. Referência de cor e clima: a ilustração do bestiário `web/bestiario/robin-hood.jpg`
(carvalhos antigos cheios de musgo, samambaias, ruínas de pedra cobertas de hera, luz dourada entrando entre as
folhas). Mesmo esquema das outras fases: **cenário pintado no Gemini, sem pixel art**; personagens em pixel art no
PixelLab. Salvar o cenário em `img/sprites/fundos/robin/` (JPG) e os personagens em `img/sprites/chefes/robin/` e
`img/sprites/inimigos/<nome>/`. Até chegarem, o jogo usa as árvores e o chão do pasto e desenha o Robin, os bandidos
e os corvos. Ordem sugerida: `ceu`, `longe`, `perto`, `prado` (e depois `prado_vala` com o `prado` anexado), as 4
peças da árvore (tronco primeiro), e o PixelLab por último.

### Cenário (Gemini)

**`ceu`** (16:9)

```
Create an image. The sky layer of a 2D side-scrolling game background, seen through the canopy of an old
green forest in the late afternoon: soft warm golden light, pale yellow-green haze, a few bright gaps in the
leaves at the very top, light rays slanting down. Only the sky and the light: no trees in front, no ground,
no text. Painterly hand-painted 2D game art with soft visible brush strokes, like a cozy modern fantasy indie
platformer. The left and right edges must match so it repeats seamlessly. Wide image, aspect ratio 16:9.
```

**`longe`** (21:9; anexar o `robin-hood.jpg` como referência de estilo)

```
Create an image. Use the attached image only as a style reference (same painterly look and colors), but make
a new scene. The far background layer of a 2D side-scrolling game: a deep old forest seen from far away, rows
of huge ancient oaks fading into soft green-gold mist, light rays between the trunks, a ruined stone arch
covered in ivy half hidden among the trees. Soft and hazy, lower contrast than the front layers. Evenly lit
from the left edge to the right edge. No characters, no animals, no text. The left and right edges must match
so it repeats seamlessly. Plain solid #FF00FF magenta background everywhere above the treetops. Very wide
image, aspect ratio 21:9.
```

**`perto`** (21:9; anexar o `robin-hood.jpg`)

```
Create an image. Use the attached image only as a style reference, but make a new scene. The middle background
layer of a 2D side-scrolling game: big twisted mossy oak trunks and hanging roots close to the viewer, long
strands of moss hanging from the branches, ferns and small glowing blue and purple mushrooms at the bottom, a
few old wooden targets with arrows stuck in them, a rope bridge high between two trees. Rich green and warm
brown, golden light spots. Evenly lit from the left edge to the right edge. No characters, no text. The left
and right edges must match so it repeats seamlessly. Plain solid #FF00FF magenta background in the gaps
between the trees (where the far layer will show). Very wide image, aspect ratio 21:9.
```

**`prado`** (4:1; o chão onde o herói anda)

```
Create an image. A long strip of forest floor for a 2D side-scrolling game, seen from the side: a mossy dirt
path with thick old roots crossing it, ferns, clover, fallen leaves and small stones, the top edge is the grass
line where the hero walks, flat and even across the whole image. Below the surface, dark rich earth with roots.
Warm afternoon light. Painterly hand-painted 2D game art with soft visible brush strokes, like a cozy modern
fantasy indie platformer. The left and right edges must match so it repeats seamlessly. No characters, no
text. Very wide image, aspect ratio 4:1.
```

**`prado_vala`** (o mesmo chão com um buraco; anexar **só** o `prado.jpg` aprovado)

```
Create an image. The same forest floor strip as the attached image (same colors, same light, same style), but
with one gap in the middle: the path breaks off with a crumbling earth edge on both sides, roots and dirt
falling into the hole, and the hole goes down into deep darkness. The grass line on the left and right of the
gap stays exactly at the same height as in the attached image. Painterly hand-painted 2D game art. No
characters, no text. Very wide image, aspect ratio 4:1.
```

**Árvores (4 peças, fundo magenta; gerar o tronco primeiro e anexar nas outras três)**

**`arvore_tronco`** (1:3)

```
Create an image. A straight vertical section of a huge ancient oak trunk from an old green forest, dark brown
bark with deep grooves, thick patches of bright green moss and a little ivy climbing it, warm golden light on
the right side. Only the middle of the trunk: no roots, no branches, no leaves, no top. The top and bottom edges
must match so the image can be repeated vertically (seamless vertical tile). Side view, straight and centered,
plain solid #FF00FF magenta background on both sides, no shadow, no text. Painterly 2D game art style. Tall
portrait image, aspect ratio 1:3.
```

**`arvore_raiz`** (2:1; anexar o tronco)

```
Create an image. The base of the same huge oak trunk (same bark, same moss, same colors as the attached trunk)
with thick mossy roots spreading to both sides and gripping the ground, a few ferns between the roots. The
trunk is cut straight at the top (it continues upward in the game) and has the same width as the trunk
section. Side view, centered, plain solid #FF00FF magenta background, no ground, no shadow, no text. Painterly
2D game art style. Wide image, aspect ratio 2:1.
```

**`arvore_galho`** (4:1; anexar o tronco)

```
Create an image. One thick horizontal branch of the same oak (same bark and moss as the attached trunk),
growing from the left edge of the image to the right, where it ends in a rounded tip with a cluster of green
leaves. The TOP of the branch must be flat and straight like a walkable ledge, with nothing sticking up above
it. Long strands of moss and a few leaves hang only BELOW the branch. Side view, plain solid #FF00FF magenta
background, no shadow, no text. Painterly 2D game art style. Very wide image, aspect ratio 4:1.
```

**`arvore_copa`** (3:2; anexar o tronco)

```
Create an image. The big leafy crown of the same old oak (same colors as the attached trunk), seen from the
side: a wide full canopy of clustered leaf clumps, deep green in the shadows, golden yellow-green where the
afternoon light hits the top, a few strands of moss hanging from the bottom. NO trunk and NO branches visible
anywhere: the underside is a continuous mass of leaves, darker at the bottom center. Plain solid #FF00FF magenta
background, no shadow, no text. Painterly 2D game art style. Wide image, aspect ratio 3:2.
```

### PixelLab

**Robin Hood** (chefe; Create Character, Sidescroller, East, ~96 px, do mesmo tamanho dos heróis ou um pouco
maior; pasta `chefes/robin`; anexar `web/bestiario/robin-hood.jpg` como referência se o PixelLab aceitar)

```
Robin Hood, a famous forest archer for a fantasy game boss: a young man in a long dark green hooded cloak with
torn edges, green tunic with leather straps, a belt with pouches and a dagger, brown trousers and tall leather
boots, a quiver of arrows with green feathers on his back, a long wooden bow in his hand. Confident, quick and
dangerous. Side view, 16-bit detailed pixel art, black outline, transparent background.
```

| Jogo | Quadros | Descrição |
|---|---|---|
| `parado` | 4 | `Standing on a branch, bow lowered, cloak moving a little in the wind.` |
| `atirar` | 6 | `Draws the bow, aims forward and shoots one arrow.` |
| `tripla` | 6 | `Draws three arrows at once and shoots them in a fan.` |
| `pular` | 6 | `Jumps and does a fast forward somersault in the air, cloak flying.` |
| `facada` | 6 | `Leaps down and stabs forward with the dagger.` |
| `recarregar` | 4 | `Reaches back to the quiver and pulls out new arrows, bow lowered.` |
| `tonto` | 4 | `Dizzy after missing, swaying on his feet, head shaking.` |
| `fraco` | 4 | `Falls to his knees, drops the bow and fades into silver dust.` |

**Bandido do bando** (inimigo; Create Character, Sidescroller, East, ~64 px; pasta `inimigos/bandido`)

```
A forest bandit from Robin Hood's gang for a fantasy game: a scruffy man in a brown-green hood and patched
tunic, a red cloth covering his mouth, holding a wooden slingshot. Side view, 16-bit detailed pixel art,
black outline, transparent background.
```

| Jogo | Quadros | Descrição |
|---|---|---|
| `andar` | 6 | `Walks forward, slingshot in hand.` |
| `atirar` | 5 | `Stops, pulls the slingshot back and shoots a stone.` |

**Corvo** (inimigo; Create Character, Sidescroller, East, ~48 px; pasta `inimigos/corvo`)

```
A big black crow with glossy feathers, a yellow beak and small red eyes, for a fantasy game. Side view,
16-bit detailed pixel art, black outline, transparent background.
```

| Jogo | Quadros | Descrição |
|---|---|---|
| `voar` | 6 | `Flying in place, flapping its wings.` |

**Ícone do Sapato alado** (64×64, como os outros ícones da seção 4.15; salvar em `img/sprites/objetos/itens/sapato.png`)

```
A single light leather shoe with a small white feathered wing on the heel, glowing softly, fantasy game item
icon, 16-bit pixel art, black outline, transparent background.
```

A flecha, as pedras do estilingue e o pó prateado o jogo desenha.

## 4.21 Floresta do arqueiro: árvore inteira e chão novo (Gemini) — 2026-12-02

Pedido do Erick depois de ver a fase: a árvore montada com peças (tronco repetido, raiz e copa) ficou "remendada", e o
chão (`prado`) ficou com uma faixa de grama lisa por cima de um corte de terra. A árvore passa a ser **uma imagem
só** (raiz, tronco e copa juntos). Os **galhos continuam separados**, porque cada árvore tem plataformas em alturas
diferentes; o jogo os encaixa no tronco. Salvar em `img/sprites/fundos/robin/`. Pode anexar o `perto.jpg` da fase
como referência de estilo.

**`arvore_inteira`** (9:16, fundo magenta)

```
Create an image. One whole ancient oak tree for a 2D side-scrolling game, seen from the side: thick mossy roots
spreading at the bottom and gripping the ground, ferns between the roots, ONE straight vertical trunk with deep
bark grooves, patches of bright green moss and a little ivy, and a big full leafy canopy at the top, golden
yellow-green where the afternoon light hits and deep green in the shadows, a few strands of moss hanging from the
bottom of the canopy. IMPORTANT: NO side branches at all on the trunk (the game adds walkable branches later); the
trunk keeps almost the same width from the roots up to the canopy, with straight sides, and the trunk is clearly
visible for at least half of the image height between the roots and the canopy. Centered, plain solid #FF00FF
magenta background everywhere around the tree, no ground, no shadow, no text. Painterly hand-painted 2D game art
with soft visible brush strokes and rich detail, same style as the attached image. Tall portrait image, aspect
ratio 9:16.
```

(Opcional: uma segunda árvore com o mesmo prompt e "a slightly different shape: the canopy leaning to one side,
an old hollow in the trunk", salva como `arvore_inteira2`, para as árvores não ficarem todas iguais.)

**`arvore_galho`** (4:1, fundo magenta; anexar a `arvore_inteira`) — refazer, para encaixar no tronco sem emenda

```
Create an image. One thick horizontal branch of the same oak as the attached tree (same bark, same moss, same
colors), growing from the left edge of the image to the right, where it ends in a rounded tip with a cluster of
green leaves. At the left edge the branch is thickest and its bark fades out softly, as if it grows out from
behind a trunk (no cut, no vertical piece of trunk, no stump at the left). The TOP of the branch must be flat and
straight like a walkable ledge, with nothing sticking up above it. Long strands of moss and a few leaves hang
only BELOW the branch. Side view, plain solid #FF00FF magenta background, no shadow, no text. Painterly 2D game
art style. Very wide image, aspect ratio 4:1.
```

**`prado`** (4:1) — refazer

```
Create an image. A long flat strip of forest floor for a 2D side-scrolling game, seen from the side and slightly
from above, where the character walks. A soft mossy path with fallen leaves, clover, small stones and a few thin
roots crossing it; the top edge is a ragged natural line of grass tufts, small ferns and moss (not a straight
flat band). Below the path the ground goes into dark rich earth with roots, getting darker toward the bottom,
almost black. Painterly hand-painted 2D game art with soft visible brush strokes and rich detailed texture (not
flat, not vector, not pixel art), like a cozy modern fantasy indie platformer. Warm golden afternoon light on
the top surface, equally lit from the left edge to the right edge (no big bright spot on either side). No
characters, no animals, no text. The same colors and light on the left side and on the right side, so the left
and right edges match and it repeats seamlessly. Plain solid white background above the ground. Very wide
image, aspect ratio 4:1.
```

**`prado_vala`** (anexar **só** o `prado.jpg` novo aprovado)

```
Create an image. Edit the attached image. Keep EVERYTHING exactly the same: same size, same framing, same ground
texture, same brush strokes, same colors and the same light. Only add one thing: in the exact center of the
image, a hole in the forest floor that crosses the whole strip from the top edge to the bottom edge, about one
eighth of the image width. On both sides the ground breaks over a crumbling earth edge, with roots and moss
hanging into it; inside the hole, dark earth walls getting darker toward the bottom until completely black. The
grass and moss on the top edge must be broken at the hole (the hole is open at the top). The left and right
edges of the image must stay exactly as in the original. Keep the plain white background above the ground. Same
aspect ratio as the attached image.
```

Quando chegarem, o Claude liga a `arvore_inteira` no motor (a árvore deixa de ser montada com tronco, raiz e copa)
e acerta `pradoPes` e `pv` do chão novo.

## 4.22 Floresta do arqueiro: o `perto` em sequência (Gemini) — 2026-12-03

Pedido do Erick: em vez de uma imagem de `perto` repetida pela fase inteira, uma **sequência** em que cada imagem
continua a anterior para a direita, e o cenário conta a caminhada (entrada, ruínas, riacho, posto dos bandidos,
treino, acampamento, o carvalho do Robin). O Gemini não faz uma imagem tão larga de uma vez (o máximo é 21:9), e a
camada `perto` anda a 55% da câmera: as 10 telas da fase pedem umas 6 telas de `perto`, ou seja, o `perto` atual
mais 6 continuações. O jogo emenda as imagens na ordem (`perto`, `perto2`, `perto3`...). Como o Gemini não copia a borda da
anterior (põe uma árvore parecida, e a mistura deixava um fantasma), cada continuação é feita assim: o Gemini recebe
uma tela com o **último terço da imagem anterior à esquerda e o resto branco**, e pinta só o branco; depois o
terço da esquerda recebe os pixels originais. Na fase, `emenda: 1/3` (o terço repetido é idêntico). Gerado pelo
Claude com `ferramentas/gerar_imagem_gemini.py --continuar` (API do Gemini; chave em `GEMINI_API_KEY`). Se faltar imagem, a
faixa volta ao começo. Salvar em `img/sprites/fundos/robin/` como `perto2.jpg`, `perto3.jpg`... (anexar sempre a
imagem anterior **original do Gemini**, com o magenta). Para testar, bastam `perto2` e `perto3`.

**`perto2`** (`--continuar perto.jpg`: anexar a tela com o último terço do `perto` e o resto branco)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted forest scene; the rest of the image (the right
two thirds) is empty flat white. Fill ONLY the white area, continuing the forest scene to the right as if the camera
kept walking along the same path: the trees, moss, roots and ground at the edge of the painted part must continue
naturally into the new part, with no seam. Do not change the left third at all. In the new part: old stone ruins
covered in ivy and moss, a broken stone arch, a huge hollow oak trunk with a dark opening. Keep the same painterly
style and brush strokes, the same golden afternoon light, the same colors, the same scale of the trees and the same
height of the ground at the bottom. Plain solid #FF00FF magenta background in the gaps between the trees (where the
far layer shows), exactly like the painted part. No characters, no text. Same size and aspect ratio as the attached
image (21:9).
```

**`perto3`** (`--continuar perto2.jpg`: anexar a tela com o último terço do `perto2` e o resto branco)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted forest scene; the rest of the image (the right
two thirds) is empty flat white. Fill ONLY the white area, continuing the forest scene to the right as if the camera
kept walking along the same path: the trees, moss, roots and ground at the edge of the painted part must continue
naturally into the new part, with no seam. Do not change the left third at all. In the new part: a small stream
crossing the forest behind the trees, a little waterfall over mossy rocks, a simple wooden footbridge over the
water. Keep the same painterly style and brush strokes, the same golden afternoon light, the same colors, the same
scale of the trees and the same height of the ground at the bottom. Plain solid #FF00FF magenta background in the
gaps between the trees (where the far layer shows), exactly like the painted part. No characters, no text. Same size
and aspect ratio as the attached image (21:9).
```

**`perto4`** (`--continuar perto3.jpg`: anexar a tela com o último terço do `perto3` e o resto branco)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted forest scene; the rest of the image (the right
two thirds) is empty flat white. Fill ONLY the white area, continuing the forest scene to the right as if the camera
kept walking along the same path: the trees, moss, roots and ground at the edge of the painted part must continue
naturally into the new part, with no seam. Do not change the left third at all. In the new part: a bandit lookout: a
rough wooden platform built between two trunks, rope ladders, wooden crates, sacks and a few hanging lanterns. Keep
the same painterly style and brush strokes, the same golden afternoon light, the same colors, the same scale of the
trees and the same height of the ground at the bottom. Plain solid #FF00FF magenta background in the gaps between
the trees (where the far layer shows), exactly like the painted part. No characters, no text. Same size and aspect
ratio as the attached image (21:9).
```

**`perto5`** (`--continuar perto4.jpg`: anexar a tela com o último terço do `perto4` e o resto branco)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted forest scene; the rest of the image (the right
two thirds) is empty flat white. Fill ONLY the white area, continuing the forest scene to the right as if the camera
kept walking along the same path: the trees, moss, roots and ground at the edge of the painted part must continue
naturally into the new part, with no seam. Do not change the left third at all. In the new part: an archery training
ground: many old wooden targets full of arrows, straw bales with arrows stuck in them, a barrel full of arrows, a
green banner hanging from a branch. Keep the same painterly style and brush strokes, the same golden afternoon
light, the same colors, the same scale of the trees and the same height of the ground at the bottom. Plain solid
#FF00FF magenta background in the gaps between the trees (where the far layer shows), exactly like the painted part.
No characters, no text. Same size and aspect ratio as the attached image (21:9).
```

**`perto6`** (`--continuar perto5.jpg`: anexar a tela com o último terço do `perto5` e o resto branco)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted forest scene; the rest of the image (the right
two thirds) is empty flat white. Fill ONLY the white area, continuing the forest scene to the right as if the camera
kept walking along the same path: the trees, moss, roots and ground at the edge of the painted part must continue
naturally into the new part, with no seam. Do not change the left third at all. In the new part: an outlaw camp:
tents of green canvas, a campfire with a thin line of smoke, a cooking pot, green hooded cloaks hanging on a rope
between trees. Keep the same painterly style and brush strokes, the same golden afternoon light, the same colors,
the same scale of the trees and the same height of the ground at the bottom. Plain solid #FF00FF magenta background
in the gaps between the trees (where the far layer shows), exactly like the painted part. No characters, no text.
Same size and aspect ratio as the attached image (21:9).
```

**`perto7`** (`--continuar perto6.jpg`: anexar a tela com o último terço do `perto6` e o resto branco)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted forest scene; the rest of the image (the right
two thirds) is empty flat white. Fill ONLY the white area, continuing the forest scene to the right as if the camera
kept walking along the same path: the trees, moss, roots and ground at the edge of the painted part must continue
naturally into the new part, with no seam. Do not change the left third at all. In the new part: the biggest and
oldest oak of the forest, with lanterns hanging from its branches and rope ladders going up into the canopy (this is
where the hero meets the archer). Keep the same painterly style and brush strokes, the same golden afternoon light,
the same colors, the same scale of the trees and the same height of the ground at the bottom. Plain solid #FF00FF
magenta background in the gaps between the trees (where the far layer shows), exactly like the painted part. No
characters, no text. Same size and aspect ratio as the attached image (21:9).
```

**`perto8`** (`--continuar perto7.jpg`: anexar a tela com o último terço do `perto7` e o resto branco)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted forest scene; the rest of the image (the right
two thirds) is empty flat white. Fill ONLY the white area, continuing the forest scene to the right as if the camera
kept walking along the same path: the trees, moss, roots and ground at the edge of the painted part must continue
naturally into the new part, with no seam. Do not change the left third at all. In the new part: the far side of the clearing of the giant oak: more huge ancient oaks very close together, roots like walls, a few lanterns on ropes, the forest getting darker and denser (the end of the path). Keep the same painterly style and brush strokes, the same golden afternoon light,
the same colors, the same scale of the trees and the same height of the ground at the bottom. Plain solid #FF00FF
magenta background in the gaps between the trees (where the far layer shows), exactly like the painted part. No
characters, no text. Same size and aspect ratio as the attached image (21:9).
```

(O `perto8` cobre o fim da arena: a faixa precisa de umas 5,7 telas e 7 imagens dão 5.)

## 4.23 Floresta do arqueiro: o esconderijo do bando e o javali (Gemini, gerado pelo Claude) — 2026-12-12

Sala secreta da floresta (Erick, 2026-12-12: "telas secretas"): embaixo de um dos buracos, a toca onde o bando
guarda o que rouba. Guardião novo (cada sala tem o seu): um **javali** que dorme no canto, acorda, raspa o chão e
dispara em linha reta; batendo na parede, fica tonto e apanha mais. Gerados pelo Claude com
`ferramentas/gerar_imagem_gemini.py` (modelo `gemini-3.1-flash-image`).

**`sala_fundo`** (21:9; `img/sprites/fundos/robin/sala_fundo.jpg`; `--estilo perto.jpg`)

```
Create an image. The background of a secret hideout for a 2D side-scrolling game: a big hollow cave dug under the
roots of a giant ancient oak, where a band of forest outlaws hides the treasure they took from the rich. Thick
twisted roots form the ceiling and the walls, with moss and hanging lanterns giving a warm orange light; in the
back, open wooden chests overflowing with gold coins, sacks of coins, golden goblets and candlesticks, a rough
wooden table with a map, candles and a bow, barrels of arrows, a green banner with a white arrow on the wall,
a narrow tunnel in the middle fading into darkness. Warm gold and amber light against deep brown and green
shadows. Painterly hand-painted 2D game art with soft visible brush strokes and rich detail (not flat, not vector,
not pixel art), like a cozy modern fantasy indie platformer. No characters, no animals, no text. Very wide image,
aspect ratio 21:9.
```

**`javali`** (1:1; `img/sprites/inimigos/javali/andar/frame_000.png`, o fundo sai no recorte)

```
Create an image. A single big angry wild boar for a 2D side-scrolling game, seen exactly from the side, facing
right, standing on its four legs, head low and ready to charge: dark brown bristly fur, a ridge of stiff hair on
the back, two curved white tusks, small red eyes, muddy hooves. Pixel art sprite, clean and readable, with a dark
outline, same style as a modern pixel art platformer. Centered, whole body visible, plain solid #FF00FF magenta
background everywhere around it, no ground, no shadow, no text. Square image, aspect ratio 1:1.
```

## 4.24 A chegada ao mundo espiritual: a fase da Mula sem cabeça (Gemini, gerado pelo Claude) — 2026-12-12

Fase nova (Erick, 2026-12-12: "monte tudo que precisar para dar andamento no projeto"). O caminho começa no portal da
chegada (ilustração `web/locais/03-a-chegada-ao-mundo-espiritual.jpg`: floresta mágica ao entardecer, duas luas e
constelações no céu, névoa, luzinhas) e termina no pasto onde a Mula sem cabeça protege as fazendas (bestiário). O
chão (`prado`, `prado_vala`) e a árvore (`carvalho`) são **edições** das imagens da floresta do arqueiro (mesma forma,
outra luz), para valerem as mesmas medidas do jogo. Imagens em `img/sprites/fundos/mula/`; a Mula em
`img/sprites/chefes/mula/`, o lobo em `img/sprites/inimigos/lobo/`. Tudo gerado pelo Claude com
`ferramentas/gerar_imagem_gemini.py` (modelo `gemini-3.1-flash-image`).


**`ceu`** (16:9)

```
Create an image. The sky layer of a 2D side-scrolling game background, a magical twilight sky over an enchanted
forest: deep blue and violet fading to a soft pink glow near the bottom, two moons (one big and pale, one small),
faint glowing constellations drawn with thin lines between the stars, soft wispy clouds. Only the sky: no trees, no
ground, no text. Painterly hand-painted 2D game art with soft visible brush strokes and rich detail (not flat, not
vector, not pixel art), like a cozy modern fantasy indie platformer. The left and right edges must match so it
repeats seamlessly. Wide image, aspect ratio 16:9.
```

**`longe`** (21:9; `--estilo` com a ilustração da chegada)

```
Create an image. The far background layer of a 2D side-scrolling game: an enchanted forest seen from far away at
twilight, rows of tall ancient trees with soft rounded canopies fading into blue mist, tiny glowing lights floating
among them, a soft violet haze. Soft and hazy, lower contrast than the front layers. Evenly lit from the left edge
to the right edge. No characters, no animals, no text. The left and right edges must match so it repeats seamlessly.
Plain solid #FF00FF magenta background everywhere above the treetops. Painterly hand-painted 2D game art with soft
visible brush strokes and rich detail (not flat, not vector, not pixel art), like a cozy modern fantasy indie
platformer. Very wide image, aspect ratio 21:9.
```

**`perto`** (21:9; `--estilo` com a ilustração da chegada)

```
Create an image. The middle background layer of a 2D side-scrolling game, the arrival in a magical spirit world at
twilight: on the left, a big glowing magical portal, a vertical ring of swirling golden and blue light standing
between the roots of two huge ancient trees; then big twisted trunks with glowing blue-green moss, hanging vines,
giant ferns, floating tiny lights and low mist near the ground. Cool blue and violet light with soft pink and golden
glows. Evenly lit from the left edge to the right edge. No characters, no text. Plain solid #FF00FF magenta
background in the gaps between the trees and above them (where the far layer will show). Painterly hand-painted 2D
game art with soft visible brush strokes and rich detail (not flat, not vector, not pixel art), like a cozy modern
fantasy indie platformer. Very wide image, aspect ratio 21:9.
```

**`perto2`** (`--continuar perto.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same path: everything at the edge of the painted part must continue naturally into the new part,
with no seam. Do not change the left third at all. In the new part: a deep magical forest: giant ancient trees with
glowing blue-green moss, tiny floating lights like fireflies, hanging vines and big ferns. Keep the same painterly
style and brush strokes, the same magical twilight light (cool blue and violet with a soft pink glow low in the
sky), the same colors, the same scale and the same height of the ground at the bottom. Plain solid #FF00FF magenta
background in the gaps between the trees and above them (where the far layer shows), exactly like the painted part.
No characters, no text. Same size and aspect ratio as the attached image (21:9).
```

**`perto3`** (`--continuar perto2.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same path: everything at the edge of the painted part must continue naturally into the new part,
with no seam. Do not change the left third at all. In the new part: an old stone path between the trees with a few
tall standing stones carved with glowing constellations, mist on the ground. Keep the same painterly style and brush
strokes, the same magical twilight light (cool blue and violet with a soft pink glow low in the sky), the same
colors, the same scale and the same height of the ground at the bottom. Plain solid #FF00FF magenta background in
the gaps between the trees and above them (where the far layer shows), exactly like the painted part. No characters,
no text. Same size and aspect ratio as the attached image (21:9).
```

**`perto4`** (`--continuar perto3.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same path: everything at the edge of the painted part must continue naturally into the new part,
with no seam. Do not change the left third at all. In the new part: the forest getting thinner: a crooked old wooden
signpost, an abandoned wooden cart with a broken wheel, bushes with small silver flowers. Keep the same painterly
style and brush strokes, the same magical twilight light (cool blue and violet with a soft pink glow low in the
sky), the same colors, the same scale and the same height of the ground at the bottom. Plain solid #FF00FF magenta
background in the gaps between the trees and above them (where the far layer shows), exactly like the painted part.
No characters, no text. Same size and aspect ratio as the attached image (21:9).
```

**`perto5`** (`--continuar perto4.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same path: everything at the edge of the painted part must continue naturally into the new part,
with no seam. Do not change the left third at all. In the new part: the edge of the forest opening to farmland: an
old wooden fence, a scarecrow, and far away a small farmhouse with one warm lit window. Keep the same painterly
style and brush strokes, the same magical twilight light (cool blue and violet with a soft pink glow low in the
sky), the same colors, the same scale and the same height of the ground at the bottom. Plain solid #FF00FF magenta
background in the gaps between the trees and above them (where the far layer shows), exactly like the painted part.
No characters, no text. Same size and aspect ratio as the attached image (21:9).
```

**`perto6`** (`--continuar perto5.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same path: everything at the edge of the painted part must continue naturally into the new part,
with no seam. Do not change the left third at all. In the new part: farmland at twilight: a field of tall silvery
wheat, a big old wooden barn, a stone water well. Keep the same painterly style and brush strokes, the same magical
twilight light (cool blue and violet with a soft pink glow low in the sky), the same colors, the same scale and the
same height of the ground at the bottom. Plain solid #FF00FF magenta background in the gaps between the trees and
above them (where the far layer shows), exactly like the painted part. No characters, no text. Same size and aspect
ratio as the attached image (21:9).
```

**`perto7`** (`--continuar perto6.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same path: everything at the edge of the painted part must continue naturally into the new part,
with no seam. Do not change the left third at all. In the new part: signs of something burning: scorched black marks
on the ground, broken burnt fence posts with small glowing embers, a thin line of smoke. Keep the same painterly
style and brush strokes, the same magical twilight light (cool blue and violet with a soft pink glow low in the
sky), the same colors, the same scale and the same height of the ground at the bottom. Plain solid #FF00FF magenta
background in the gaps between the trees and above them (where the far layer shows), exactly like the painted part.
No characters, no text. Same size and aspect ratio as the attached image (21:9).
```

**`perto8`** (`--continuar perto7.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same path: everything at the edge of the painted part must continue naturally into the new part,
with no seam. Do not change the left third at all. In the new part: a wide open pasture at night with one big lonely
tree, a ring of scorched grass on the ground and wooden fences far behind. Keep the same painterly style and brush
strokes, the same magical twilight light (cool blue and violet with a soft pink glow low in the sky), the same
colors, the same scale and the same height of the ground at the bottom. Plain solid #FF00FF magenta background in
the gaps between the trees and above them (where the far layer shows), exactly like the painted part. No characters,
no text. Same size and aspect ratio as the attached image (21:9).
```

**`prado`** (edição do `fundos/robin/prado.jpg`)

```
Create an image. Edit the attached image. Keep EXACTLY the same shapes, the same layout, the same size and framing,
the same outline and every edge in the same place; only repaint the colors and the light as a magical twilight in an
enchanted forest: cool blue and violet light, the grass and moss silvery blue-green, a few tiny glowing blue dots
like fireflies on the surface, dark earth below getting almost black at the bottom. Keep the plain white background
above the ground exactly as it is. Same aspect ratio as the attached image.
```

**`prado_vala`** (edição do `fundos/robin/prado_vala.jpg`)

```
Create an image. Edit the attached image. Keep EXACTLY the same shapes, the same layout, the same size and framing,
the same outline and every edge in the same place; only repaint the colors and the light as a magical twilight in an
enchanted forest: cool blue and violet light, the grass and moss silvery blue-green, a few tiny glowing blue dots
like fireflies on the surface, the hole in the middle stays a dark hole, dark earth below getting almost black at
the bottom. Keep the plain white background above the ground exactly as it is. Same aspect ratio as the attached
image.
```

**`carvalho`** (edição do `fundos/robin/carvalho.jpg`)

```
Create an image. Edit the attached image. Keep EXACTLY the same shapes, the same layout, the same size and framing,
the same outline and every edge in the same place; only repaint the colors and the light as a magical twilight in an
enchanted forest: cool blue and violet light, the grass and moss silvery blue-green, a few tiny glowing blue dots
like fireflies on the surface, the canopy deep blue-green with a soft silver light on top, the bark dark blue-brown
with glowing blue moss. Keep the plain solid #FF00FF magenta background around the tree exactly as it is. Same
aspect ratio as the attached image.
```

**`mula parado`** (1:1; `chefes/mula/parado`)

```
Create an image. a headless mule: a strong brown mule with an old leather harness, its neck ends in a big bright
burning flame instead of a head, the four hooves glowing with small embers, for a 2D side-scrolling game boss, seen
exactly from the side, facing right, standing on its four legs. Pixel art sprite, clean and readable, with a dark
outline, like a modern pixel art platformer. Centered, whole body visible, plain solid #FF00FF magenta background
everywhere around it, no ground, no shadow, no text. Square image, aspect ratio 1:1.
```

**`mula correr`** (edição da `mula parado`; `chefes/mula/correr`)

```
Create an image. Edit the attached pixel art sprite: the SAME headless mule with the flame for a head (same design,
colors, pixel art style, pixel size and the same size in the image), still seen from the side and facing right, but
in a full running gallop: front legs stretched forward, back legs stretched back, the flame blown backwards. Keep
the plain solid #FF00FF magenta background everywhere, no ground, no shadow, no text. Square image, aspect ratio
1:1.
```

**`mula coice`** (edição da `mula parado`; `chefes/mula/coice`)

```
Create an image. Edit the attached pixel art sprite: the SAME headless mule with the flame for a head (same design,
colors, pixel art style, pixel size and the same size in the image), still seen from the side and facing right, but
kicking backwards: the front legs on the ground, the body leaning forward and both back legs kicking high up behind
it. Keep the plain solid #FF00FF magenta background everywhere, no ground, no shadow, no text. Square image, aspect
ratio 1:1.
```

**`mula empinar`** (edição da `mula parado`; `chefes/mula/empinar`)

```
Create an image. Edit the attached pixel art sprite: the SAME headless mule with the flame for a head (same design,
colors, pixel art style, pixel size and the same size in the image), still seen from the side and facing right, but
rearing up on its back legs, the front hooves raised high in the air, the flame bigger. Keep the plain solid #FF00FF
magenta background everywhere, no ground, no shadow, no text. Square image, aspect ratio 1:1.
```

**`lobo andar 1`** (1:1; `inimigos/lobo/andar`)

```
Create an image. a gray mist wolf for a 2D side-scrolling game, thin and fast, fur made of gray smoke at the tips,
glowing pale blue eyes, seen exactly from the side, facing right, walking with the front leg forward. Pixel art
sprite, clean and readable, with a dark outline, like a modern pixel art platformer. Centered, whole body visible,
plain solid #FF00FF magenta background everywhere around it, no ground, no shadow, no text. Square image, aspect
ratio 1:1.
```

**`lobo andar 2`** (edição do `lobo andar 1`)

```
Create an image. Edit the attached pixel art sprite: the SAME wolf (same design, colors, pixel art style, pixel size
and the same size in the image), facing right, but in the other step of the walk, the legs crossing under the body.
Keep the plain solid #FF00FF magenta background everywhere, no ground, no shadow, no text. Square image, aspect
ratio 1:1.
```

## 4.25 A chegada: a toca do Saci (sala secreta; Gemini, gerado pelo Claude) — 2026-12-12

Sala secreta da fase da Mula, embaixo do 3º buraco. Guardião novo: o **Saci** (folclore, como a Mula), que pula numa
perna só e some num redemoinho. Prêmio: a **Ferradura** (o item planejado da Mula).

**`sala_fundo`** (21:9; `img/sprites/fundos/mula/sala_fundo.jpg`; `--estilo fundos/mula/perto.jpg`)

```
Create an image. The background of a secret burrow for a 2D side-scrolling game: a cozy hidden cave under the roots
of a giant magical tree in an enchanted forest at night, glowing blue-green moss on the roots of the ceiling and
walls, small glowing mushrooms, a little whirlwind of dry leaves frozen in the air, old red pointed caps hanging on
a root like trophies, scattered horseshoes, small bottles and a straw mat, a round tunnel in the middle fading into
darkness. Cool blue and violet light with a few warm amber glows. Painterly hand-painted 2D game art with soft
visible brush strokes and rich detail (not flat, not vector, not pixel art), like a cozy modern fantasy indie
platformer. No characters, no text. Very wide image, aspect ratio 21:9.
```

**`saci parado`** (1:1; `inimigos/saci/parado`; `--estilo` com o javali)

```
Create an image. The Saci from Brazilian folklore for a 2D side-scrolling game: a mischievous smiling boy with only
ONE leg, dark brown skin, a red pointed cap, red shorts, standing on his single leg with his arms crossed, a small
swirl of wind around his foot. Seen from the side, facing right. Friendly and cheeky, for a family game. Pixel art
sprite in the same pixel art style and outline as the attached image (use it only as a style reference), clean and
readable. Centered, whole body visible, plain solid #FF00FF magenta background everywhere around him, no ground, no
shadow, no text. Square image, aspect ratio 1:1.
```

**`saci pular`** (edição do `saci parado`; `inimigos/saci/pular`)

```
Create an image. Edit the attached pixel art sprite: the SAME one-legged boy with the red cap (same design, colors,
pixel art style, pixel size and the same size in the image), facing right, but hopping in the air on his single leg,
the leg bent, arms open for balance, a big mischievous grin. Keep the plain solid #FF00FF magenta background
everywhere, no ground, no shadow, no text. Square image, aspect ratio 1:1.
```

## 4.26 O lago e a "ilha": a fase da Nessie (Gemini, gerado pelo Claude) — 2026-12-12

Fase nova pela ordem da história (a 3ª no caderno). Referências: `web/locais/05-o-lago-e-a-ilha.jpg` (a ponte para a
"ilha", que é o dorso da Nessie), `06-a-cabana-do-barqueiro.jpg` e `web/bestiario/nessie.jpg`. Tempestade ao
entardecer, lago escuro, névoa. Chão e árvore como edições da floresta do arqueiro (mesma forma); a árvore vira um
salgueiro. Imagens em `img/sprites/fundos/nessie/`; a Nessie em `img/sprites/chefes/nessie/`.


**`ceu`** (16:9)

```
Create an image. The sky layer of a 2D side-scrolling game background over a wild lake at dusk during a storm: heavy
dark blue-grey clouds rolling, a few flashes of light inside the clouds, a thin band of faint pink and orange light
low near the horizon, a light rain haze. Only the sky: no land, no water, no trees, no text. Painterly hand-painted
2D game art with soft visible brush strokes and rich detail (not flat, not vector, not pixel art), like a moody
modern fantasy indie platformer. The left and right edges must match so it repeats seamlessly. Wide image, aspect
ratio 16:9.
```

**`longe`** (21:9; `--estilo` com a ilustração do lago)

```
Create an image. The far background layer of a 2D side-scrolling game: a wide dark lake seen from its shore at
stormy dusk, misty dark mountains and black pine forests on the far side, a faint village with tiny lights far away,
fog over the water. Soft and hazy, lower contrast than the front layers. Evenly lit from the left edge to the right
edge. No characters, no animals, no text. The left and right edges must match so it repeats seamlessly. Plain solid
#FF00FF magenta background everywhere above the mountains. Painterly hand-painted 2D game art with soft visible
brush strokes and rich detail (not flat, not vector, not pixel art), like a moody modern fantasy indie platformer.
Very wide image, aspect ratio 21:9.
```

**`perto`** (21:9; `--estilo` com a ilustração do lago)

```
Create an image. The middle background layer of a 2D side-scrolling game: the muddy shore of a wild dark lake at
stormy dusk, a big old twisted tree with hanging moss on the left, a weathered wooden signpost, tall reeds and rocks
at the water's edge, the dark rippling water with fog behind. Cool dark blue-grey and teal colors with a faint pink
light low in the sky. Evenly lit from the left edge to the right edge. No characters, no text. Plain solid #FF00FF
magenta background in the gaps between the trees and above them (where the far layer will show). Painterly hand-
painted 2D game art with soft visible brush strokes and rich detail (not flat, not vector, not pixel art), like a
moody modern fantasy indie platformer. Very wide image, aspect ratio 21:9.
```

**`perto2`** (`--continuar perto.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same lake shore: everything at the edge of the painted part must continue naturally into the new
part, with no seam. Do not change the left third at all. In the new part: the shore continues with big rocks covered
in moss, tall reeds and cattails at the water's edge, an overturned old wooden rowboat on the stones. Keep the same
painterly style and brush strokes, the same stormy dusk light (dark blue-grey clouds, a faint pink light low in the
sky, mist over the dark water), the same colors, the same scale and the same height of the ground at the bottom.
Plain solid #FF00FF magenta background in the gaps between the trees and above them (where the far layer shows),
exactly like the painted part. No characters, no text. Same size and aspect ratio as the attached image (21:9).
```

**`perto3`** (`--continuar perto2.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same lake shore: everything at the edge of the painted part must continue naturally into the new
part, with no seam. Do not change the left third at all. In the new part: a small old wooden boathouse cabin on
stilts at the water's edge with a warm lantern by the door and a short dock with a rowboat tied to it (nobody
there). Keep the same painterly style and brush strokes, the same stormy dusk light (dark blue-grey clouds, a faint
pink light low in the sky, mist over the dark water), the same colors, the same scale and the same height of the
ground at the bottom. Plain solid #FF00FF magenta background in the gaps between the trees and above them (where the
far layer shows), exactly like the painted part. No characters, no text. Same size and aspect ratio as the attached
image (21:9).
```

**`perto4`** (`--continuar perto3.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same lake shore: everything at the edge of the painted part must continue naturally into the new
part, with no seam. Do not change the left third at all. In the new part: weeping willows leaning over the water,
their long hanging branches touching the lake, fireflies, fog rolling over the water. Keep the same painterly style
and brush strokes, the same stormy dusk light (dark blue-grey clouds, a faint pink light low in the sky, mist over
the dark water), the same colors, the same scale and the same height of the ground at the bottom. Plain solid
#FF00FF magenta background in the gaps between the trees and above them (where the far layer shows), exactly like
the painted part. No characters, no text. Same size and aspect ratio as the attached image (21:9).
```

**`perto5`** (`--continuar perto4.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same lake shore: everything at the edge of the painted part must continue naturally into the new
part, with no seam. Do not change the left third at all. In the new part: a rocky stretch with a fallen tree trunk
lying into the lake, broken fishing nets hanging on wooden posts, seagulls' feathers on the stones. Keep the same
painterly style and brush strokes, the same stormy dusk light (dark blue-grey clouds, a faint pink light low in the
sky, mist over the dark water), the same colors, the same scale and the same height of the ground at the bottom.
Plain solid #FF00FF magenta background in the gaps between the trees and above them (where the far layer shows),
exactly like the painted part. No characters, no text. Same size and aspect ratio as the attached image (21:9).
```

**`perto6`** (`--continuar perto5.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same lake shore: everything at the edge of the painted part must continue naturally into the new
part, with no seam. Do not change the left third at all. In the new part: the lake gets wider and wilder: big waves
breaking on black rocks, a crooked old wooden warning sign leaning on a post (no letters), dark pines. Keep the same
painterly style and brush strokes, the same stormy dusk light (dark blue-grey clouds, a faint pink light low in the
sky, mist over the dark water), the same colors, the same scale and the same height of the ground at the bottom.
Plain solid #FF00FF magenta background in the gaps between the trees and above them (where the far layer shows),
exactly like the painted part. No characters, no text. Same size and aspect ratio as the attached image (21:9).
```

**`perto7`** (`--continuar perto6.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same lake shore: everything at the edge of the painted part must continue naturally into the new
part, with no seam. Do not change the left third at all. In the new part: the start of a long rickety wooden pier
going out into the lake towards a strange misty island far away, lanterns on poles along the pier. Keep the same
painterly style and brush strokes, the same stormy dusk light (dark blue-grey clouds, a faint pink light low in the
sky, mist over the dark water), the same colors, the same scale and the same height of the ground at the bottom.
Plain solid #FF00FF magenta background in the gaps between the trees and above them (where the far layer shows),
exactly like the painted part. No characters, no text. Same size and aspect ratio as the attached image (21:9).
```

**`perto8`** (`--continuar perto7.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same lake shore: everything at the edge of the painted part must continue naturally into the new
part, with no seam. Do not change the left third at all. In the new part: the end of the pier near the island: the
island is a huge dark mossy hump with sharp rock spikes and small waterfalls running down, rising out of churning
water, very close. Keep the same painterly style and brush strokes, the same stormy dusk light (dark blue-grey
clouds, a faint pink light low in the sky, mist over the dark water), the same colors, the same scale and the same
height of the ground at the bottom. Plain solid #FF00FF magenta background in the gaps between the trees and above
them (where the far layer shows), exactly like the painted part. No characters, no text. Same size and aspect ratio
as the attached image (21:9).
```

**`prado`** (edição do `fundos/robin/prado.jpg`)

```
Create an image. Edit the attached image. Keep EXACTLY the same shapes, the same layout, the same size and framing,
the same outline and every edge in the same place; only repaint the colors and the textures as a wet lake shore at
stormy dusk: dark wet sand and smooth grey pebbles on top with a few tufts of dark green grass and small shells,
cold blue-grey light, dark wet earth below getting almost black at the bottom. Keep the plain white background above
the ground exactly as it is. Same aspect ratio as the attached image.
```

**`prado_vala`** (edição do `fundos/robin/prado_vala.jpg`)

```
Create an image. Edit the attached image. Keep EXACTLY the same shapes, the same layout, the same size and framing,
the same outline and every edge in the same place; only repaint the colors and the textures as a wet lake shore at
stormy dusk: dark wet sand and smooth grey pebbles on top with a few tufts of dark green grass, the hole in the
middle filled with dark lake water with small ripples and foam at the top, dark wet earth below. Keep the plain
white background above the ground exactly as it is. Same aspect ratio as the attached image.
```

**`carvalho`** (edição do `fundos/robin/carvalho.jpg`)

```
Create an image. Edit the attached image. Keep EXACTLY the same shapes, the same layout, the same size and framing,
the same outline and every edge in the same place; only repaint the tree as a wet lake shore at stormy dusk: a
weeping willow: the same trunk and the same two branches, but the canopy made of long hanging strands of thin leaves
falling down like curtains, dark blue-green leaves with a cold silver light, dark wet bark. Keep the plain solid
#FF00FF magenta background around the tree exactly as it is. Same aspect ratio as the attached image.
```

**`nessie parado`** (1:1; `chefes/nessie/parado`; `--estilo` com o javali)

```
Create an image. the Loch Ness monster: a huge lake serpent with a long thick neck covered in dark teal-green scales
with glowing cyan lines, a big dragon-like head with sharp fangs and glowing cyan eyes, water dripping from it, for
a 2D side-scrolling game boss, seen from the side and facing left: only the neck and the head rising tall out of the
water (the bottom of the neck ends flat at the bottom edge of the image, as if cut by the water line), the head
looking down to the left, mouth closed. Pixel art sprite, clean and readable, with a dark outline, like a modern
pixel art platformer. Plain solid #FF00FF magenta background everywhere around it, no shadow, no text. Square image,
aspect ratio 1:1.
```

**`nessie jato`** (edição da `nessie parado`; `chefes/nessie/jato`)

```
Create an image. Edit the attached pixel art sprite: the SAME lake monster (same design, colors, pixel art style,
pixel size and the same size in the image, the neck still cut flat at the bottom edge), still facing left, but with
the mouth wide open roaring, the head pulled back ready to spit a jet of water. Keep the plain solid #FF00FF magenta
background everywhere, no shadow, no text. Square image, aspect ratio 1:1.
```

**`nessie baixa`** (edição da `nessie parado`; `chefes/nessie/baixa`)

```
Create an image. Edit the attached pixel art sprite: the SAME lake monster (same design, colors, pixel art style,
pixel size and the same size in the image, the neck still cut flat at the bottom edge), still facing left, but
tired, the neck bent forward and low, the head resting down near the bottom left, eyes half closed. Keep the plain
solid #FF00FF magenta background everywhere, no shadow, no text. Square image, aspect ratio 1:1.
```

**`caranguejo 1`** (1:1; `inimigos/caranguejo/andar`)

```
Create an image. A big angry red crab for a 2D side-scrolling game, seen from the side, walking sideways, two raised
claws, small black eyes on stalks, wet shiny shell. Pixel art sprite, clean and readable, with a dark outline, like
a modern pixel art platformer. Plain solid #FF00FF magenta background everywhere around it, no shadow, no text.
Centered, whole body visible. Square image, aspect ratio 1:1.
```

**`caranguejo 2`** (edição do `caranguejo 1`)

```
Create an image. Edit the attached pixel art sprite: the SAME crab (same design, colors, pixel art style, pixel size
and size in the image), but in the other step of its sideways walk: the legs in the other position and the claws
snapping. Keep the plain solid #FF00FF magenta background everywhere, no shadow, no text. Square image, aspect ratio
1:1.
```

**`gaivota 1`** (1:1; `inimigos/gaivota/voar`)

```
Create an image. A grumpy white and grey seagull flying for a 2D side-scrolling game, seen exactly from the side,
facing right, wings raised high, yellow beak open. Pixel art sprite, clean and readable, with a dark outline, like a
modern pixel art platformer. Plain solid #FF00FF magenta background everywhere around it, no shadow, no text.
Centered, whole bird visible. Square image, aspect ratio 1:1.
```

**`gaivota 2`** (edição da `gaivota 1`)

```
Create an image. Edit the attached pixel art sprite: the SAME seagull (same design, colors, pixel art style, pixel
size and the same size and position in the image), still facing right, but with the wings pushed down below the
body. Keep the plain solid #FF00FF magenta background everywhere, no shadow, no text. Square image, aspect ratio
1:1.
```

## 4.27 A clareira do grifo (Gemini, gerado pelo Claude) — 2026-12-12

Fase nova pela ordem da história. Referências: `web/locais/10-a-clareira-do-grifo.jpg` (floresta antiga com raios
de sol, o grifo deitado na clareira) e `web/bestiario/grifo.jpg`. Manhã dourada, floresta funda que abre numa
clareira com o ninho. Chão e árvore como edições da floresta do arqueiro (mesma forma). Imagens em
`img/sprites/fundos/grifo/`; o grifo em `img/sprites/chefes/grifo/`; a águia em `img/sprites/inimigos/aguia/`.


**`ceu`** (16:9)

```
Create an image. The sky layer of a 2D side-scrolling game background, seen through the canopy of an ancient forest
on a bright morning: warm golden light, soft green-gold haze, bright gaps in the leaves at the top, strong sunbeams
slanting down. Only the sky and the light: no trees in front, no ground, no text. Painterly hand-painted 2D game art
with soft visible brush strokes and rich detail (not flat, not vector, not pixel art), like a cozy modern fantasy
indie platformer. The left and right edges must match so it repeats seamlessly. Wide image, aspect ratio 16:9.
```

**`longe`** (21:9; `--estilo` com a ilustração da clareira)

```
Create an image. The far background layer of a 2D side-scrolling game: an ancient forest seen from far away on a
bright morning, rows of huge old trees fading into soft green-gold mist, sunbeams between the trunks. Soft and hazy,
lower contrast than the front layers. Evenly lit from the left edge to the right edge. No characters, no animals, no
text. The left and right edges must match so it repeats seamlessly. Plain solid #FF00FF magenta background
everywhere above the treetops. Painterly hand-painted 2D game art with soft visible brush strokes and rich detail
(not flat, not vector, not pixel art), like a cozy modern fantasy indie platformer. Very wide image, aspect ratio
21:9.
```

**`perto`** (21:9; `--estilo` com a ilustração da clareira)

```
Create an image. The middle background layer of a 2D side-scrolling game: a deep ancient forest on a bright morning,
big twisted mossy trunks and roots close to the viewer, hanging moss, ferns, golden sunbeams falling between the
trees, a narrow path going deeper. Rich green and warm brown with golden light. Evenly lit from the left edge to the
right edge. No characters, no text. Plain solid #FF00FF magenta background in the gaps between the trees and above
them (where the far layer will show). Painterly hand-painted 2D game art with soft visible brush strokes and rich
detail (not flat, not vector, not pixel art), like a cozy modern fantasy indie platformer. Very wide image, aspect
ratio 21:9.
```

**`perto2`** (`--continuar perto.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same forest path: everything at the edge of the painted part must continue naturally into the new
part, with no seam. Do not change the left third at all. In the new part: huge ancient trees with thick mossy roots,
ferns, a few big golden-brown feathers caught in the bushes. Keep the same painterly style and brush strokes, the
same warm morning light with golden sunbeams through the leaves, the same colors, the same scale and the same height
of the ground at the bottom. Plain solid #FF00FF magenta background in the gaps between the trees and above them
(where the far layer shows), exactly like the painted part. No characters, no text. Same size and aspect ratio as
the attached image (21:9).
```

**`perto3`** (`--continuar perto2.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same forest path: everything at the edge of the painted part must continue naturally into the new
part, with no seam. Do not change the left third at all. In the new part: a fallen giant tree trunk covered in moss
and mushrooms, deep scratches of big claws on the bark. Keep the same painterly style and brush strokes, the same
warm morning light with golden sunbeams through the leaves, the same colors, the same scale and the same height of
the ground at the bottom. Plain solid #FF00FF magenta background in the gaps between the trees and above them (where
the far layer shows), exactly like the painted part. No characters, no text. Same size and aspect ratio as the
attached image (21:9).
```

**`perto4`** (`--continuar perto3.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same forest path: everything at the edge of the painted part must continue naturally into the new
part, with no seam. Do not change the left third at all. In the new part: the forest getting brighter: tall trees
with strong golden sunbeams, flowers and butterflies, a small stream. Keep the same painterly style and brush
strokes, the same warm morning light with golden sunbeams through the leaves, the same colors, the same scale and
the same height of the ground at the bottom. Plain solid #FF00FF magenta background in the gaps between the trees
and above them (where the far layer shows), exactly like the painted part. No characters, no text. Same size and
aspect ratio as the attached image (21:9).
```

**`perto5`** (`--continuar perto4.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same forest path: everything at the edge of the painted part must continue naturally into the new
part, with no seam. Do not change the left third at all. In the new part: big rocks covered in moss with a giant
feather stuck between them, small bones of old meals (no blood), more claw marks. Keep the same painterly style and
brush strokes, the same warm morning light with golden sunbeams through the leaves, the same colors, the same scale
and the same height of the ground at the bottom. Plain solid #FF00FF magenta background in the gaps between the
trees and above them (where the far layer shows), exactly like the painted part. No characters, no text. Same size
and aspect ratio as the attached image (21:9).
```

**`perto6`** (`--continuar perto5.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same forest path: everything at the edge of the painted part must continue naturally into the new
part, with no seam. Do not change the left third at all. In the new part: very old twisted trees with branches high
above, a few big feathers floating down in the sunbeams. Keep the same painterly style and brush strokes, the same
warm morning light with golden sunbeams through the leaves, the same colors, the same scale and the same height of
the ground at the bottom. Plain solid #FF00FF magenta background in the gaps between the trees and above them (where
the far layer shows), exactly like the painted part. No characters, no text. Same size and aspect ratio as the
attached image (21:9).
```

**`perto7`** (`--continuar perto6.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same forest path: everything at the edge of the painted part must continue naturally into the new
part, with no seam. Do not change the left third at all. In the new part: the entrance of a sunny clearing: the
trees open up, tall grass with wildflowers, a ring of standing mossy stones. Keep the same painterly style and brush
strokes, the same warm morning light with golden sunbeams through the leaves, the same colors, the same scale and
the same height of the ground at the bottom. Plain solid #FF00FF magenta background in the gaps between the trees
and above them (where the far layer shows), exactly like the painted part. No characters, no text. Same size and
aspect ratio as the attached image (21:9).
```

**`perto8`** (`--continuar perto7.jpg --estilo perto.jpg`)

```
Create an image. Edit the attached image. Its LEFT THIRD is a painted scene; the rest of the image (the right two
thirds) is empty flat white. Fill ONLY the white area, continuing the scene to the right as if the camera kept
walking along the same forest path: everything at the edge of the painted part must continue naturally into the new
part, with no seam. Do not change the left third at all. In the new part: the middle of the sunny clearing: a huge
round nest of branches and golden feathers on a big rock, sunbeams falling on it, the forest wall behind. Keep the
same painterly style and brush strokes, the same warm morning light with golden sunbeams through the leaves, the
same colors, the same scale and the same height of the ground at the bottom. Plain solid #FF00FF magenta background
in the gaps between the trees and above them (where the far layer shows), exactly like the painted part. No
characters, no text. Same size and aspect ratio as the attached image (21:9).
```

**`prado`** (edição do `fundos/robin/prado.jpg`)

```
Create an image. Edit the attached image. Keep EXACTLY the same shapes, the same layout, the same size and framing,
the same outline and every edge in the same place; only repaint the colors and the light as a sunny morning in an
ancient forest: bright green moss and grass with small yellow and white wildflowers and a few golden feathers on
top, warm golden light, dark earth below getting almost black at the bottom. Keep the plain white background above
the ground exactly as it is. Same aspect ratio as the attached image.
```

**`prado_vala`** (edição do `fundos/robin/prado_vala.jpg`)

```
Create an image. Edit the attached image. Keep EXACTLY the same shapes, the same layout, the same size and framing,
the same outline and every edge in the same place; only repaint the colors and the light as a sunny morning in an
ancient forest: bright green moss and grass with small wildflowers on top, warm golden light, the hole in the middle
stays a dark hole, dark earth below. Keep the plain white background above the ground exactly as it is. Same aspect
ratio as the attached image.
```

**`carvalho`** (edição do `fundos/robin/carvalho.jpg`)

```
Create an image. Edit the attached image. Keep EXACTLY the same shapes, the same layout, the same size and framing,
the same outline and every edge in the same place; only repaint the colors and the light as a sunny morning: the
canopy bright fresh green with golden light on top, the bark warm brown with bright green moss, a few big golden-
brown feathers caught on the branches. Keep the plain solid #FF00FF magenta background around the tree exactly as it
is. Same aspect ratio as the attached image.
```

**`grifo voar`** (1:1; `chefes/grifo/voar`; `--estilo` com o javali)

```
Create an image. a majestic griffin: the head, wings and front talons of a golden-brown eagle and the body, back
legs and tufted tail of a lion, golden-brown feathers and fur, sharp yellow beak, fierce amber eyes, for a 2D side-
scrolling game boss, flying, seen exactly from the side, facing left, the big wings raised high above the body.
Pixel art sprite, clean and readable, with a dark outline, like a modern pixel art platformer. Plain solid #FF00FF
magenta background everywhere around it, no ground, no shadow, no text. Centered, whole body visible. Square image,
aspect ratio 1:1.
```

**`grifo voar2`** (edição do `grifo voar`; `chefes/grifo/voar2`)

```
Create an image. Edit the attached pixel art sprite: the SAME griffin (same design, colors, pixel art style, pixel
size and the same size in the image), still seen from the side and facing left, but with the wings pushed down below
the body at the bottom of the wing beat. Keep the plain solid #FF00FF magenta background everywhere, no ground, no
shadow, no text. Square image, aspect ratio 1:1.
```

**`grifo mergulho`** (edição do `grifo voar`; `chefes/grifo/mergulho`)

```
Create an image. Edit the attached pixel art sprite: the SAME griffin (same design, colors, pixel art style, pixel
size and the same size in the image), still seen from the side and facing left, but diving down fast towards the
bottom left: the body tilted down, the wings folded back, the front talons stretched forward. Keep the plain solid
#FF00FF magenta background everywhere, no ground, no shadow, no text. Square image, aspect ratio 1:1.
```

**`grifo pousado`** (edição do `grifo voar`; `chefes/grifo/pousado`)

```
Create an image. Edit the attached pixel art sprite: the SAME griffin (same design, colors, pixel art style, pixel
size and the same size in the image), still seen from the side and facing left, but standing on the ground on its
four legs, the wings half open, the head high and proud. Keep the plain solid #FF00FF magenta background everywhere,
no ground, no shadow, no text. Square image, aspect ratio 1:1.
```

**`aguia 1`** (1:1; `inimigos/aguia/voar`)

```
Create an image. A small brown eagle flying for a 2D side-scrolling game, seen exactly from the side, facing right,
wings raised, sharp yellow beak, white head. Pixel art sprite, clean and readable, with a dark outline, like a
modern pixel art platformer. Plain solid #FF00FF magenta background everywhere around it, no ground, no shadow, no
text. Centered, whole bird visible. Square image, aspect ratio 1:1.
```

**`aguia 2`** (edição da `aguia 1`)

```
Create an image. Edit the attached pixel art sprite: the SAME eagle (same design, colors, pixel art style, pixel
size and the same size and position in the image), still facing right, but with the wings pushed down below the
body. Keep the plain solid #FF00FF magenta background everywhere, no shadow, no text. Square image, aspect ratio
1:1.
```

## 4.28 Salas secretas do lago (o Kelpie) e da clareira (a Fada do bosque) — 2026-12-12

Gerados pelo Claude. Cada sala tem um guardião diferente: no lago, o **Kelpie** (cavalo d'água das lendas escocesas,
a terra da Nessie), que dispara como o javali; na clareira, a **Fada do bosque**, que pula e some num redemoinho de
folhas, como o Saci.

**`sala_fundo do lago`** (21:9; `fundos/nessie/sala_fundo.jpg`; `--estilo fundos/nessie/perto.jpg`)

```
Create an image. The background of a secret grotto under a lake for a 2D side-scrolling game: a big cave half filled
with still dark water at the back, glowing blue-green algae and small glowing crystals on the rock walls, old wooden
pieces of a sunken boat, a rusty anchor, a few fishing nets, a pile of round smooth stones, light coming from cracks
in the ceiling with tiny drops falling, a tunnel in the middle fading into darkness. Cool teal and deep blue with a
few soft green glows. Painterly hand-painted 2D game art with soft visible brush strokes and rich detail (not flat,
not vector, not pixel art), like a cozy modern fantasy indie platformer. No characters, no text. Very wide image,
aspect ratio 21:9.
```

**`kelpie parado`** (1:1; `inimigos/kelpie/parado`; `--estilo` com o javali)

```
Create an image. A Kelpie for a 2D side-scrolling game: a water horse from Scottish legends, a dark green-black
horse whose mane and tail are made of flowing water and green lake weed, glowing pale green eyes, water dripping
from its body, standing seen exactly from the side, facing right, head low ready to charge. Pixel art sprite in the
same pixel art style and outline as the attached image (use it only as a style reference), clean and readable.
Centered, whole body visible, plain solid #FF00FF magenta background everywhere around it, no ground, no shadow, no
text. Square image, aspect ratio 1:1.
```

**`kelpie investida`** (edição do `kelpie parado`; `inimigos/kelpie/investida`)

```
Create an image. Edit the attached pixel art sprite: the SAME water horse (same design, colors, pixel art style,
pixel size and the same size in the image), facing right, but galloping at full speed: front legs stretched forward,
back legs stretched back, the watery mane blown back with splashes. Keep the plain solid #FF00FF magenta background
everywhere, no ground, no shadow, no text. Square image, aspect ratio 1:1.
```

**`sala_fundo da clareira`** (21:9; `fundos/grifo/sala_fundo.jpg`; `--estilo fundos/grifo/perto.jpg`)

```
Create an image. The background of a secret hollow under the roots of a giant ancient tree for a 2D side-scrolling
game: thick roots form the ceiling and walls, warm golden light falling through gaps between the roots, a fairy ring
of small glowing mushrooms on the floor, tiny floating sparkles, flowers growing from the walls, a few big golden
feathers and acorns, a small round wooden door in the back. Warm gold and fresh green. Painterly hand-painted 2D
game art with soft visible brush strokes and rich detail (not flat, not vector, not pixel art), like a cozy modern
fantasy indie platformer. No characters, no text. Very wide image, aspect ratio 21:9.
```

**`fada parado`** (1:1; `inimigos/fada/parado`; `--estilo` com o javali)

```
Create an image. A small mischievous forest fairy for a 2D side-scrolling game: a tiny girl with leaf clothes,
translucent green dragonfly wings, a crown of small flowers, a cheeky smile, floating a little above the ground,
seen from the side facing right. Friendly, for a family game. Pixel art sprite in the same pixel art style and
outline as the attached image (use it only as a style reference), clean and readable. Centered, whole body visible,
plain solid #FF00FF magenta background everywhere around it, no ground, no shadow, no text. Square image, aspect
ratio 1:1.
```

**`fada pular`** (edição da `fada parado`; `inimigos/fada/pular`)

```
Create an image. Edit the attached pixel art sprite: the SAME fairy (same design, colors, pixel art style, pixel
size and the same size in the image), facing right, but jumping up in the air with arms open and the wings spread
wide, a trail of tiny sparkles. Keep the plain solid #FF00FF magenta background everywhere, no ground, no shadow, no
text. Square image, aspect ratio 1:1.
```

## 5. Ficha dos 3 heróis com constelação (para a Milena)

O humano já está definido (o 4º jogador, sem constelação). Antes das imagens de cada herói dos
signos, a Milena preenche uma ficha. É a criação de personagem
da página 34 do caderno, mais o que o jogo precisa. Com ela eu escrevo os prompts das poses e
coloco o herói no jogo.

```
Signo:
Elemento:            (Água, Fogo, Terra ou Ar)
Nome:
Idade aproximada:
Aparência:           roupa, cores (evitar verde-limão), cabelo, olhos, arma
A constelação:       onde ela brilha (braço, mão, roupa...)
Poder especial:      o que o botão do elemento faz (ex.: jato d'água, bola de fogo, pedra que quica, rajada de vento)
Atributo forte:      Vigor, Força, Intelecto ou Agilidade
Fraqueza (opcional): algo que dá trabalho para ele
Frase de efeito (opcional):
```

Antes da ficha, falta decidir uma pendência que está no Leia-me: se os elementos seguem a tabela
dela ou a da astrologia comum. (O herói de Fogo é de Sagitário: decidido pela Milena em 2026-11-08.)
