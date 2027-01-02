import os, html
import pathlib
OUT=str(pathlib.Path(__file__).resolve().parent.parent / "public")
YT='https://www.youtube.com/@The-Old-Man-Channel'
# Ko-fi page of the channel (empty = button shows 'em breve')
KOFI='https://ko-fi.com/theoldmanchannel'
DL='https://github.com/theoldman1278-afk/theoldmanchannel-site/releases/download/railway-v1.2.4.27/FS25_OldManChannel_Railway.zip'
MAP_VER='1.4.0'; MAP_SIZE='1,2 GB'; MAP_DATE='02/01/2027'
MAP_DL='https://github.com/theoldman1278-afk/theoldmanchannel-site/releases/download/barroca-v1.4.0/FS25_BarrocaDoZezere.zip'
MAP={
'pt':dict(name='Barroca do Zêzere', title='Barroca do Zêzere — mapa 4x para FS25 | The Old Man Channel',
  short='Mapa 4x da aldeia da Barroca do Zêzere (Fundão), com rio, açude, comboios e uma mina de volfrâmio.',
  lead='Mapa 4x inspirado na aldeia real da Barroca do Zêzere (Fundão, Portugal): o rio Zêzere, o açude, duas linhas de comboio e uma mina de volfrâmio. Os comboios do mod Old Man Channel Railway já vêm incluídos.',
  feats=[('Uma aldeia real','Inspirada na Barroca do Zêzere, com a estátua do Anjo da Guarda reconstruída a partir de fotografias do monumento verdadeiro e o brasão da freguesia.'),
   ('Rio Zêzere e açude','O rio atravessa o mapa, com açude, pontes e viadutos de pedra.'),
   ('Duas linhas de comboio','Linhas com agulhas, garagem e estação. Conduz tu os comboios, com engates automáticos e o peso real da carga.'),
   ('Comboios incluídos','O mod Old Man Channel Railway já vem dentro do mapa: 6 locomotivas, 9 vagões, posto de combustível, oficina e lavagem.'),
   ('Mina de volfrâmio','Mina, lavaria e cais, com carregamento automático do minério nos vagões.'),
   ('Mapa 4x','Muito espaço para campos, florestas e caminhos, com texturas extra de calçadas, seixos e chão de floresta.'),
   ('Começar do zero (Survival)','Queres começar sem nada, com um mod de sobrevivência? Há imenso terreno por explorar e uma quinta abandonada no meio do mato, à espera de quem a recupere.')],
  about_h='Sobre o mapa', about=['A Barroca do Zêzere é uma aldeia do concelho do Fundão, encaixada no vale do rio Zêzere, entre olivais, pinhais e campos em socalco. Este mapa leva essa paisagem para o Farming Simulator 25 numa área 4x, com a aldeia, o rio e o açude, as pontes de pedra e a linha de comboio que dá vida ao vale.',
   'Podes jogar de muitas maneiras: cultivar os campos à volta da aldeia, tratar dos animais, explorar a floresta, levar o minério da mina de volfrâmio de comboio até ao cais, ou transportar cereal, leite e madeira pela linha. Os comboios conduzes tu, com engates automáticos, agulhas e o peso real da carga.',
   'Para quem gosta de começar do nada, o mapa é ideal para o modo sobrevivência: há muito espaço livre, mato e caminhos de terra, e uma quinta abandonada escondida no meio da vegetação, pronta para ser a tua primeira casa.'],
  gal=[('jogo_geral','O vale com o rio, os silos e a estação'),('jogo_estacao','Comboio de cisternas junto aos silos'),('jogo_aldeia','A aldeia da Barroca'),('jogo_floresta','Floresta e caminhos de terra'),('jogo_abandonada','A quinta abandonada no meio do mato'),('jogo_quinta','Uma das quintas, entre campos'),('barroca_pda','O mapa no PDA')],
  req_h='O que precisas', req=['Farming Simulator 25 para PC (Windows/Mac).','O mod <b>PlanET BGA Modular</b>, que é obrigatório. Descarrega-o grátis no ModHub, dentro do jogo.'],
  warn='Não uses o mod Old Man Channel Railway (nem o Lizard Railway Pack) com este mapa: os comboios já vêm incluídos e os dois juntos dão conflito.',
  inst=['Descarrega o ficheiro <code>FS25_BarrocaDoZezere.zip</code> (1,2 GB). Não o descompactes.','Copia o .zip para <code>Documentos\\My Games\\FarmingSimulator2025\\mods</code>, junto com o PlanET BGA Modular.','Abre o jogo, começa uma carreira nova e escolhe o mapa <b>Barroca do Zêzere</b>.'],
  soon='A aldeia já foi melhorada com base em fotografias novas do local. Vai haver mais atualizações.',
  cred_h='Créditos', cred=['Brasão da freguesia de Barroca: Sérgio Horta, Wikimedia Commons, licença CC BY-SA 3.0 (fundo recortado e convertido em textura).','Abetos: árvores da GIANTS Software (Silverrun Forest), tal como estão no mapa do ModHub "Deadwood The Next Chapter" de Poorboy Modding e Bruce\'s Gaming.','Texturas de terreno: "Empty Template Maps Multifruit Pack" de [Weekend Farmers], com T4xs, WestpfalzModding, PfalzAgrar, RC3D Toni, SirJoki, [HTM]hhoottee_TV e Farming Agency.'],
  gal_h='Imagens', g1='O mapa no PDA', g2='Barroca do Zêzere',
  vers=[('1.4.0','Primeira versão pública, com o mod de comboios incluído (posto de combustível, oficina e lavagem). Atualizado a 23/12: mod de comboios 1.2.4.15 incluído (locomotivas 1942 e 1975), cancelas nas passagens de nível que faltavam e muro da loja aberto. A quinta já começa com uma colheitadeira New Holland CH7.70, a frente de corte e o reboque dela. Começa um jogo novo. Atualizado a 25/12: a estação de lavagem das duas quintas tem agora um pórtico automático com escovas e a oficina passou para um sítio mais visível (só num jogo novo). Atualizado a 31/12: a aldeia foi melhorada com base em fotografias do local, com a capela e a estátua do Santuário, a Casa Grande, a escultura do Guarda-Rios e os postes de eletricidade refeitos (só num jogo novo). Atualizado a 1/1/2027: os troncos presos com cintas no vagão de madeira já não desaparecem depois de gravar e voltar a entrar no jogo (funciona também nos jogos já começados). Também a 1/1/2027: a descarga a granel nas fábricas e nos pontos de venda foi corrigida. Alguns reboques e vagões chegavam à zona de descarga e não descarregavam, como o vagão de leite na queijaria (funciona também nos jogos já começados). Atualizado a 2/1/2027: há duas cisternas novas na loja, MKS 8 Multi e MKS 32 Multi, que levam todos os líquidos, incluindo o leite de cabra. No comboio, os vagões engatam atrás e já não à frente da locomotiva, o depósito guarda o estado dos veículos, e sair do mapa já não deixa o ecrã preto.')]),
'en':dict(name='Barroca do Zêzere', title='Barroca do Zêzere — FS25 4x map | The Old Man Channel',
  short='4x map of the village of Barroca do Zêzere (Portugal), with a river, a weir, trains and a tungsten mine.',
  lead='A 4x map based on the real village of Barroca do Zêzere (Fundão, Portugal): the Zêzere river, the weir, two railway lines and a tungsten mine. The trains from the Old Man Channel Railway mod are built in.',
  feats=[('A real village','Based on Barroca do Zêzere, with the Guardian Angel statue rebuilt from photos of the real monument, and the parish coat of arms.'),
   ('Zêzere river and weir','The river crosses the map, with a weir, bridges and stone viaducts.'),
   ('Two railway lines','Lines with switches, an engine shed and a station. You drive the trains yourself, with automatic couplers and real load weight.'),
   ('Trains built in','The Old Man Channel Railway mod comes inside the map: 6 locomotives, 9 wagons, fuel station, workshop and train wash.'),
   ('Tungsten mine','Mine, ore washing plant and loading dock, with automatic ore loading into the wagons.'),
   ('4x map','Plenty of room for fields, forests and tracks, with extra ground textures for cobblestones, pebbles and forest floor.'),
   ('Start from scratch (Survival)','Want to start with nothing, using a survival mod? There is loads of land to explore and an abandoned farm hidden in the scrubland, waiting for someone to bring it back.')],
  about_h='About the map', about=['Barroca do Zêzere is a village in the municipality of Fundão, Portugal, tucked into the Zêzere river valley among olive groves, pine woods and terraced fields. This map brings that landscape to Farming Simulator 25 on a 4x area, with the village, the river and its weir, stone bridges and the railway line that keeps the valley busy.',
   'Play it your way: farm the fields around the village, look after animals, work the forest, run tungsten ore from the mine to the loading dock by train, or haul grain, milk and timber along the line. You drive the trains yourself, with automatic couplers, switches and real load weight.',
   'If you like to start from nothing, the map is a great fit for survival play: lots of open land, scrub and dirt tracks, and an abandoned farm hidden in the overgrowth, ready to become your first home.'],
  gal=[('jogo_geral','The valley with the river, silos and station'),('jogo_estacao','Tank train by the grain silos'),('jogo_aldeia','The village of Barroca'),('jogo_floresta','Forest and dirt tracks'),('jogo_abandonada','The abandoned farm in the scrubland'),('jogo_quinta','One of the farms among the fields'),('barroca_pda','The map on the PDA')],
  req_h='What you need', req=['Farming Simulator 25 for PC (Windows/Mac).','The <b>PlanET BGA Modular</b> mod, which is required. Get it free from the in-game ModHub.'],
  warn='Do not enable the Old Man Channel Railway mod (or the Lizard Railway Pack) with this map: the trains are already built in and the two together conflict.',
  inst=['Download <code>FS25_BarrocaDoZezere.zip</code> (1.2 GB). Do not unzip it.','Copy the .zip into <code>Documents\\My Games\\FarmingSimulator2025\\mods</code>, together with PlanET BGA Modular.','Start the game, begin a new career and pick the <b>Barroca do Zêzere</b> map.'],
  soon='The village has been improved using new photos of the real place. More updates will follow.',
  cred_h='Credits', cred=['Coat of arms of the parish of Barroca: Sérgio Horta, Wikimedia Commons, CC BY-SA 3.0 license (background removed, converted to a texture).','Spruce trees: GIANTS Software trees (Silverrun Forest), as included in the ModHub map "Deadwood The Next Chapter" by Poorboy Modding and Bruce\'s Gaming.','Terrain textures: "Empty Template Maps Multifruit Pack" by [Weekend Farmers], with T4xs, WestpfalzModding, PfalzAgrar, RC3D Toni, SirJoki, [HTM]hhoottee_TV and Farming Agency.'],
  gal_h='Pictures', g1='The map on the PDA', g2='Barroca do Zêzere',
  vers=[('1.4.0','First public release, with the train mod built in (fuel station, workshop and train wash). Updated 23/12: train mod 1.2.4.15 built in (1942 and 1975 locomotives), gates on the remaining level crossings and open shop wall. The farm now starts with a New Holland CH7.70 combine, its header and header trailer. Start a new game. Updated 25/12: the wash bay on both farms now has an automatic gantry with brushes, and the workshop moved to a more visible spot (new game only). Updated 31/12: the village was improved from photos of the real place, with the sanctuary chapel and statue, the Casa Grande, the Guarda-Rios kingfisher sculpture and the power poles rebuilt (new game only). Updated 1/1/2027: logs strapped on the timber wagon no longer disappear after saving and loading the game (also works in existing savegames). Also on 1/1/2027: bulk unloading at the factories and selling points was fixed. Some trailers and wagons reached the unloading area but would not unload, such as the milk wagon at the dairy (also works in existing savegames). Updated 2/1/2027: two new tankers in the shop, MKS 8 Multi and MKS 32 Multi, carry every liquid, goat milk included. On the railway, wagons couple behind the locomotive instead of in front, the depot keeps the state of the vehicles, and leaving the map no longer ends in a black screen.')]),
}
VER='1.2.4.27'; SIZE='284 MB'; DATE='02/01/2027'

