/* Equipamentos do jogo (plano aprovado pela Milena em 2026-11-28; ver LEIAME, "Equipamentos e magias").
   Regra do caderno (p. 34): no máximo 2 itens, e um deles de ataque -> 2 espaços: 'ataque' e 'livre'.
   Cada fase esconde 1 item que facilita (sem ser obrigatório) um chefe mais à frente; a pista fica em
   anotações pelo caminho, nunca dita com todas as letras. A Mochila (seta para cima num altar aceso)
   mostra os itens: os ainda não encontrados aparecem como "?" (o nome e o texto só depois de achar).
   - espaco: 'ataque' (as armas, ver ARMAS em fases.js) ou 'livre' (na tela: "Equipamento")
   - pronto: o item já existe no jogo (dá para encontrar). Os outros estão planejados.
   - d: texto da Mochila, sem dizer para que serve contra quem (isso é a pista das anotações). */
window.EQUIPAMENTOS = [
  { id: 'espada', nome: 'Espada', espaco: 'ataque', pronto: true,
    d: 'A espada com que você chegou ao mundo espiritual. Curta, firme e de confiança.' },
  { id: 'lanca', nome: 'Lança', espaco: 'ataque', pronto: true,
    d: 'Tirada da barriga de um mímico. Golpe fino e bem mais longo que a espada.' },
  { id: 'brasa', nome: 'Brasa eterna', espaco: 'livre', pronto: false,   // floresta do Boitatá; contra a Hidra
    d: 'Uma brasa que nunca apaga, guardada num pote de barro. Queima sem se consumir.' },
  { id: 'ferradura', nome: 'Ferradura', espaco: 'livre', pronto: true,   // Mula sem cabeça; contra a maldição do azar. (2026-12-12) na toca do Saci (sala secreta da chegada); o efeito contra o azar fica para quando houver a maldição
    d: 'Uma ferradura velha e ainda quente. Dizem que o que a mula perde, a sorte acha.' },
  { id: 'bolha', nome: 'Bolha de ar', espaco: 'livre', pronto: true,   // lago da Nessie; contra o gás da Vaca. (2026-12-12) a Nessie entrega quando vira amiga; com ela o gás da Vaca não machuca
    d: 'Uma bolha que não estoura, tirada do fundo do lago. Dentro dela o ar é sempre limpo.' },
  { id: 'gibao', nome: 'Gibão de couro', espaco: 'livre', pronto: true,   // no feno da 2ª carroça do pasto; contra o Robin Hood (as flechas tiram 60% menos)
    d: 'Um colete grosso de couro curtido. Alguém o escondeu no meio do feno e nunca voltou para buscar.' },
  { id: 'chocalho', nome: 'Chocalho', espaco: 'livre', pronto: false,   // (lugar a definir); contra Fobétor
    d: 'Um sino de vaca, gasto de tanto tocar. O som atravessa até o sono mais fundo.' },
  { id: 'pena', nome: 'Pena de grifo', espaco: 'livre', pronto: true,   // clareira do Grifo; planar (abre áreas antigas). (2026-12-12) o grifo entrega quando vira amigo; segurando o pulo na queda, plana
    d: 'Uma pena enorme, leve como o vento. Segurá-la faz a queda ficar mais devagar.' },
  { id: 'trevo', nome: 'Trevo dourado', espaco: 'livre', pronto: false,   // arco-íris (Leprechaun); golpe forte
    d: 'O trevo de ouro da cartola de um certo alguém. Brilha quando a sorte está do seu lado.' },
  { id: 'sapato', nome: 'Sapato alado', espaco: 'livre', pronto: true,   // (2026-12-02, Erick) pulo duplo; num baú no alto das árvores da floresta do arqueiro; ajuda contra o Robin Hood (alcança os galhos)
    d: 'Um sapato de couro leve, com uma asinha no calcanhar. Não gosta muito do chão.' },
  { id: 'excalibur', nome: 'Excalibur', espaco: 'ataque', pronto: false,   // espada na pedra; só para quem foi digno
    d: 'A espada da pedra. Só quem é digno de verdade consegue erguê-la.' },
];
