class Room:

  def __init__(self, name, description):
    self.name = name
    self.description = description
    self.exits = {}
    self.items = []


class Player:

  def __init__(self, starting_room):
    self.current_room = starting_room
    self.inventory = []

  def move(self, direction):
    if direction in self.current_room.exits:
      self.current_room = self.current_room.exits[direction]
      print(f"\nPresúvate sa smerom ({direction}) do: {self.current_room.name}.")
    else:
      print("\nTýmto smerom cesta nevedie!")


# --- Miestnosti (Sprievodca Parížom roku 1482) ---

veze_matky_bozej = Room(
    "Veže chrámu Matky božej",
    "Vitajte vysoko nad Parížom pätnásteho storočia. Z tejto vyhliadky máte"
    " pred sebou celé trojmesto: ostrov Staré mesto v strede, Univerzitu na"
    " ľavom brehu a Nové mesto na pravom brehu. Desaťtisíc kovových hlasov"
    " zvonov tu pod vami znie ako obrovský orchester. (dole -> Predchrámie)",
)

predchramie = Room(
    "Predchrámie",
    "Nachádzate sa na námestí pred katedrálou v srdci ostrova Staré mesto,"
    " ktorý pripomína veľkú loď zakotvenú uprostred Seiny piatimi mostami. Na"
    " juhu vidíte ponuré priečelie nemocnice, na západe sa týči čipkovitá"
    " vežička Svätej kaplnky. (hore -> Veže chrámu Matky božej / západ ->"
    " Súdny palác / sever -> Most Matky božej / juh -> Malý most)",
)

sudny_palac = Room(
    "Súdny palác",
    "Stojíte na západnom výbežku ostrova pri kráľovských záhradách a Svätej"
    " kaplnke. Práve tu sa súdia previnenia a odtiaľto vidieť aj na"
    " Prievozníkov ostrovček skrytý v tieni vysokých stromov. (východ ->"
    " Predchrámie)",
)

maly_most = Room(
    "Malý most",
    "Kráčate po kamennom moste husto zastavanom domami, ktorých strechy od"
    " riečnych pár predčasne zelenajú a plesnivejú. Most spája ostrov s ľavým"
    " brehom. (sever -> Predchrámie / juh -> Malý Châtelet)",
)

maly_chatelet = Room(
    "Malý Châtelet",
    "Pred vami stojí rozľahlý, nízky zhluk pevnostných veží, ktorého"
    " rozďavené nádvorie pohlcuje koniec Malého mosta a stráži vstup do"
    " Univerzitnej štvrte. (sever -> Malý most / juh -> Ulica svätého Jakuba)",
)

ulica_svateho_jakuba = Room(
    "Ulica svätého Jakuba (Univerzitná štvrť)",
    "Vstúpili ste na jednu z dvoch hlavných tepien Paríža, ktorá pretína"
    " kompaktný balvan štyridsiatich dvoch škôl a študentských kolégií. Od"
    " brehu Seiny sem dolieha spev a krik práčok tĺčucich do bielizne."
    " (sever -> Malý Châtelet / západ -> Palác Cluny / východ -> Opátstvo"
    " svätého Viktora / juh -> Vrch svätej Genovévy)",
)

palac_cluny = Room(
    "Palác Cluny a Juliánove kúpele",
    "Obdivujete zachovaný stredoveký palác Cluny a hneď vedľa neho mohutné"
    " rímske klenuté oblúky Juliánových kúpeľov – poslednú viditeľnú stopu"
    " rímskej vrstvy pod kôrou stredoveku. (východ -> Ulica svätého Jakuba /"
    " západ -> Nesleská veža)",
)

nesleska_veza = Room(
    "Nesleská veža",
    "Stojíte pri jednej zo štyroch nárožných veží Paríža, ktorá na ľavom"
    " brehu zakončuje hradby Filipa Augusta priamo oproti kráľovskému Louvru."
    " (východ -> Palác Cluny)",
)

vrch_svatej_genovevy = Room(
    "Vrch svätej Genovévy",
    "Vystúpili ste na návršie v juhovýchodnej časti Univerzity, korunované"
    " štvorhrannou vežou kláštora svätej Genovévy a Pápežskou bránou. Úzke"
    " krivolaké uličky sa odtiaľto ako strapce domov rútia dolu k rieke."
    " (sever -> Ulica svätého Jakuba / západ -> Opátstvo svätého Hermana)",
)

opatstvo_svateho_hermana = Room(
    "Opátstvo svätého Hermana Na lúkach",
    "Nachádzate sa za mestskými hradbami uprostred lúk. Tento opevnený"
    " kláštor a šľachtické sídlo s padacím mostom, cimburím a tromi"
    " ihlicovitými románskymi vežami patrí k najkrajším pamiatkam okolia."
    " (východ -> Vrch svätej Genovévy)",
)

opatstvo_svateho_viktora = Room(
    "Opátstvo svätého Viktora",
    "Za bránou Tournelle pri oblúkovom moste cez riečku Bièvre stojí opátstvo"
    " s osemhrannou vežou z jedenásteho storočia a náhrobkom Ľudovíta Tučného."
    " (západ -> Ulica svätého Jakuba)",
)

most_matky_bozej = Room(
    "Most Matky božej",
    "Prechádzate po kamennom moste lemovanom domami smerom na pravý breh."
    " Vedľa neho sa Seine stavia do cesty aj Zmenárenský most a drevený"
    " Mlynársky most. (juh -> Predchrámie / sever -> Tržnica a Námestie de"
    " Grève)",
)