BARROCA_TAG='barroca-v1.0.0.0'; BARROCA_VER='1.0.0.0'; BARROCA_DATE='01/01/2027'
BARROCA=[
  (('moagem', 'FS25_Barroca_Moagem', 'Moagem do Zêzere', '19 MB', 'Moagem de farinha com moinho-torre de 6 pisos, células de cereal e armazém de ensacamento.', 'Flour mill with a 6-storey tower mill, grain cells and a bagging warehouse.')),
  (('queijaria', 'FS25_Barroca_Queijaria', 'Queijaria da Serra', '15 MB', 'Queijaria com nave fechada, tanques de leite em inox e armazém de expedição.', 'Dairy with a closed hall, stainless milk tanks and a dispatch warehouse.')),
  (('carpintaria', 'FS25_Barroca_Carpintaria', 'Carpintaria da Serra', '10 MB', 'Carpintaria com oficina fechada, máquinas da GIANTS no pátio e armazém de expedição.', 'Carpentry with a closed workshop, GIANTS machines in the yard and a dispatch warehouse.')),
  (('cereais', 'FS25_Barroca_Cereais', 'Fábrica de Cereais do Zêzere', '14 MB', 'Fábrica de cereais de pequeno-almoço, edifícios fechados, moega e células.', 'Breakfast cereal factory with closed buildings, grain pit and cells.')),
  (('fiacao', 'FS25_Barroca_Fiacao', 'Fiação de Lã da Serra', '9 MB', 'Fiação com nave fechada de telhado em serra e armazém aberto.', 'Spinning mill with a closed saw-tooth roof hall and an open warehouse.')),
  (('conservas', 'FS25_Barroca_Conservas', 'Fábrica de Conservas da Beira', '23 MB', 'Fábrica de conservas com naves fechadas, moega dos legumes e armazém.', 'Cannery with closed halls, a vegetable pit and a warehouse.')),
  (('lagar', 'FS25_Barroca_Lagar', 'Lagar de Azeite da Beira', '20 MB', 'Lagar de azeite com lagar de pedra fechado, tanques em inox e nave de engarrafamento.', 'Oil mill with a closed stone press house, stainless tanks and a bottling hall.')),
  (('sumos', 'FS25_Barroca_Sumos', 'Sumos da Barroca', '23 MB', 'Fábrica de sumos com lagar de pedra, cubas em inox, armazém de expedição e telheiro.', 'Juice factory with a stone press house, stainless vats, a dispatch warehouse and a shed.')),
  (('silo', 'FS25_Barroca_SiloCereais', 'Silo de Cereais (Barroca)', '4 MB', 'Silo de cereais de 500 000 L com elevador, bica para camiões e bica para o comboio.', '500,000 L grain silo with elevator, truck spout and train spout.')),
]

T={
'pt':dict(lang='pt-PT',other='en',other_label='English',root='/',
  nav=('Mods','Sobre','YouTube'), about_path='/sobre/', rep_path='/reportar/', rep_nav='Reportar bug',
  rep=dict(title='Reportar um bug ou dar uma ideia — The Old Man Channel', h='Reportar um bug ou dar uma ideia',
    p='Encontraste um erro num mod ou tens uma ideia? Preenche aqui. A mensagem chega só a mim, não fica pública.',
    mod='Mod', other='Outro / geral', ver='Versão do mod', kind='Tipo', kinds=[('bug','Bug / erro'),('ideia','Ideia / sugestão'),('outro','Outro')],
    msg='Mensagem', msg_ph='O que aconteceu? O que estavas a fazer? Se for um bug, como se repete?',
    name='Nome ou alcunha (opcional)', email='Email para resposta (opcional)', email_note='Só o uso para te responder.',
    log='Ficheiro log.txt (opcional, até 3 MB)', log_note='Está em Documentos\\My Games\\FarmingSimulator2025\\log.txt. Ajuda muito com bugs.',
    send='Enviar', sending='A enviar…', ok='Obrigado! A mensagem foi enviada.', err='Não foi possível enviar. Tenta outra vez daqui a pouco, ou deixa um comentário num vídeo do canal.',
    e_message='Escreve uma mensagem um pouco maior.', e_email='Esse email não parece válido.', e_log='O ficheiro de log é maior do que 3 MB.'),
  bug_cta='Encontraste um bug ou tens uma ideia?', bug_btn='Reportar aqui',
  ab_title='Sobre — The Old Man Channel',
  ab_more=['<h3>Os mods</h3>Todos os mods deste site são gratuitos, feitos e testados por mim no Farming Simulator 25 para PC. Não há versões para consola.',
           '<h3>Partilhar</h3>Podes mostrar os mods em vídeos e streams à vontade. Se os partilhares, põe o link para este site em vez de enviares o ficheiro para outros sítios, para toda a gente ter sempre a versão mais recente.',
           '<h3>Problemas e ideias</h3>Encontraste um erro ou tens uma ideia? Deixa um comentário num vídeo do canal. Diz qual é o mod, a versão e, se puderes, junta o ficheiro log.txt da pasta <code>Documentos\\My Games\\FarmingSimulator2025</code>.'],
  title='The Old Man Channel — Mods para Farming Simulator 25',
  desc='Mods gratuitos para Farming Simulator 25 (PC), feitos pelo The Old Man Channel.',
  hero_h='Mods para Farming Simulator 25',
  hero_p='Mods gratuitos feitos à mão, testados no jogo, para PC. Feitos pelo The Old Man Channel.',
  hero_b1='Ver os mods', hero_b2='Canal no YouTube',
  mods_h='Mods', soon='Em breve', soon_p='Mais mods a caminho.',
  mods_title='Mods para Farming Simulator 25 — The Old Man Channel', mods_p='Todos os mods são gratuitos, para PC, feitos e testados no jogo.',
  w_h='Bem-vindo à quinta do Old Man', w_p='Vídeos de Farming Simulator 25 e mods feitos à mão, testados no jogo. Puxa uma cadeira e fica à vontade.',
  w_b1='Ver os mods', w_b2='Subscrever no YouTube',
  vid_h='Último vídeo', vid_p='Os vídeos mais recentes do canal, sempre atualizados.', vid_btn='▶ Ver o último vídeo', vid_note='O vídeo só carrega do YouTube quando carregas no botão.', vid_all='Todos os vídeos no YouTube →', shorts_h='Shorts recentes', vid_fail='Ver os vídeos no YouTube',
  feat_h2='Em destaque', feat_btn='Ver o mod',
  tiles=[('🚂','Mods grátis','Todos os mods são gratuitos e testados no jogo, para PC.','mods'),('▶','Vídeos','Construções, testes e séries no canal do YouTube.','yt'),('🐞','Bugs e ideias','Encontraste um problema? Diz-me pelo formulário.','rep')],
  rail_name='Old Man Channel — Caminho de Ferro',
  rail_short='Constrói a tua própria linha de comboio, com 6 locomotivas, 9 vagões, agulhas, garagens, lavagem e oficina.',
  about_h='Sobre',
  about_p='Olá, eu sou o Old Man! Faço vídeos de Farming Simulator no canal <b>The Old Man Channel</b>. Aqui partilho os mods que vou fazendo. São todos gratuitos e só para PC (Windows/Mac). Se encontrares algum problema, usa a página Reportar bug.',
  foot='Mods gratuitos, não oficiais. Farming Simulator é marca da GIANTS Software, que não está ligada a este site.',
  # mod page
  m_title='Old Man Channel — Caminho de Ferro | Mod FS25',
  m_lead='Constrói a tua linha de comboio no Farming Simulator 25. Os comboios seguem a via que construíste, sem nunca descarrilar.',
  i_ver='Versão', i_size='Tamanho', i_date='Atualizado', i_plat='Plataforma', plat='PC (Windows/Mac)', mp='Um jogador e multijogador',
  dl_b='Descarregar grátis', dl_note='Ficheiro .zip, não o descompactes.',
  feat_h='O que traz',
  feats=[
   ('21 peças de via','Agulhas normais e curtas, ligações duplas, cruzamentos em X a 90/45/30/11,5°, triângulos de inversão, ramificações de 3 e 5 vias, leque de 5 vias, batente de fim de linha e passagens de nível simples e automáticas (normal e espelhada) com barreiras. Tudo acompanha o terreno.'),
   ('6 locomotivas','Modelos de 1942, 1969, 1974, 1975, 1978 e 1995, com sons e buzinas próprios e número escolhido na loja.'),
   ('9 vagões','Cisternas (gasóleo, leite, gás), minério normal e curto, estilha, cereais com tampas de abrir, plataforma e madeira de 25 m compatíveis com Universal Autoload.'),
   ('Engates automáticos','Engates de garra que se articulam nas curvas. Os vagões engatam sozinhos ao encostar.'),
   ('Agulhas a pé ou na cabine','Muda as agulhas na alavanca ou a partir da cabine com a tecla X.'),
   ('Peso real do comboio','Quanto mais carga, mais custa arrancar e travar.'),
   ('Estação de carga de cereais','2 silos com 2 000 000 L que carregam comboios e camiões e recebem cereal de ambos.'),
   ('Garagens, lavagem e oficina','Garagens de 2 a 6 vias onde os comboios não ganham sujidade nem desgaste, lavagem automática com escovas e jatos de água, e oficina de tijolo que repara e pinta.'),
   ('Posto de combustível e poste de chamada','Abastece as locomotivas junto à linha e abre o menu do comboio no poste de chamada.'),
  ],
  gal_h='Locomotivas e vagões',
  names={'loco1940':'Locomotiva 1942','loco1969':'Locomotiva 1969','loco1974':'Locomotiva 1974','loco1976':'Locomotiva 1975','loco1978':'Locomotiva 1978','loco1995':'Locomotiva 1995','tankWagonDark':'Cisterna gasóleo','tankWagonMilk':'Cisterna leite','tankWagonGas':'Cisterna gás','oreWagon':'Vagão de minério','oreWagonShort':'Minério curto','chipsWagon':'Vagão de estilha','grainWagon':'Vagão de cereais','flatWagon':'Plataforma 25 m','timberWagon':'Vagão de madeira','estacaoCarga':'Estação de carga','railYardFan':'Leque de 5 vias'},
  inst_h='Como instalar',
  inst=['Descarrega o ficheiro <code>FS25_OldManChannel_Railway.zip</code>. Não o descompactes.',
        'Copia o .zip para a pasta de mods: <code>Documentos\\My Games\\FarmingSimulator2025\\mods</code>.',
        'Abre o jogo, ativa o mod ao carregar o teu save e começa a construir em <b>Construção &gt; Caminho de ferro</b>.'],
  warn='Não uses este mod ao mesmo tempo que a versão do ModHub (Lizard Railway Pack). Escolhe só uma.',
  ver_h='Histórico de versões',
  vers=[('1.2.4.27','Sair do mapa para o menu já não deixa o ecrã preto, um erro que acontecia às vezes. As locomotivas e os vagões guardados no depósito mantêm o gasóleo, o AdBlue, o desgaste, as horas, a pintura e a sujidade.'),
        ('1.2.4.25','As locomotivas e os vagões comprados vão agora para o depósito, com um aviso no ecrã. No menu do comboio, junto a um poste de chamada, escolhes «Pôr na linha aqui» e o vagão fica na via, ao teu lado. «Engatar no comboio» tem botão próprio e o vagão já não fica à frente da locomotiva. O que já está nas linhas fica no mesmo sítio.'),
        ('1.2.4.23','As colisões da placa giratória rodam agora com a ponte, que também leva quem estiver a pé em cima dela. Já não fica nenhuma colisão invisível no fosso. As texturas das laterais da ponte estão corrigidas.'),
        ('1.2.4.20','A placa giratória tem motores novos, mais realistas, montados no fosso ao lado da ponte. As locomotivas já não lhes tocam.'),
        ('1.2.4.19','Os troncos presos com cintas no vagão de madeira já não desaparecem ao gravar e voltar a carregar o jogo. As agulhas dos parques de vias já mudam com vagões estacionados nas vias ao lado, e mudar uma agulha para o jogo muito menos tempo.'),
        ('1.2.4.16','Corrigido: com este mod ativo, algumas máquinas de outras marcas, como semeadoras, desapareciam da loja. Já aparecem todas.'),
        ('1.2.4.15','A locomotiva vermelha de 6 eixos passa a chamar-se 1975 (antes 1976), com o número certo pintado e imagem nova na loja.'),
        ('1.2.4.14','A locomotiva de manobras passa a chamar-se 1942 (antes 1940), com imagem nova na loja.'),
        ('1.2.4.11','Cancelas avulsas para pores nas tuas passagens de nível: quando o comboio passa, fecham e o trânsito para. Os carros esperam numa zona curta junto à cancela.'),
        ('1.2.4.8','O vagão-cisterna de leite também passou a usar uma categoria própria (LC_TANKWAGONMILK), para que mapas lhe possam juntar líquidos novos, como o vinho do Reserva Especial.'),
        ('1.2.4.7','A lista de cargas do vagão de lascas passou a ser uma categoria própria (LC_CHIPSWAGON), para que mapas e outros mods lhe possam juntar produtos novos sem mexer neste mod.'),
        ('1.2.4.6','O monte de minério nos vagões de minério voltou a ficar certo e o vagão de lascas aceita outra vez as mesmas cargas de antes.'),
        ('1.2.4.4','A carga dos vagões fica guardada no save (antes perdia-se ao sair e voltar a entrar). Da 1.2.4.3: os vagões de minério levam também minério de ferro, concentrado de ferro e minério de ouro.'),
        ('1.2.4.2','A Köf II (locomotiva 1942) passa a andar a 50 km/h. Cruzamento em X de 11,5° e passagem de nível automática espelhada. O vagão de minério leva volfrâmio e a cisterna de leite leva sumo de morango e de tomate. As agulhas em linhas longas mudam em cerca de 1 s (antes até 48 s). Corrigidos o abastecimento das locomotivas na bomba e os carris a seguir o tabuleiro das pontes.'),
        ('1.2.3.7','Posto de gasóleo e DEF, armazém com cais duplo, poste de chamada do comboio, agulhas de mola e mudança de agulhas em 3.ª pessoa.'),
        ('1.1.2','Agulhas de mola, HUD do comboio redesenhado.'),
        ('1.1.1','Locomotiva 1942, vagões plataforma e de madeira (Universal Autoload), números escolhidos na loja, engates articulados, tecla X na cabine, multijogador, 19 peças de via e estação de carga de cereais.')],
  back='← Todos os mods',
  bar_name='Fábricas da Barroca',
  bar_short='9 fábricas (com a Destilaria da Serra) e um silo de cereais do mapa Barroca do Zêzere, para qualquer mapa. Um mod para cada.',
  bar_title='Fábricas da Barroca | Mods FS25',
  bar_lead='As fábricas do mapa Barroca do Zêzere, cada uma num mod próprio para pores em qualquer mapa. O pátio é nivelado e pintado de betão ao colocar.',
  bar_inst=['Descarrega só os que quiseres (cada um é um .zip). Não os descompactes.',
            'Copia os .zip para a pasta de mods: <code>Documentos\\My Games\\FarmingSimulator2025\\mods</code>.',
            'Ativa-os ao carregar o save. As fábricas estão em <b>Construção &gt; Produções &gt; Fábricas</b> e o silo em <b>Construção &gt; Silos</b>.'],
  bar_note='São peças grandes (o pátio mede até 200 x 130 m): escolhe um terreno largo e plano. As moegas e zonas do lado da via servem comboios de mods como o Old Man Channel — Caminho de Ferro.',
  bar_dl='Descarregar',
),
'en':dict(lang='en',other='pt',other_label='Português',root='/en/',
  nav=('Mods','About','YouTube'), about_path='/en/about/', rep_path='/en/report/', rep_nav='Report a bug',
  rep=dict(title='Report a bug or share an idea — The Old Man Channel', h='Report a bug or share an idea',
    p='Found a problem in a mod or have an idea? Fill this in. Your message only reaches me, it is not public.',
    mod='Mod', other='Other / general', ver='Mod version', kind='Type', kinds=[('bug','Bug / error'),('ideia','Idea / suggestion'),('outro','Other')],
    msg='Message', msg_ph='What happened? What were you doing? If it is a bug, how can it be repeated?',
    name='Name or nickname (optional)', email='Email for a reply (optional)', email_note='Only used to answer you.',
    log='log.txt file (optional, up to 3 MB)', log_note='It is in Documents\\My Games\\FarmingSimulator2025\\log.txt. Very helpful for bugs.',
    send='Send', sending='Sending…', ok='Thank you! Your message was sent.', err='Could not send. Try again in a moment, or leave a comment on one of the channel\'s videos.',
    e_message='Please write a slightly longer message.', e_email='That email does not look valid.', e_log='The log file is larger than 3 MB.'),
  bug_cta='Found a bug or have an idea?', bug_btn='Report it here',
  ab_title='About — The Old Man Channel',
  ab_more=['<h3>The mods</h3>Every mod on this site is free, made and tested by me in Farming Simulator 25 for PC. There are no console versions.',
           '<h3>Sharing</h3>Feel free to show the mods in videos and streams. If you share them, link to this site instead of uploading the file elsewhere, so everyone always gets the latest version.',
           '<h3>Problems and ideas</h3>Found a bug or have an idea? Leave a comment on one of the channel\'s videos. Say which mod and version and, if you can, include the log.txt file from <code>Documents\\My Games\\FarmingSimulator2025</code>.'],
  title='The Old Man Channel — Farming Simulator 25 mods',
  desc='Free Farming Simulator 25 mods (PC) made by The Old Man Channel.',
  hero_h='Farming Simulator 25 mods',
  hero_p='Free, hand-made mods, tested in game, for PC. Made by The Old Man Channel.',
  hero_b1='See the mods', hero_b2='YouTube channel',
  mods_h='Mods', soon='Coming soon', soon_p='More mods on the way.',
  mods_title='Farming Simulator 25 mods — The Old Man Channel', mods_p='Every mod is free, for PC, made and tested in game.',
  w_h="Welcome to the Old Man's farm", w_p='Farming Simulator 25 videos and hand-made mods, tested in game. Pull up a chair and make yourself at home.',
  w_b1='See the mods', w_b2='Subscribe on YouTube',
  vid_h='Latest video', vid_p="The channel's newest videos, always up to date.", vid_btn='▶ Watch the latest video', vid_note='The video only loads from YouTube when you press the button.', vid_all='All videos on YouTube →', shorts_h='Latest Shorts', vid_fail='Watch the videos on YouTube',
  feat_h2='Featured', feat_btn='See the mod',
  tiles=[('🚂','Free mods','Every mod is free and tested in game, for PC.','mods'),('▶','Videos','Builds, tests and series on the YouTube channel.','yt'),('🐞','Bugs and ideas','Found a problem? Tell me through the form.','rep')],
  rail_name='Old Man Channel Railway',
  rail_short='Build your own railway, with 6 locomotives, 9 wagons, switches, engine sheds, train wash and workshop.',
  about_h='About',
  about_p="Hi, I'm the Old Man! I make Farming Simulator videos on <b>The Old Man Channel</b>. This is where I share the mods I make. They are all free and PC only (Windows/Mac). If you find a problem, use the Report a bug page.",
  foot='Free, unofficial mods. Farming Simulator is a trademark of GIANTS Software, which is not connected to this site.',
  m_title='Old Man Channel Railway | FS25 mod',
  m_lead='Build your own railway in Farming Simulator 25. Trains follow the track you built, so they never derail.',
  i_ver='Version', i_size='Size', i_date='Updated', i_plat='Platform', plat='PC (Windows/Mac)', mp='Single player and multiplayer',
  dl_b='Free download', dl_note='.zip file, do not unzip it.',
  feat_h="What's inside",
  feats=[
   ('21 track pieces','Switches and short switches, parallel crossovers, 90/45/30/11.5° diamonds, turning wyes, 3 and 5-track yard ladders, symmetric 5-track fan, end-of-track buffer stop, rural and automatic level crossings (normal and mirrored). All follow the terrain.'),
   ('6 locomotives','Models from 1942, 1969, 1974, 1975, 1978 and 1995, with their own sounds and horns and a number you pick in the shop.'),
   ('9 wagons','Tanks (diesel, milk, gas), ore and short ore, woodchips, grain with opening hatches, 25 m flatbed and timber wagons that work with Universal Autoload.'),
   ('Automatic couplers','Knuckle couplers that swivel in curves. Wagons couple on their own when pushed together.'),
   ('Switches on foot or from the cab','Throw switches at the lever or from the cab with the X key.'),
   ('Real train weight','The more load, the harder it is to start and stop.'),
   ('Grain loading station','2 silos holding 2,000,000 L that load trains and trucks and take grain from both.'),
   ('Engine sheds, wash and workshop','Sheds for 2 to 6 tracks where trains get no dirt or wear, an automatic wash with brushes and water jets, and a brick workshop that repairs and repaints.'),
   ('Fuel station and call post','Refuel locomotives by the line and open the train menu at the call post.'),
  ],
  gal_h='Locomotives and wagons',
  names={'loco1940':'Locomotive 1942','loco1969':'Locomotive 1969','loco1974':'Locomotive 1974','loco1976':'Locomotive 1975','loco1978':'Locomotive 1978','loco1995':'Locomotive 1995','tankWagonDark':'Diesel tank','tankWagonMilk':'Milk tank','tankWagonGas':'Gas tank','oreWagon':'Ore wagon','oreWagonShort':'Short ore wagon','chipsWagon':'Woodchip wagon','grainWagon':'Grain wagon','flatWagon':'25 m flatbed','timberWagon':'Timber wagon','estacaoCarga':'Loading station','railYardFan':'5-track fan'},
  inst_h='How to install',
  inst=['Download <code>FS25_OldManChannel_Railway.zip</code>. Do not unzip it.',
        'Copy the .zip into your mods folder: <code>Documents\\My Games\\FarmingSimulator2025\\mods</code>.',
        'Start the game, enable the mod when loading your save and start building in <b>Construction &gt; Railway</b>.'],
  warn='Do not use this mod together with the ModHub version (Lizard Railway Pack). Pick only one.',
  ver_h='Version history',
  vers=[('1.2.4.27','Leaving the map for the main menu no longer ends in a black screen, an error that happened now and then. Locomotives and wagons kept in the depot keep their diesel, AdBlue, wear, hours, paint and dirt.'),
        ('1.2.4.25','Locomotives and wagons you buy now go to the depot, with a message on the screen. In the Train menu, next to a call post, choose «Put on the line here» and the wagon appears on the track beside you. «Couple to the train» has its own button and the wagon no longer ends up in front of the locomotive. Everything already on the lines stays where it is.'),
        ('1.2.4.23','The turntable collisions now turn with the bridge, which also carries anyone standing on it. No invisible collision is left in the pit. The textures on the sides of the bridge are fixed.'),
        ('1.2.4.20','The turntable has new, more realistic motors, mounted in the pit beside the bridge. Locomotives no longer touch them.'),
        ('1.2.4.19','Logs strapped on the timber wagon no longer disappear when you save and load the game. Yard switches can now be thrown with wagons parked on the tracks next to them, and throwing a switch pauses the game for much less time.'),
        ('1.2.4.16','Fixed: with this mod active, some machines from other brands, such as seeders, went missing from the shop. They all show up again.'),
        ('1.2.4.15','The red six-axle locomotive is now called 1975 (was 1976), with the right painted number and a new shop image.'),
        ('1.2.4.14','The shunting locomotive is now called 1942 (was 1940), with a new shop image.'),
        ('1.2.4.11','Standalone level-crossing gates for your own crossings: they close when a train passes and road traffic stops, with cars waiting in a short zone by the gate.'),
        ('1.2.4.8','The milk tank wagon now also uses a category of its own (LC_TANKWAGONMILK), so maps can add new liquids to it, such as the wine of the Reserva Especial.'),
        ('1.2.4.7','The chips wagon cargo list is now a category of its own (LC_CHIPSWAGON), so maps and other mods can add new products to it without touching this mod.'),
        ('1.2.4.6','The ore heap on the ore wagons looks right again and the chips wagon accepts the same loads as before.'),
        ('1.2.4.4','Wagon loads are now kept in the save (they were lost when leaving and loading again). From 1.2.4.3: ore wagons also carry iron ore, iron concentrate and gold ore.'),
        ('1.2.4.2','The Köf II (1942 locomotive) now runs at 50 km/h. 11.5° diamond crossing and mirrored automatic level crossing. The ore wagon carries tungsten and the milk tank carries strawberry and tomato juice. Switches on long lines now throw in about 1 s (was up to 48 s). Fixed loco refuelling at the pump and rails following bridge decks.'),
        ('1.2.3.7','Diesel and DEF fuel station, warehouse with double platform, train call post, spring switches and throwing switches in third person.'),
        ('1.1.2','Spring switches, redesigned train HUD.'),
        ('1.1.1','1942 locomotive, flatbed and timber wagons (Universal Autoload), numbers picked in the shop, swivel couplers, X key in the cab, multiplayer, 19 track pieces and grain loading station.')],
  back='← All mods',
  bar_name='Barroca factories',
  bar_short='9 factories (including Destilaria da Serra) and a grain silo from the Barroca do Zêzere map, for any map. One mod each.',
  bar_title='Barroca factories | FS25 mods',
  bar_lead='The factories of the Barroca do Zêzere map, each in its own mod to place on any map. The yard is levelled and painted concrete when placed.',
  bar_inst=['Download only the ones you want (each one is a .zip). Do not unzip them.',
            'Copy the .zip files into your mods folder: <code>Documents\\My Games\\FarmingSimulator2025\\mods</code>.',
            'Enable them when loading your save. Factories are in <b>Construction &gt; Productions &gt; Factories</b>, the silo in <b>Construction &gt; Silos</b>.'],
  bar_note='These are big placeables (the yard is up to 200 x 130 m): pick a wide, flat spot. The pits and zones on the track side work with train mods such as Old Man Channel Railway.',
  bar_dl='Download',
)}