trznica = Room(
    "Tržnica a Námestie de Grève (Stred Nového mesta)",
    "Ocitli ste sa v rušnom centre pravého brehu. Všade navôkol sa tiesnia"
    " meštianske domy ako bunky v úli, týči sa tu pranier na Tržnici, Stĺpový"
    " dom na námestí de Grève, kamenný Châtelet i múry cintorína Neviniatok."
    " (juh -> Most Matky božej / západ -> Starý Louvre / východ -> Palác"
    " Saint-Pol / sever -> Dvor divov)",
)

stary_louvre = Room(
    "Starý Louvre",
    "Pred vami sa dvíha obrovská pevnosť Filipa Augusta – kamenná hydra so"
    " štyriadvadsiatimi vežami a mohutnou hlavnou vežou uprostred, strážiaca"
    " západný cíp Nového mesta pri Seine. (východ -> Tržnica / západ ->"
    " Predmestie Saint-Honoré)",
)

predmestie_saint_honore = Room(
    "Predmestie Saint-Honoré a Svinský trh",
    "Za hradbami Louvru sa rozprestierajú lúky, záhrady Malého Bretónska a"
    " Svinský trh, uprostred ktorého stojí pochmúrna guľatá pec na trestanie"
    " peňazokazcov. (východ -> Starý Louvre)",
)

palac_saint_pol = Room(
    "Palác Saint-Pol a Tournelles",
    "Vstúpili ste do mesta v meste – kráľovskej rezidencie s dvadsiatimi"
    " dvoma kniežacími komnatami, záhradami, zverincami, herňami a lesom"
    " štíhlych vežičiek susedného paláca Tournelles. (západ -> Tržnica /"
    " východ -> Bastila)",
)

bastila = Room(
    "Bastila",
    "Pri bráne svätého Antona sa týči zväzok mohutných, atramentovo čiernych"
    " veží obkolesených hlbokou priekopou, so zdvihnutým padacím mostom,"
    " spustenými mrežami a delami trčiacimi z cimburia. (západ -> Palác"
    " Saint-Pol / sever -> Montfaucon)",
)

dvor_divov = Room(
    "Dvor divov",
    "Medzi kláštormi severného pásu opátstiev sa skrývajú zhnité strechy a"
    " rozlámaná ohrada Dvora divov – jediného svetského ohnivka v tejto"
    " zbožnej reťazi stavieb. (juh -> Tržnica / východ -> Montfaucon)",
)

montfaucon = Room(
    "Montfaucon",
    "Na vŕšku uprostred pustých plání medzi osadami Courtille a Saint-Laurent"
    " stojí skrčená kamenná stavba na podomletej podmurovke, pripomínajúca z"
    " diaľky zrúcané stĺporadie. (juh -> Bastila / západ -> Dvor divov)",
)

# --- Predmety ---
veze_matky_bozej.items.append("bronzové srdce zvona")
predchramie.items.append("pergamen s erbom Paríža")
palac_cluny.items.append("rímsky kameň z kúpeľov")
trznica.items.append("článok železnej riečnej reťaze")
palac_saint_pol.items.append("kráľovský astroláb")
dvor_divov.items.append("zašlá minca")

# --- Východy ---
veze_matky_bozej.exits["dole"] = predchramie

predchramie.exits["hore"] = veze_matky_bozej
predchramie.exits["západ"] = sudny_palac
predchramie.exits["juh"] = maly_most
predchramie.exits["sever"] = most_matky_bozej

sudny_palac.exits["východ"] = predchramie

maly_most.exits["sever"] = predchramie
maly_most.exits["juh"] = maly_chatelet

maly_chatelet.exits["sever"] = maly_most
maly_chatelet.exits["juh"] = ulica_svateho_jakuba

ulica_svateho_jakuba.exits["sever"] = maly_chatelet
ulica_svateho_jakuba.exits["západ"] = palac_cluny
ulica_svateho_jakuba.exits["východ"] = opatstvo_svateho_viktora
ulica_svateho_jakuba.exits["juh"] = vrch_svatej_genovevy

palac_cluny.exits["východ"] = ulica_svateho_jakuba
palac_cluny.exits["západ"] = nesleska_veza

nesleska_veza.exits["východ"] = palac_cluny

opatstvo_svateho_viktora.exits["západ"] = ulica_svateho_jakuba

vrch_svatej_genovevy.exits["sever"] = ulica_svateho_jakuba
vrch_svatej_genovevy.exits["západ"] = opatstvo_svateho_hermana

opatstvo_svateho_hermana.exits["východ"] = vrch_svatej_genovevy

most_matky_bozej.exits["juh"] = predchramie
most_matky_bozej.exits["sever"] = trznica

trznica.exits["juh"] = most_matky_bozej
trznica.exits["západ"] = stary_louvre
trznica.exits["východ"] = palac_saint_pol
trznica.exits["sever"] = dvor_divov

stary_louvre.exits["východ"] = trznica
stary_louvre.exits["západ"] = predmestie_saint_honore

predmestie_saint_honore.exits["východ"] = stary_louvre

palac_saint_pol.exits["západ"] = trznica
palac_saint_pol.exits["východ"] = bastila

bastila.exits["západ"] = palac_saint_pol
bastila.exits["sever"] = montfaucon

dvor_divov.exits["juh"] = trznica
dvor_divov.exits["východ"] = montfaucon

montfaucon.exits["juh"] = bastila
montfaucon.exits["západ"] = dvor_divov

# --- Spustenie hry ---
player = Player(veze_matky_bozej)

while True:
  print(f"\n--- Poloha: {player.current_room.name} ---")
  print(player.current_room.description)

  command = input("\nKtorým smerom sa chcete vydať? ").lower().strip()

  if command == "koniec":
    print("Ďakujeme za prehliadku starého Paríža!")
    break
  else:
    player.move(command)