def page(L, title, desc, body, path, depth):
    t=T[L]; up='../'*depth
    other_path = ('/en'+path) if L=='pt' else path[3:] or '/'
    if L=='en': other_path = path.replace('/en','',1) or '/'
    alt_pt = path if L=='pt' else (path.replace('/en','',1) or '/')
    alt_en = ('/en'+path) if L=='pt' else path
    fix=lambda u: (u.replace('/en/sobre/','/en/about/').replace('/en/reportar/','/en/report/').replace('/en/apoiantes/','/en/supporters/') if u.startswith('/en/') else u.replace('/about/','/sobre/').replace('/report/','/reportar/').replace('/supporters/','/apoiantes/'))
    other_path, alt_pt, alt_en = fix(other_path), fix(alt_pt), fix(alt_en)
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" hreflang="pt" href="https://theoldmanchannel.com{alt_pt}">
<link rel="alternate" hreflang="en" href="https://theoldmanchannel.com{alt_en}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="https://theoldmanchannel.com/img/og.jpg">
<meta property="og:type" content="website">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header class="topo"><div class="wrap">
  <a class="marca" href="{t['root']}"><img src="/img/logo.webp" alt="" width="44" height="44">The Old Man Channel</a>
  <nav>
    <a href="{t['root']}mods/">{t['nav'][0]}</a>
    <a href="{t['rep_path']}">{t['rep_nav']}</a>
    <a href="{t['about_path']}">{t['nav'][1]}</a>
    <a href="{AP[L]['path']}">{AP[L]['nav']}</a>
    <a href="{YT}" rel="noopener">{t['nav'][2]}</a>
    <a class="lingua" href="{other_path}" hreflang="{t['other']}">{t['other_label']}</a>
  </nav>
</div></header>
{body}
<footer><div class="wrap">
  <span>© 2026 The Old Man Channel</span>
  <span>{t['foot']}</span>
  <a href="{AP[L]['path']}">☕ {AP[L]['nav']}</a>
</div></footer>
</body>
</html>
'''

def mod_cards(t,r):
    L='pt' if r=='/' else 'en'
    m=MAP[L]
    def card(href,img,name,short,tags,foto=False):
        et=''.join(f'<span class="etiqueta">{x}</span>' for x in tags)
        cls='capa capa-foto' if foto else 'capa'
        wh='width="400" height="225"' if foto else 'width="200" height="200"'
        return f'''<a class="cartao" href="{href}">
      <div class="{cls}"><img src="{img}" alt="" {wh} loading="lazy"></div>
      <div class="corpo"><h3>{html.escape(name)}</h3><p>{html.escape(short)}</p>
      <div class="etiquetas">{et}</div></div>
    </a>'''
    mapa='Mapa' if L=='pt' else 'Map'
    mapas=[card(r+'mods/barroca-do-zezere/','/img/barroca/barroca_hero.webp',m['name'],m['short'],['FS25',mapa+' 4x','PC','v'+MAP_VER],True)]
    if RES_LIVE: mapas.append(card(r+'mods/barroca-reserva-especial/','/img/barroca/jogo_estacao.webp',RES[L]['name'],RES[L]['short'],['FS25',mapa+' 4x','PC','v'+RES_VER],True))
    if X16_LIVE: mapas.append(card(r+'mods/barroca-16x/','/img/barroca/jogo_floresta.webp',X16[L]['name'],X16[L]['short'],['FS25',mapa+' 16x','PC','v'+X16_VER],True))
    fab=[card(r+'mods/barroca/','/img/barroca/moagem.webp',t['bar_name'],t['bar_short'],['FS25','PC','v'+BARROCA_VER,'MP'])]
    trem=[card(r+'mods/railway/','/img/railway/loco1969.webp',t['rail_name'],t['rail_short'],['FS25','PC','v'+VER,'MP'])]
    veic=[]
    for P in PACKS:
        if P['slug'] not in PACK_LIVE or P.get('nocard'): continue
        c=card(r+'mods/'+P['slug']+'/','/img/'+P['img']+'/'+P['hero']+'.webp',P[L]['name'],P[L]['short'],['FS25','PC','v'+P['ver'],'MP'])
        (veic if P.get('cat')=='veiculos' else trem if P['slug']=='pecas-da-linha' else fab).append(c)
    cats=[(('Mapas','Maps'),mapas),(('Fábricas e minas','Factories and mines'),fab),(('Comboios','Trains'),trem),(('Veículos','Vehicles'),veic)]
    out=''
    for (hp,he),cs in cats:
        out+=f'<h2 class="categoria" style="margin:8px 0 18px">{hp if L=="pt" else he}</h2><div class="grelha" style="margin-bottom:40px">{"".join(cs)}</div>'
    return out

def home(L):
    import json as _j
    t=T[L]; r=t['root']
    links={'mods':r+'mods/','yt':YT,'rep':t['rep_path']}
    tiles=''.join(f'<a class="tile" href="{links[k]}"{" rel=\"noopener\"" if k=="yt" else ""}><span class="ico">{i}</span><h3>{h}</h3><p>{d}</p></a>' for i,h,d,k in t['tiles'])
    body=f'''<section class="hero boasvindas"><div class="wrap">
  <img src="/img/logo.webp" alt="The Old Man Channel" width="300" height="300">
  <div>
    <h1>{t['w_h']}</h1>
    <p>{t['w_p']}</p>
    <a class="btn" href="{r}mods/">{t['w_b1']}</a><a class="btn sec" href="{YT}?sub_confirmation=1" rel="noopener">{t['w_b2']}</a><a class="btn cafe" href="{KOFI}" rel="noopener">{AP[L]['cafe']}</a>
  </div>
</div></section>
<section><div class="wrap"><div class="tiles">{tiles}</div></div></section>
<section class="alt"><div class="wrap video-bloco">
  <div>
    <h2>{t['vid_h']}</h2>
    <p>{t['vid_p']}</p>
    <p id="vtitulo" class="vtitulo"></p>
    <p><a href="{YT}/videos" rel="noopener">{t['vid_all']}</a></p>
  </div>
  <div class="video" id="video">
    <a class="btn grande" id="vbtn" href="{YT}/videos" rel="noopener">{t['vid_fail']}</a>
  </div>
</div>
<div class="wrap" id="shortsbox" hidden>
  <h3 style="margin:36px 0 14px">{t['shorts_h']}</h3>
  <div class="shorts" id="shorts"></div>
</div></section>
<section><div class="wrap destaque">
  <img src="/img/barroca/barroca_hero.webp" alt="" width="420" height="236" loading="lazy" style="border-radius:var(--raio)">
  <div>
    <span class="etiqueta">{t['feat_h2']}</span>
    <h2 style="margin-top:10px">{MAP[L]['name']}</h2>
    <p>{MAP[L]['short']}</p>
    <div class="etiquetas"><span class="etiqueta">FS25</span><span class="etiqueta">4x</span><span class="etiqueta">PC</span><span class="etiqueta">v{MAP_VER}</span></div>
    <p style="margin-top:20px"><a class="btn" href="{r}mods/barroca-do-zezere/">{t['feat_btn']}</a> <a class="btn sec" style="color:var(--verde);border-color:var(--verde)" href="{r}mods/railway/">{t['rail_name']}</a></p>
  </div>
</div></section>
<section class="alt"><div class="wrap">
  <h2>{t['about_h']}</h2>
  <p style="max-width:720px">{t['about_p']} <a href="{t['about_path']}">{t['nav'][1]} →</a></p>
</div></section>
<script>
(async()=>{{const VB={_j.dumps(t['vid_btn'],ensure_ascii=False)};
try{{const d=await (await fetch('/api/latest')).json();const v=(d.videos||[])[0];
if(v){{const box=document.getElementById('video');box.textContent='';box.classList.add('com-capa');
box.style.backgroundImage='url(https://i.ytimg.com/vi/'+encodeURIComponent(v.id)+'/hqdefault.jpg)';
const b=document.createElement('button');b.type='button';b.className='btn grande';b.textContent=VB;box.appendChild(b);
document.getElementById('vtitulo').textContent=v.title;
b.addEventListener('click',()=>{{const f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+encodeURIComponent(v.id)+'?autoplay=1';
f.title=v.title;f.allow='autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;box.textContent='';box.style.backgroundImage='';box.appendChild(f);}});}}
const sh=d.shorts||[];if(sh.length){{const w=document.getElementById('shorts');
for(const s of sh){{const a=document.createElement('a');a.href='https://www.youtube.com/shorts/'+encodeURIComponent(s.id);a.rel='noopener';a.target='_blank';
const i=document.createElement('img');i.src='https://i.ytimg.com/vi/'+encodeURIComponent(s.id)+'/hqdefault.jpg';i.alt='';i.loading='lazy';
const c=document.createElement('span');c.textContent=s.title;a.append(i,c);w.appendChild(a);}}
document.getElementById('shortsbox').hidden=false;}}}}catch(_){{}}}})();
</script>'''
    return page(L,t['title'],t['desc'],body,r,0)

def mods_index(L):
    t=T[L]; r=t['root']
    body=f'''<section class="mod-topo"><div class="wrap" style="grid-template-columns:1fr">
  <div><h1>{t['mods_h']}</h1><p>{t['mods_p']}</p><p style="margin-top:14px">{AP[L]['cafe_mods']} <a class="btn cafe" href="{KOFI}" rel="noopener">{AP[L]['cafe']}</a></p></div>
</div></section>
<section><div class="wrap">{mod_cards(t,r)}</div></section>'''
    return page(L,t['mods_title'],t['mods_p'],body,r+'mods/',1)

def about(L):
    t=T[L]
    more=''.join(f'<li>{x}</li>' for x in t['ab_more'])
    body=f'''<section class="hero"><div class="wrap">
  <img src="/img/logo.webp" alt="The Old Man Channel" width="260" height="260">
  <div>
    <h1>{t['about_h']}</h1>
    <p>{t['about_p']}</p>
    <a class="btn" href="{YT}" rel="noopener">{t['hero_b2']}</a><a class="btn sec" href="{t['root']}mods/">{t['hero_b1']}</a>
  </div>
</div></section>
<section><div class="wrap">
  <ul class="lista">{more}</ul>
</div></section>'''
    return page(L,t['ab_title'],t['desc'],body,t['about_path'],1)

def report(L):
    t=T[L]; r=t['rep']
    import json as _j
    kinds=''.join(f'<option value="{v}">{n}</option>' for v,n in r['kinds'])
    msgs=_j.dumps({k:r[k] for k in ('sending','ok','err','e_message','e_email','e_log','send')},ensure_ascii=False)
    body=f'''<section class="mod-topo"><div class="wrap" style="grid-template-columns:1fr">
  <div><h1>{r['h']}</h1><p>{r['p']}</p></div>
</div></section>
<section><div class="wrap">
<form id="rep" class="form" novalidate>
  <input type="hidden" name="lang" value="{L}"><input type="hidden" name="t0" id="t0">
  <div class="hp" aria-hidden="true"><label>Website <input name="website" tabindex="-1" autocomplete="off"></label></div>
  <div class="linha">
    <label>{r['mod']}<select name="mod"><option>Old Man Channel Railway</option><option>Barroca do Zêzere</option><option>{T[L]['bar_name']}</option><option>{r['other']}</option></select></label>
    <label>{r['ver']}<input name="version" value="{VER}" maxlength="40"></label>
    <label>{r['kind']}<select name="kind">{kinds}</select></label>
  </div>
  <label>{r['msg']}<textarea name="message" rows="8" maxlength="5000" required placeholder="{r['msg_ph']}"></textarea></label>
  <div class="linha">
    <label>{r['name']}<input name="name" maxlength="60" autocomplete="nickname"></label>
    <label>{r['email']}<input name="email" type="email" maxlength="120" autocomplete="email"><small>{r['email_note']}</small></label>
  </div>
  <label>{r['log']}<input name="log" type="file" accept=".txt,text/plain"><small>{r['log_note']}</small></label>
  <button class="btn grande" type="submit">{r['send']}</button>
  <p id="estado" role="status"></p>
</form>
</div></section>
<script>
(()=>{{const M={msgs};const f=document.getElementById('rep'),e=document.getElementById('estado'),b=f.querySelector('button');
document.getElementById('t0').value=Date.now();
f.addEventListener('submit',async ev=>{{ev.preventDefault();e.className='';
const fd=new FormData(f),m=(fd.get('message')||'').trim(),em=(fd.get('email')||'').trim(),lg=fd.get('log');
if(m.length<10){{e.textContent=M.e_message;e.className='erro';return}}
if(em&&!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(em)){{e.textContent=M.e_email;e.className='erro';return}}
if(lg&&lg.size>3*1024*1024){{e.textContent=M.e_log;e.className='erro';return}}
b.disabled=true;b.textContent=M.sending;e.textContent='';
try{{const r=await fetch('/api/report',{{method:'POST',body:fd}});const j=await r.json().catch(()=>({{}}));
if(r.ok&&j.ok){{f.reset();document.getElementById('t0').value=Date.now();e.textContent=M.ok;e.className='ok'}}
else{{e.textContent=j.error==='message'?M.e_message:j.error==='email'?M.e_email:j.error==='log_size'?M.e_log:M.err;e.className='erro'}}}}
catch(_){{e.textContent=M.err;e.className='erro'}}
b.disabled=false;b.textContent=M.send}});}})();
</script>'''
    return page(L,r['title'],r['p'],body,t['rep_path'],1)

# ---- Barroca do Zêzere Reserva Especial (the "private" 4x, public on the site since 20/12) ----
import copy as _copy
RES_VER='1.4.0'; RES_SIZE='897 MB'; RES_DATE='02/01/2027'; RES_LIVE=True
RES_DL='https://github.com/theoldman1278-afk/theoldmanchannel-site/releases/download/reserva-v1.4.0/FS25_BarrocaDoZezerePrivado.zip'
RES=_copy.deepcopy(MAP)
RES['pt'].update(name='Barroca do Zêzere Reserva Especial', title='Barroca do Zêzere Reserva Especial — mapa 4x para FS25 | The Old Man Channel',
  short='A Barroca do Zêzere com tudo: vias do mod de comboios, passagens de nível com cancelas, medronhal e vinho.',
  lead='A versão "de garrafeira" da Barroca do Zêzere: o mesmo vale, mas com as linhas feitas com as peças do mod de comboios, passagens de nível com cancelas e semáforos, um medronhal para apanhar e vinho na fábrica de sumos.',
  feats=[('Linhas do mod de comboios','Vias, agulhas, passagens de nível com cancelas e semáforos do Old Man Channel Railway, pontos de chamada e a garagem com porta única.'),
    ('Medronhal','Medronheiros em filas, com apanha de outubro a dezembro, a Braud 9090X Medronho e o reboque EDK 650 Medronho. Os silos e o vagão de lascas aceitam medronho.'),
    ('Vinho','Receita de vinho na fábrica de sumos. Vende-se na Cooperativa e no Entreposto Sul.'),
    ('Destilaria (opcional)','Com o mod Destilaria da Serra, o medronho vira aguardente em garrafões.')]+[f for f in MAP['pt']['feats'] if f[0] not in ('Comboios incluídos','Duas linhas de comboio')],
  req=['<b>Old Man Channel — Caminho de Ferro</b> (1.2.4.9 ou mais recente), deste site.','<b>PlanET BGA Modular</b>, do ModHub.','Opcional: <b>Destilaria da Serra</b>, deste site.'],
  warn='Ao contrário do mapa normal, este precisa do mod de comboios ativo. Não uses os dois mapas Barroca no mesmo save.',
  inst=['Descarrega <code>FS25_BarrocaDoZezerePrivado.zip</code> (893 MB) e o mod de comboios. Não os descompactes.','Copia os .zip para <code>Documentos\\My Games\\FarmingSimulator2025\\mods</code>, junto com o PlanET BGA Modular.','Começa uma carreira nova, escolhe <b>Barroca do Zêzere Reserva Especial</b> e ativa o mod de comboios.'],
  vers=[('1.4.0','Primeira versão no site: linhas com as peças do mod de comboios, medronhal, vinho e garagem com porta única. Atualizado a 20/12: junções repostas, passagens de nível corrigidas, cancelas e muro da loja aberto (precisa do comboio 1.2.4.9 ou mais recente). Atualizado a 23/12: a quinta já começa com uma colheitadeira New Holland CH7.70, a frente de corte e o reboque dela (só num jogo novo). Atualizado a 25/12: a estação de lavagem das duas quintas tem agora um pórtico automático com escovas e a oficina passou para um sítio mais visível (só num jogo novo). Atualizado a 31/12: a aldeia foi melhorada com base em fotografias do local, com a capela e a estátua do Santuário, a Casa Grande, a escultura do Guarda-Rios e os postes de eletricidade refeitos (só num jogo novo). Atualizado a 1/1/2027: a descarga a granel nas fábricas e nos pontos de venda foi corrigida. Alguns reboques e vagões chegavam à zona de descarga e não descarregavam, como o vagão de leite na queijaria (funciona também nos jogos já começados). Atualizado a 2/1/2027: há duas cisternas novas na loja, MKS 8 Multi e MKS 32 Multi, que levam todos os líquidos, incluindo o leite de cabra. Atualiza também o mod de comboios para a versão 1.2.4.27.')])
RES['en'].update(name='Barroca do Zêzere Reserva Especial', title='Barroca do Zêzere Reserva Especial — FS25 4x map | The Old Man Channel',
  short='Barroca do Zêzere with everything: train-mod tracks, level crossings with gates, a strawberry tree orchard and wine.',
  lead='The "special reserve" bottling of Barroca do Zêzere: the same valley, but with the lines built from the train mod pieces, level crossings with gates and signals, a strawberry tree (medronho) orchard to harvest and wine at the juice factory.',
  feats=[('Train mod lines','Tracks, switches, level crossings with gates and signals from Old Man Channel Railway, call points and the single-door garage.'),
    ('Medronho orchard','Strawberry trees in rows, harvested October to December, with the Braud 9090X Medronho and the EDK 650 Medronho trailer. Silos and the chips wagon take the fruit.'),
    ('Wine','Wine recipe at the juice factory. Sells at the Cooperativa and Entreposto Sul.'),
    ('Distillery (optional)','With the Destilaria da Serra mod, the fruit becomes medronho brandy in demijohns.')]+[f for f in MAP['en']['feats'] if not f[0].lower().startswith(('trains','two railway','two train'))],
  req=['<b>Old Man Channel Railway</b> (1.2.4.9 or newer), from this site.','<b>PlanET BGA Modular</b>, from ModHub.','Optional: <b>Destilaria da Serra</b>, from this site.'],
  warn='Unlike the regular map, this one needs the train mod enabled. Do not use both Barroca maps in the same save.',
  inst=['Download <code>FS25_BarrocaDoZezerePrivado.zip</code> (893 MB) and the train mod. Do not unzip them.','Copy the .zip files into <code>Documents\\My Games\\FarmingSimulator2025\\mods</code>, together with PlanET BGA Modular.','Start a new career, pick <b>Barroca do Zêzere Reserva Especial</b> and enable the train mod.'],
  vers=[('1.4.0','First release on the site: lines built from the train mod pieces, medronho orchard, wine and single-door garage. Updated 20/12: junctions restored, level crossings fixed, gates and open shop wall (needs train mod 1.2.4.9 or newer). Updated 23/12: the farm now starts with a New Holland CH7.70 combine, its header and header trailer (new game only). Updated 25/12: the wash bay on both farms now has an automatic gantry with brushes, and the workshop moved to a more visible spot (new game only). Updated 31/12: the village was improved from photos of the real place, with the sanctuary chapel and statue, the Casa Grande, the Guarda-Rios kingfisher sculpture and the power poles rebuilt (new game only). Updated 1/1/2027: bulk unloading at the factories and selling points was fixed. Some trailers and wagons reached the unloading area but would not unload, such as the milk wagon at the dairy (also works in existing savegames). Updated 2/1/2027: two new tankers in the shop, MKS 8 Multi and MKS 32 Multi, carry every liquid, goat milk included. Update the train mod to version 1.2.4.27 as well.')])

# ---- Barroca do Zêzere 16x ----
X16_VER='1.4.0'; X16_SIZE='1,1 GB'; X16_DATE='02/01/2027'; X16_LIVE=True
X16_TAG='barroca16x-v1.4.0'
X16=_copy.deepcopy(RES)
X16['pt'].update(name='Barroca do Zêzere 16x', title='Barroca do Zêzere 16x — mapa 16x para FS25 | The Old Man Channel',
  short='A Barroca do Zêzere num mapa 16x, com medronhal e vinho, e muito terreno bravio à volta para começar do zero.',
  lead='A Barroca do Zêzere num mapa 16x: o vale, a aldeia e as linhas de comboio do Reserva Especial, com o medronhal e o vinho, rodeados de muito terreno bravio de mato e erva, como a zona abandonada. Ideal para começar do zero.',
  warn='Precisa do mod de comboios ativo e de um <b>jogo novo</b> (não carregues um save do mapa 4x). Versão nova: se encontrares algum problema, diz-me pelo formulário.',
  inst=['Descarrega <code>FS25_BarrocaDoZezere16x.zip</code> (1,1 GB) e o mod de comboios. Não os descompactes.','Copia os .zip para <code>Documentos\\My Games\\FarmingSimulator2025\\mods</code>, junto com o PlanET BGA Modular.','Começa uma carreira nova, escolhe <b>Barroca do Zêzere 16x</b> e ativa o mod de comboios.'],
  vers=[('1.4.0','Primeira versão no site: a Barroca num mapa 16x, com medronhal, vinho e as linhas do mod de comboios. Atualizado a 20/12: junções repostas, passagens de nível corrigidas, cancelas e muro da loja aberto (precisa do comboio 1.2.4.9 ou mais recente). Atualizado a 23/12: a quinta já começa com uma colheitadeira New Holland CH7.70, a frente de corte e o reboque dela (só num jogo novo). Atualizado a 25/12: a estação de lavagem das duas quintas tem agora um pórtico automático com escovas e a oficina passou para um sítio mais visível (só num jogo novo). Atualizado a 31/12: a aldeia foi melhorada com base em fotografias do local, com a capela e a estátua do Santuário, a Casa Grande, a escultura do Guarda-Rios e os postes de eletricidade refeitos (só num jogo novo). Atualizado a 1/1/2027: a descarga a granel nas fábricas e nos pontos de venda foi corrigida. Alguns reboques e vagões chegavam à zona de descarga e não descarregavam, como o vagão de leite na queijaria (funciona também nos jogos já começados). Atualizado a 2/1/2027: há duas cisternas novas na loja, MKS 8 Multi e MKS 32 Multi, que levam todos os líquidos, incluindo o leite de cabra. Atualiza também o mod de comboios para a versão 1.2.4.27.')])
X16['en'].update(name='Barroca do Zêzere 16x', title='Barroca do Zêzere 16x — FS25 16x map | The Old Man Channel',
  short='Barroca do Zêzere on a 16x map, with a strawberry tree orchard and wine, and plenty of wild land around to start from scratch.',
  lead='Barroca do Zêzere on a 16x map: the valley, the village and the railway lines of the Reserva Especial, with the medronho orchard and wine, surrounded by lots of wild scrub and grassland, like the abandoned zone. Ideal to start from scratch.',
  warn='Needs the train mod enabled and a <b>new game</b> (do not load a save from the 4x map). New release: if you find a problem, tell me through the form.',
  inst=['Download <code>FS25_BarrocaDoZezere16x.zip</code> (1.1 GB) and the train mod. Do not unzip them.','Copy the .zip files into <code>Documents\\My Games\\FarmingSimulator2025\\mods</code>, together with PlanET BGA Modular.','Start a new career, pick <b>Barroca do Zêzere 16x</b> and enable the train mod.'],
  vers=[('1.4.0','First release on the site: Barroca on a 16x map, with medronho orchard, wine and the train mod lines. Updated 20/12: junctions restored, level crossings fixed, gates and open shop wall (needs train mod 1.2.4.9 or newer). Updated 23/12: the farm now starts with a New Holland CH7.70 combine, its header and header trailer (new game only). Updated 25/12: the wash bay on both farms now has an automatic gantry with brushes, and the workshop moved to a more visible spot (new game only). Updated 31/12: the village was improved from photos of the real place, with the sanctuary chapel and statue, the Casa Grande, the Guarda-Rios kingfisher sculpture and the power poles rebuilt (new game only). Updated 1/1/2027: bulk unloading at the factories and selling points was fixed. Some trailers and wagons reached the unloading area but would not unload, such as the milk wagon at the dairy (also works in existing savegames). Updated 2/1/2027: two new tankers in the shop, MKS 8 Multi and MKS 32 Multi, carry every liquid, goat milk included. Update the train mod to version 1.2.4.27 as well.')])
for _L in ('pt','en'):
    X16[_L]['feats']=[(('Mapa 16x','Quatro vezes a área do mapa normal, com a Barroca no meio e muito terreno bravio à volta.') if _L=='pt' else ('16x map','Four times the area of the regular map, with Barroca in the middle and lots of wild land around.'))]+[f for f in X16[_L]['feats'] if f[0] not in ('Mapa 4x','4x map')]

def mapa_barroca(L, M=None, ver=None, size=None, date=None, dl=None, slug='barroca-do-zezere'):
    t=T[L]; r=t['root']; m=(M or MAP)[L]
    ver=ver or MAP_VER; size=size or MAP_SIZE; date=date or MAP_DATE; dl=dl or MAP_DL
    feats=''.join(f'<li><h3>{a}</h3>{b}</li>' for a,b in m['feats'])
    req=''.join(f'<li>{x}</li>' for x in m['req'])
    inst=''.join(f'<li>{x}</li>' for x in m['inst'])
    cred=''.join(f'<li>{x}</li>' for x in m['cred'])
    gal=''.join(f'<figure><a href="/img/barroca/{n}.webp"><img src="/img/barroca/{n}.webp" alt="{c}" loading="lazy" width="1600" height="900"></a><figcaption>{c}</figcaption></figure>' for n,c in m['gal'])
    about=''.join(f'<p>{x}</p>' for x in m['about'])
    vers=''.join(f'<details{" open" if i==0 else ""}><summary>v{v}</summary><p>{d}</p></details>' for i,(v,d) in enumerate(m['vers']))
    body=f'''<section class="mod-topo mapa-topo" style="background-image:linear-gradient(90deg,#123520f2 0%,#123520cc 45%,#12352033 100%),url(/img/barroca/barroca_hero.webp)"><div class="wrap" style="grid-template-columns:1fr">
  <div style="max-width:640px">
    <a href="{r}mods/" style="color:#dfe9da">{t['back']}</a>
    <h1>{m['name']}</h1>
    <p>{m['lead']}</p>
    <div class="info"><span>{t['i_ver']}: <b>{ver}</b></span><span>{t['i_size']}: <b>{size}</b></span><span>{t['i_date']}: <b>{date}</b></span><span>{t['i_plat']}: <b>{t['plat']}</b></span></div>
    <a id="download" class="btn grande" href="{dl}">⬇ {t['dl_b']}</a>
    <p style="font-size:.9rem;margin-top:10px">{t['dl_note']}</p>
    <p style="font-size:.95rem;margin-top:8px">{AP[L]['cafe_dl']} <a href="{KOFI}" rel="noopener" style="color:#ffd98a;font-weight:700">{AP[L]['cafe']}</a></p>
  </div>
</div></section>
<section><div class="wrap">
  <h2>{m['about_h']}</h2>
  <div style="max-width:780px">{about}</div>
  <h2 style="margin-top:36px">{t['feat_h']}</h2>
  <ul class="lista">{feats}</ul>
  <p class="aviso" style="margin-top:22px">{m['soon']}</p>
</div></section>
<section class="alt"><div class="wrap">
  <h2>{m['gal_h']}</h2>
  <div class="galeria galeria-grande">{gal}</div>
</div></section>
<section><div class="wrap">
  <h2>{m['req_h']}</h2>
  <ul>{req}</ul>
  <p class="aviso">{m['warn']}</p>
  <h2 style="margin-top:36px">{t['inst_h']}</h2>
  <ol class="passos">{inst}</ol>
  <p style="margin-top:22px"><b>{t['bug_cta']}</b> <a href="{t['rep_path']}">{t['bug_btn']} →</a></p>
</div></section>
<section class="alt"><div class="wrap">
  <h2>{t['ver_h']}</h2>
  <div class="versoes">{vers}</div>
  <h2 style="margin-top:36px">{m['cred_h']}</h2>
  <ul>{cred}</ul>
</div></section>'''
    return page(L,m['title'],m['short'],body,r+'mods/'+slug+'/',2)

def railway(L):
    t=T[L]; r=t['root']
    feats=''.join(f'<li><h3>{a}</h3>{b}</li>' for a,b in t['feats'])
    order=['loco1940','loco1969','loco1974','loco1976','loco1978','loco1995','tankWagonDark','tankWagonMilk','tankWagonGas','oreWagon','oreWagonShort','chipsWagon','grainWagon','flatWagon','timberWagon','estacaoCarga','railYardFan']
    gal=''.join(f'<figure><img src="/img/railway/{n}.webp" alt="{t["names"][n]}" loading="lazy" width="512" height="512"><figcaption>{t["names"][n]}</figcaption></figure>' for n in order)
    inst=''.join(f'<li>{s}</li>' for s in t['inst'])
    vers=''.join(f'<details{" open" if i==0 else ""}><summary>v{v}</summary><p>{d}</p></details>' for i,(v,d) in enumerate(t['vers']))
    body=f'''<section class="mod-topo"><div class="wrap">
  <div>
    <a href="{r}mods/" style="color:#dfe9da">{t['back']}</a>
    <h1>{t['rail_name']}</h1>
    <p>{t['m_lead']}</p>
    <div class="info"><span>{t['i_ver']}: <b>{VER}</b></span><span>{t['i_size']}: <b>{SIZE}</b></span><span>{t['i_date']}: <b>{DATE}</b></span><span>{t['i_plat']}: <b>{t['plat']}</b></span><span><b>{t['mp']}</b></span></div>
    <a id="download" class="btn grande" href="{DL}">⬇ {t['dl_b']}</a>
    <p style="font-size:.9rem;margin-top:10px">{t['dl_note']}</p>
    <p style="font-size:.95rem;margin-top:8px">{AP[L]['cafe_dl']} <a href="{KOFI}" rel="noopener" style="color:#ffd98a;font-weight:700">{AP[L]['cafe']}</a></p>
  </div>
  <img src="/img/railway/loco1995.webp" alt="" width="380" height="380">
</div></section>
<section><div class="wrap">
  <h2>{t['feat_h']}</h2>
  <ul class="lista">{feats}</ul>
</div></section>
<section class="alt"><div class="wrap">
  <h2>{t['gal_h']}</h2>
  <div class="galeria">{gal}</div>
</div></section>
<section><div class="wrap">
  <h2>{t['inst_h']}</h2>
  <ol class="passos">{inst}</ol>
  <p class="aviso">{t['warn']}</p>
  <p style="margin-top:22px"><b>{t['bug_cta']}</b> <a href="{t['rep_path']}">{t['bug_btn']} →</a></p>
</div></section>
<section class="alt"><div class="wrap">
  <h2>{t['ver_h']}</h2>
  <div class="versoes">{vers}</div>
</div></section>'''
    return page(L,t['m_title'],t['m_lead'],body,r+'mods/railway/',2)

def barroca(L):
    t=T[L]; r=t['root']
    base='https://github.com/theoldman1278-afk/theoldmanchannel-site/releases/download/'+BARROCA_TAG+'/'
    cards=''
    for k,mod,name,size,spt,sen in BARROCA:
        d=spt if L=='pt' else sen
        cards+=f'''<div class="cartao">
      <div class="capa"><img src="/img/barroca/{k}.webp" alt="{html.escape(name)}" width="256" height="256" loading="lazy"></div>
      <div class="corpo"><h3>{html.escape(name)}</h3><p>{html.escape(d)}</p>
      <div class="etiquetas"><span class="etiqueta">v{BARROCA_VER}</span><span class="etiqueta">{size}</span></div>
      <p style="margin-top:12px"><a class="btn" href="{base}{mod}.zip">⬇ {t['bar_dl']}</a></p></div>
    </div>'''
    D=[P for P in PACKS if P['slug']=='destilaria-da-serra'][0]
    for mod,k,npt,nen,size,dpt,den in D['items']:
        cards+=f'''<div class="cartao">
      <div class="capa"><img src="/img/destilaria/{k}.webp" alt="{html.escape(npt)}" width="256" height="256" loading="lazy"></div>
      <div class="corpo"><h3><a href="{r}mods/destilaria-da-serra/">{html.escape(npt if L=='pt' else nen)}</a></h3><p>{html.escape(D[L]['short'])}</p>
      <div class="etiquetas"><span class="etiqueta">v{D['ver']}</span><span class="etiqueta">{size}</span></div>
      <p style="margin-top:12px"><a class="btn" href="https://github.com/theoldman1278-afk/theoldmanchannel-site/releases/download/{D['tag']}/{mod}.zip">⬇ {t['bar_dl']}</a></p></div>
    </div>'''
    inst=''.join(f'<li>{s}</li>' for s in t['bar_inst'])
    body=f'''<section class="mod-topo"><div class="wrap">
  <div>
    <a href="{r}mods/" style="color:#dfe9da">{t['back']}</a>
    <h1>{t['bar_name']}</h1>
    <p>{t['bar_lead']}</p>
    <div class="info"><span>{t['i_ver']}: <b>{BARROCA_VER}</b></span><span>{t['i_date']}: <b>{BARROCA_DATE}</b></span><span>{t['i_plat']}: <b>{t['plat']}</b></span><span><b>{t['mp']}</b></span></div>
  </div>
  <img src="/img/barroca/moagem.webp" alt="" width="380" height="380">
</div></section>
<section><div class="wrap"><div class="grelha">{cards}</div></div></section>
<section class="alt"><div class="wrap">
  <h2>{t['inst_h']}</h2>
  <ol class="passos">{inst}</ol>
  <p class="aviso">{t['bar_note']}</p>
  <p style="margin-top:22px"><b>{t['bug_cta']}</b> <a href="{t['rep_path']}">{t['bug_btn']} →</a></p>
</div></section>'''
    return page(L,t['bar_title'],t['bar_lead'],body,r+'mods/barroca/',2)

# ---- New mod packs (one release per pack, one zip per mod) ----
PACKS=[
 dict(slug='minas-da-barroca', tag='minas-v1.0.0.0', ver='1.0.0.0', date='01/01/2027', img='minas', hero='minaOuro',
  pt=dict(name='Minas da Barroca', short='Minas de ferro e de ouro com lavaria e fundição: a cadeia completa, do monte às barras de ouro.',
    lead='Abre uma mina no teu mapa. Cada mina gasta gasóleo e tira minério; a lavaria transforma-o em concentrado e a fundição em lingotes de ferro, chapas de telhado ou barras de ouro. Cada peça é um mod próprio: descarrega só as que quiseres, mas o Barroca Minérios é obrigatório.',
    req='Obrigatório para todos: <b>Barroca Minérios</b> (o primeiro da lista). Ativa-o junto com as minas, lavarias e fundições.'),
  en=dict(name='Barroca Mines', short='Iron and gold mines with washing plant and smelter: the full chain, from the heap to gold bars.',
    lead='Open a mine on your map. Each mine burns diesel and digs ore; the washing plant turns it into concentrate and the smelter into iron ingots, roof plates or gold bars. Each piece is its own mod: download only the ones you want, but Barroca Minérios is required.',
    req='Required for all of them: <b>Barroca Minérios</b> (first in the list). Activate it together with the mines, washing plants and smelters.'),
  items=[
   ('FS25_Barroca_Minerios','minerios','Barroca Minérios','Barroca Minérios','4 MB','Produtos das minas (minério, concentrado, lingotes, barras de ouro), com montes, ícones e paletes. Sozinho não acrescenta nada à loja.','Mine products (ore, concentrate, ingots, gold bars) with heaps, icons and pallets. On its own it adds nothing to the shop.'),
   ('FS25_Barroca_MinaFerro','minaFerro','Mina de Ferro','Iron Mine','7 MB','Boca no monte, casa das máquinas, tapete e baia. Gasta gasóleo e põe o minério em monte ou enche camiões.','Portal in its own hill, machine house, conveyor and bay. Burns diesel and heaps the ore or fills trucks.'),
   ('FS25_Barroca_LavariaFerro','lavariaFerro','Lavaria do Ferro','Iron Ore Washing Plant','7 MB','Moega para camiões, nave fechada, espessador, silo do concentrado e baia da pedra.','Truck pit, closed hall, thickener, concentrate bin and stone bay.'),
   ('FS25_Barroca_FundicaoFerro','fundicaoFerro','Fundição do Ferro','Iron Smelter','8 MB','Forno a estilha: concentrado de ferro vira lingotes, e uma 2.ª linha lamina-os em chapas de telhado.','Wood chip furnace: iron concentrate becomes ingots, and a 2nd line rolls them into roof plates.'),
   ('FS25_Barroca_MinaOuro','minaOuro','Mina de Ouro','Gold Mine','7 MB','Boca no monte, casa das máquinas, tapete e baia. Gasta gasóleo e põe o minério em monte ou enche camiões.','Portal in its own hill, machine house, conveyor and bay. Burns diesel and heaps the ore or fills trucks.'),
   ('FS25_Barroca_LavariaOuro','lavariaOuro','Lavaria do Ouro','Gold Ore Washing Plant','7 MB','O minério sai em concentrado (big bags de 1000 L) e a pedra fica em monte para a pá carregadora.','The ore becomes concentrate (1000 L big bags) and the waste stone is heaped for a wheel loader.'),
   ('FS25_Barroca_FundicaoOuro','fundicaoOuro','Fundição do Ouro','Gold Smelter','7 MB','Forno a estilha: concentrado de ouro vira barras de ouro em paletes.','Wood chip furnace: gold concentrate becomes gold bars on pallets.'),
  ]),
 dict(slug='destilaria-da-serra', nocard=True, tag='destilaria-v1.0.0.0', ver='1.0.0.0', date='02/01/2027', img='destilaria', hero='destilaria',
  pt=dict(name='Destilaria da Serra', short='O velho lagar de xisto feito destilaria: whisky de malte e aguardente de medronho.',
    lead='O velho lagar de xisto feito destilaria. Dois alambiques de cobre fazem whisky de malte (cevada, água e estilha para a fornalha) e um alambique tradicional faz aguardente de medronho. O whisky sai em paletes de 4 barris de carvalho e a aguardente em paletes de 40 garrafões de 5 L. Se o teu mapa não tiver medronhos, a palete de medronho compra-se na loja.',
    req='Não precisa de outros mods.'),
  en=dict(name='Destilaria da Serra', short='The old schist olive mill turned into a distillery: malt whisky and medronho brandy.',
    lead='The old schist olive mill turned into a distillery. Two copper stills make malt whisky (barley, water and woodchips for the furnace) and a traditional still makes medronho (strawberry tree) brandy. Whisky comes out on pallets of 4 oak barrels and the brandy on pallets of 40 five-litre demijohns. If your map does not grow the fruit, the fruit pallet can be bought in the shop.',
    req='No other mods needed.'),
  gal=[('destilaria','A destilaria e o alpendre dos alambiques','The distillery and the stills porch'),('garrafao','Palete de 40 garrafões de aguardente','Pallet of 40 brandy demijohns')],
  items=[('FS25_Barroca_Destilaria','destilaria','Destilaria da Serra','Destilaria da Serra','33 MB','Descarga da cevada, estilha e medronho na moega coberta, água nas torneiras do depósito, paletes no estrado.','Barley, woodchips and fruit go into the covered pit, water into the tank taps, pallets onto the pad.')]),
 dict(slug='pecas-da-linha', tag='linha-v1.0.0.0', ver='1.0.0.0', date='20/12/2026', img='linha', hero='tremonha',
  pt=dict(name='Barroca Peças da Linha', short='Tremonha de carga, moega entre os carris e cais de paletes para ligar qualquer produção ao comboio.',
    lead='Peças para pôr junto à via: uma tremonha que enche os vagões com o que produz a produção mais próxima, uma moega entre os carris que manda a carga para a produção mais próxima (só o que ela gasta) um cais onde saem as paletes e as torneiras da linha. Servem qualquer produção, do mapa, de mods ou do jogo base, até 300 m.',
    req='Recomendado: <b>Old Man Channel — Caminho de Ferro</b>, para as peças encaixarem na via.'),
  en=dict(name='Barroca Track Pieces', short='Loading hopper, pit between the rails and pallet dock to link any production to the train.',
    lead='Pieces to place by the track: a loading hopper that fills wagons with the output of your nearest production, a pit between the rails that sends the cargo to the nearest production (only what it uses) a dock where the pallets come out, and track-side taps. They work with any production, from the map, mods or the base game, up to 300 m away.',
    req='Recommended: <b>Old Man Channel Railway</b>, so the pieces snap onto the track.'),
  gal=[('tremonha','Tremonha de carga do comboio','Train loading hopper'),('moega','Moega de descarga entre os carris','Unloading pit between the rails'),('cais','Cais de paletes','Pallet dock'),('torneiras','Torneiras da linha','Track-side taps')],
  items=[('FS25_Barroca_Linha','tremonha','Barroca Peças da Linha','Barroca Track Pieces','17 MB','Um mod com as 4 peças: tremonha de carga, moega de descarga, cais de paletes e torneiras da linha.','One mod with the 4 pieces: loading hopper, unloading pit, pallet dock and track-side taps.')]),
 dict(slug='ponsse-bison-8m', cat='veiculos', tag='bison8m-v1.0.0.0', ver='1.0.0.0', date='02/01/2027', img='bison', hero='bison8m',
  pt=dict(name='Ponsse Bison 8 m (sem grua)', short='O Ponsse Bison sem a grua e com a traseira mais comprida, para troncos de 8 m.',
    lead='O Ponsse Bison do jogo base sem a grua e com a traseira mais comprida: seis pares de fueiros para troncos de 8 m e cintas para prender a carga. A cabine e o motor são os do Bison original, e podes escolher correntes para as rodas. Feito a partir do modelo da GIANTS Software.',
    req='Não precisa de outros mods. Se usares o <b>Universal Autoload</b>, a zona de carga já vem definida para troncos de 8 m.'),
  en=dict(name='Ponsse Bison 8 m (no crane)', short='The Ponsse Bison without the crane and with a longer rear frame, for 8 m logs.',
    lead='The base game Ponsse Bison without the crane and with a longer rear frame: six pairs of stakes for 8 m logs and tension belts to secure the load. Same cab and engine as the original Bison, with optional tracks for the wheels. Based on the GIANTS Software model.',
    req='No other mods needed. If you use <b>Universal Autoload</b>, the loading area is already set for 8 m logs.'),
  items=[('FS25_BisonTroncos8m','bison8m','Ponsse Bison 8 m (sem grua)','Ponsse Bison 8 m (no crane)','10 MB','Na loja, nos transportadores florestais da Ponsse. Cerca de 14 m de comprimento: precisa de mais espaço para virar.','In the shop under Ponsse forestry forwarders. About 14 m long, so it needs more room to turn.')]),
 dict(slug='cisternas-liquidos', cat='veiculos', tag='cisternas-v1.0.0.0', ver='1.0.0.0', date='02/01/2027', img='cisternas', hero='mks32',
  pt=dict(name='Cisternas para todos os líquidos', short='As cisternas MKS 8 e MKS 32 do jogo, a levar todos os líquidos e com a cor do tanque à escolha.',
    lead='As cisternas MKS 8 (trator, 8 000 L) e MKS 32 (camião, 32 000 L) do jogo base, a levar todos os líquidos, um de cada vez: leite de vaca, de cabra e de búfala, água, sumo de uva, azeite e óleos, gasóleo, AdBlue, adubo líquido, herbicida, aditivo de silagem, chorume e digestato. Levam também os líquidos que o teu mapa juntar. Escolhes a cor do tanque na loja, para teres uma cor para cada líquido. Feito a partir dos modelos da GIANTS Software.',
    req='Não precisa de outros mods. As cisternas originais continuam na loja; estas chamam-se <b>MKS 8 Multi</b> e <b>MKS 32 Multi</b>.'),
  en=dict(name='Multi-Liquid Tankers', short='The base game MKS 8 and MKS 32 tankers, carrying every liquid, with the tank colour of your choice.',
    lead='The base game MKS 8 (tractor, 8,000 L) and MKS 32 (truck, 32,000 L) tankers, carrying every liquid, one at a time: cow, goat and buffalo milk, water, grape juice, olive and other oils, diesel, AdBlue, liquid fertilizer, herbicide, silage additive, slurry and digestate. They also take the liquids your map adds. Pick the tank colour in the shop, so each liquid can have its own colour. Based on the GIANTS Software models.',
    req='No other mods needed. The original tankers stay in the shop; these are called <b>MKS 8 Multi</b> and <b>MKS 32 Multi</b>.'),
  items=[('FS25_CisternasLiquidos','mks32','MKS 8 Multi e MKS 32 Multi','MKS 8 Multi and MKS 32 Multi','0,1 MB','Um mod com as duas cisternas. Na loja, na categoria das cisternas.','One mod with both tankers. In the shop under tankers.')]),
 dict(slug='semirreboque-taipais', cat='veiculos', tag='semirreboque-v1.0.0.0', ver='1.0.0.0', date='02/01/2027', img='semirreboque', hero='semirreboque', gal_h=('Detalhes','Details'),
  pt=dict(name='Semirreboque de Taipais 13,6 m', short='Semirreboque de 2 eixos com taipais baixos em alumínio, cintas e cores à escolha.',
    lead='Semirreboque de estrado com 13,6 m e 2 eixos, para paletes e carga geral. Tem taipais baixos em alumínio, painel com escada à frente, caixas de ferramenta e patas de apoio que descem quando desengatas. As cintas prendem a carga. Na loja escolhes a cor da estrutura, do chassis e das jantes, para condizer com o teu camião.',
    req='Não precisa de outros mods. Engata em qualquer camião com quinta roda.'),
  en=dict(name='Flatbed Semi-Trailer 13.6 m', short='2-axle semi-trailer with low aluminium sideboards, tension belts and your choice of colours.',
    lead='A 13.6 m flatbed semi-trailer with 2 axles, for pallets and general cargo. It has low aluminium sideboards, a headboard with a ladder, tool boxes and landing legs that come down when you unhitch. Tension belts secure the load. Choose the body, chassis and rim colours in the shop to match your truck.',
    req='No other mods needed. It hitches to any truck with a fifth wheel.'),
  gal=[('frente','Painel da frente com escada e ligações','Headboard with ladder and connections'),('patas','Patas de apoio com manivela','Landing legs with crank'),('traseira','Luzes e para-choques traseiro','Rear lights and underrun bar')],
  items=[('FS25_SemirreboqueTaipais','semirreboque','Semirreboque de Taipais 13,6 m','Flatbed Semi-Trailer 13.6 m','16 MB','Na loja, nos semirreboques e nos reboques de estrado.','In the shop under semi-trailers and flatbed trailers.')]),
]
PACK_LIVE={'semirreboque-taipais','minas-da-barroca','pecas-da-linha','destilaria-da-serra','ponsse-bison-8m','cisternas-liquidos'}

def pacote(L,P):
    t=T[L]; r=t['root']; d=P[L]
    base='https://github.com/theoldman1278-afk/theoldmanchannel-site/releases/download/'+P['tag']+'/'
    cards=''
    for mod,k,npt,nen,size,dpt,den in P['items']:
        n=npt if L=='pt' else nen; ds=dpt if L=='pt' else den
        cards+=f'''<div class="cartao">
      <div class="capa"><img src="/img/{P['img']}/{k}.webp" alt="{html.escape(n)}" width="256" height="256" loading="lazy"></div>
      <div class="corpo"><h3>{html.escape(n)}</h3><p>{html.escape(ds)}</p>
      <div class="etiquetas"><span class="etiqueta">v{P['ver']}</span><span class="etiqueta">{size}</span></div>
      <p style="margin-top:12px"><a class="btn" href="{base}{mod}.zip">⬇ {t['bar_dl']}</a></p></div>
    </div>'''
    gal=''.join(f'<div class="cartao"><div class="capa"><img src="/img/{P["img"]}/{k}.webp" alt="{html.escape(a if L=="pt" else b)}" width="256" height="256" loading="lazy"></div><div class="corpo"><h3>{html.escape(a if L=="pt" else b)}</h3></div></div>' for k,a,b in P.get('gal',[]))
    if gal: gal=f'<h2 style="margin-top:36px">{P.get("gal_h",("As peças","The pieces"))[L!="pt"]}</h2><div class="grelha">{gal}</div>'
    inst=''.join(f'<li>{s}</li>' for s in t['bar_inst'][:2])+('<li>Ativa-os ao carregar o save.</li>' if L=='pt' else '<li>Enable them when loading your save.</li>')
    body=f'''<section class="mod-topo"><div class="wrap">
  <div>
    <a href="{r}mods/" style="color:#dfe9da">{t['back']}</a>
    <h1>{d['name']}</h1>
    <p>{d['lead']}</p>
    <div class="info"><span>{t['i_ver']}: <b>{P['ver']}</b></span><span>{t['i_date']}: <b>{P['date']}</b></span><span>{t['i_plat']}: <b>{t['plat']}</b></span><span><b>{t['mp']}</b></span></div>
    <p style="font-size:.95rem;margin-top:8px">{AP[L]['cafe_dl']} <a href="{KOFI}" rel="noopener" style="color:#ffd98a;font-weight:700">{AP[L]['cafe']}</a></p>
  </div>
  <img src="/img/{P['img']}/{P['hero']}.webp" alt="" width="380" height="380">
</div></section>
<section><div class="wrap"><p class="aviso" style="margin-bottom:20px">{d['req']}</p><div class="grelha">{cards}</div>{gal}</div></section>
<section class="alt"><div class="wrap">
  <h2>{t['inst_h']}</h2>
  <ol class="passos">{inst}</ol>
  <p style="margin-top:22px"><b>{t['bug_cta']}</b> <a href="{t['rep_path']}">{t['bug_btn']} →</a></p>
</div></section>'''
    return page(L,d['name']+' | '+('Mods FS25' if L=='pt' else 'FS25 mods'),d['short'],body,r+'mods/'+P['slug']+'/',2)

def pack_cards(L):
    t=T[L]; r=t['root']; out=''
    if RES_LIVE:
        d=RES[L]
        out+=f'''<a class="cartao" href="{r}mods/barroca-reserva-especial/">
      <div class="capa capa-foto"><img src="/img/barroca/jogo_estacao.webp" alt="{html.escape(d['name'])}" width="400" height="225" loading="lazy"></div>
      <div class="corpo"><h3>{html.escape(d['name'])}</h3><p>{html.escape(d['short'])}</p>
      <div class="etiquetas"><span class="etiqueta">FS25</span><span class="etiqueta">{'Mapa 4x' if L=='pt' else '4x map'}</span><span class="etiqueta">PC</span><span class="etiqueta">v{RES_VER}</span></div></div></a>'''
    if X16_LIVE:
        d=X16[L]
        out+=f'''<a class="cartao" href="{r}mods/barroca-16x/">
      <div class="capa capa-foto"><img src="/img/barroca/jogo_floresta.webp" alt="{html.escape(d['name'])}" width="400" height="225" loading="lazy"></div>
      <div class="corpo"><h3>{html.escape(d['name'])}</h3><p>{html.escape(d['short'])}</p>
      <div class="etiquetas"><span class="etiqueta">FS25</span><span class="etiqueta">{'Mapa 16x' if L=='pt' else '16x map'}</span><span class="etiqueta">PC</span><span class="etiqueta">v{X16_VER}</span></div></div></a>'''
    for P in PACKS:
        if P['slug'] not in PACK_LIVE or P.get('nocard'): continue
        d=P[L]
        out+=f'''<a class="cartao" href="{r}mods/{P['slug']}/">
      <div class="capa"><img src="/img/{P['img']}/{P['hero']}.webp" alt="{html.escape(d['name'])}" width="256" height="256" loading="lazy"></div>
      <div class="corpo"><h3>{html.escape(d['name'])}</h3><p>{html.escape(d['short'])}</p>
      <div class="etiquetas"><span class="etiqueta">FS25</span><span class="etiqueta">PC</span><span class="etiqueta">v{P['ver']}</span><span class="etiqueta">MP</span></div></div></a>'''
    return out

AP={
'pt':dict(path='/apoiantes/', nav='Apoiar',
  title='Apoiar o canal — The Old Man Channel', h='Paga-me um café ☕',
  p='Todos os mods do site são e vão continuar grátis, para toda a gente. Se gostas do que faço e quiseres ajudar o canal, podes pagar-me um café. Não é obrigatório, mas ajuda muito a ter tempo para fazer mais mods.',
  cafe='☕ Paga-me um café', cafe_mods='Se os mods te ajudam, podes', cafe_dl='Gostaste do mod?',
  kofi='Pagar um café no Ko-fi', kofi_soon='O botão do Ko-fi chega em breve.',
  other_h='Outras formas de ajudar', other=['Subscrever o canal no YouTube e deixar um gosto nos vídeos.','Partilhar os mods com amigos.','Reportar bugs e dar ideias no formulário.']),
'en':dict(path='/en/supporters/', nav='Support',
  title='Support the channel — The Old Man Channel', h='Buy me a coffee ☕',
  p='All mods on this site are and will stay free, for everyone. If you like what I do and want to help the channel, you can buy me a coffee. It is never required, but it helps a lot to find time for more mods.',
  cafe='☕ Buy me a coffee', cafe_mods='If the mods help you, you can', cafe_dl='Enjoyed the mod?',
  kofi='Buy me a coffee on Ko-fi', kofi_soon='The Ko-fi button is coming soon.',
  other_h='Other ways to help', other=['Subscribe to the YouTube channel and like the videos.','Share the mods with friends.','Report bugs and send ideas through the form.']),
}

def apoiantes(L):
    a=AP[L]; t=T[L]
    kofi=f'<a class="btn grande" href="{KOFI}" rel="noopener">☕ {a["kofi"]}</a>' if KOFI else f'<p class="aviso">{a["kofi_soon"]}</p>'
    links=[YT, YT, t['rep_path']]
    other=''.join(f'<li><a href="{u}">{x}</a></li>' for x,u in zip(a['other'],links))
    body=f'''<section class="mod-topo"><div class="wrap" style="grid-template-columns:1fr">
  <div><h1>{a['h']}</h1><p>{a['p']}</p>{kofi}</div>
</div></section>
<section><div class="wrap">
  <h2>{a['other_h']}</h2><ul class="passos">{other}</ul>
</div></section>'''
    return page(L,a['title'],a['p'],body,a['path'],1)

for L in ('pt','en'):
    base = OUT if L=='pt' else OUT+'/en'
    os.makedirs(base+'/mods/railway',exist_ok=True)
    open(base+'/index.html','w').write(home(L))
    open(base+'/mods/index.html','w').write(mods_index(L))
    open(base+'/mods/railway/index.html','w').write(railway(L))
    os.makedirs(base+'/mods/barroca-do-zezere',exist_ok=True)
    open(base+'/mods/barroca-do-zezere/index.html','w',encoding='utf-8').write(mapa_barroca(L))
    if RES_LIVE:
        os.makedirs(base+'/mods/barroca-reserva-especial',exist_ok=True)
        open(base+'/mods/barroca-reserva-especial/index.html','w',encoding='utf-8').write(mapa_barroca(L,RES,RES_VER,RES_SIZE,RES_DATE,RES_DL,'barroca-reserva-especial'))
    if X16_LIVE:
        os.makedirs(base+'/mods/barroca-16x',exist_ok=True)
        open(base+'/mods/barroca-16x/index.html','w',encoding='utf-8').write(mapa_barroca(L,X16,X16_VER,X16_SIZE,X16_DATE,'https://github.com/theoldman1278-afk/theoldmanchannel-site/releases/download/'+X16_TAG+'/FS25_BarrocaDoZezere16x.zip','barroca-16x'))
    os.makedirs(base+'/mods/barroca',exist_ok=True)
    open(base+'/mods/barroca/index.html','w',encoding='utf-8').write(barroca(L))
    for P in PACKS:
        if P['slug'] not in PACK_LIVE: continue
        os.makedirs(base+'/mods/'+P['slug'],exist_ok=True)
        open(base+'/mods/'+P['slug']+'/index.html','w',encoding='utf-8').write(pacote(L,P))
    ap=OUT+T[L]['about_path']; os.makedirs(ap,exist_ok=True)
    open(ap+'index.html','w').write(about(L))
    rp=OUT+T[L]['rep_path']; os.makedirs(rp,exist_ok=True)
    open(rp+'index.html','w').write(report(L))
    pp=OUT+AP[L]['path']; os.makedirs(pp,exist_ok=True)
    open(pp+'index.html','w',encoding='utf-8').write(apoiantes(L))
open(OUT+'/404.html','w').write(page('pt','Página não encontrada','',f'<section><div class="wrap"><h2>404</h2><p>Esta página não existe. <a href="/">Voltar ao início</a> · <a href="/en/">Back to home</a></p></div></section>','/',0))
print('ok')
