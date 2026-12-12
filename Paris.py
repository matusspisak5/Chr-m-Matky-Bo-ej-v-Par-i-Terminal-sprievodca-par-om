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
        else:
            print("\nTýmto smerom sa nedá ísť.")


veze_matky_bozej = Room(
    "Veže Chrámu Matky Božej",
    "Stojíte vysoko na galérii Chrámu Matky Božej uprostred rieky Seiny. "
    "Pod vami sa ako kamenný koberec rozprestiera stredoveký Paríž roku 1482 "
    "rozdelený do troch veľkých celkov: Ostrova Cité priamo pod vami, "
    "Univerzity na južnom brehu a Mesta na severnom brehu."
)

ostrov_cite = Room(
    "Ostrov Cité",
    "Kolíska Paríža v tvare lode zakotvenej uprostred Seiny. "
    "Je to husté bludisko úzkych uličiek, krivých domov a nespočetných kostolov, "
    "ktorému dominuje mohutná katedrála a kráľovský palác na západnom cípe."
)

justicny_palac = Room(
    "Justičný palác a Sainte-Chapelle",
    "Na západnom konci ostrova Cité sa týči starý kráľovský palác s vežami "
    "a špicatou zlatou strechou kaplnky Sainte-Chapelle, ktorá sa ligoce "
    "ako relikviár zo skla a kameňa."
)

maly_most = Room(
    "Malý most (Petit-Pont)",
    "Kamenný most preklenujúci úzke južné rameno Seiny, "
    "husto lemovaný drevenými domami kupcov a pisárov, "
    "spájajúci Ostrov Cité so štvrťou Univerzity."
)

most_zmenarnikov = Room(
    "Most zmenárnikov (Pont au Change)",
    "Rušný most ponad široké severné rameno Seiny. "
    "Pod jeho oblúkmi hučia vodné mlyny a nad ním stoja dvojposchodové domy "
    "plné zlatníkov, zmenárnikov a remeselníkov."
)

univerzita = Room(
    "Štvrť Univerzity (Latinská štvť)",
    "Južný breh Seiny plný kolégií, kláštorov a rušných uličiek, "
    "kde sa mieša latinčina študentov so zvonom desiatok kostolov. "
    "Z brehu sa terasovito dvíha až k pahorku svätej Genovévy."
)

sorbonna = Room(
    "Sorbonna a Kolegiá",
    "Srdce parížskej učenosti. V úzkych dvoroch a kamenných sálach sa "
    "schádzajú majstri a študenti z celej Európy v dlhých talároch "
    "a vedú vášnivé teologické dišputy."
)

hora_sv_genovevy = Room(
    "Hora svätej Genovévy (Montagne Sainte-Geneviève)",
    "Najvyšší bod južného brehu korunovaný starobylým opátstvom svätej Genovévy. "
    "Odtiaľto vidno celý amfiteáter striech Univerzity zvažujúci sa k Seine."
)

opactvo_saint_victor = Room(
    "Opátstvo Saint-Victor",
    "Mohutné opevnené opátstvo na juhovýchodnom okraji Univerzity "
    "pri brehu Seiny, obklopené záhradami, vinicami a tichými krížovými chodbami."
)

opactvo_saint_germain = Room(
    "Opátstvo Saint-Germain-des-Prés",
    "Opevnený kláštor za západnými hradbami Univerzity, obkolesený vlastnou "
    "vodnou priekopou, lúkami Pré-aux-Clercs a tromi vysokými zvonicami."
)

mesto = Room(
    "Mesto (La Ville) – Severný breh",
    "Najväčšia a najbohatšia časť Paríža na pravom brehu Seiny. "
    "Je to nekonečné more špicatých štítov, komínov, trhovísk, "
    "kupeckých domov a palácov obkolesené mohutným vencom hradieb."
)

namestie_greve = Room(
    "Námestie Grève a Dom s piliermi",
    "Široké šikmé priestranstvo zvažujúce sa priamo k vode Seiny. "
    "Stojí tu radnica v starom Dome s piliermi, prístavisko lodí "
    "i kamenný pranier uprostred rušného námestia."
)

trznica = Room(
    "Veľká tržnica (Les Halles)",
    "Hlučné obchodné srdce severného brehu. Pod drevenými prístreškami "
    "a okolo fontány Neviniatok sa tiesnia stánky súkenníkov, mäsiarov, "
    "pekárov a kupcov z celého kráľovstva."
)

stary_louvre = Room(
    "Starý Louvre",
    "Tmavá stredoveká pevnosť na západnom okraji Mesta pri Seine "
    "so štyrmi nárožnými baštami a mohutnou centrálnou vežou, "
    "ktorej tieň dopadá na pokojnú hladinu rieky."
)

predmestie_saint_honore = Room(
    "Predmestie Saint-Honoré a brána",
    "Západný okraj Paríža pri mohutnej mestskej bráne v hradbách Karola V., "
    "za ktorou sa už začínajú otvorené polia, veterné mlyny a vidiecke cesty."
)

palac_saint_pol = Room(
    "Palác Saint-Pol",
    "Rozľahlé kráľovské sídlo na východe Mesta tvorené skupinou palácov, "
    "galérií, ovocných sadov, voliér a uzavretých záhrad za vysokými múrmi."
)

bastila = Room(
    "Pevnosť Bastila (Bastille Saint-Antoine)",
    "Osem mohutných kruhových kamenných veží strážiacich východnú bránu Paríža. "
    "Hlboké priekopy, padacie mosty a holé múry vzbudzujú rešpekt "
    "nad celým východným obzorom mesta."
)

dvor_divov = Room(
    "Dvor divov (Cour des Miracles)",
    "Skryté bludisko krivých chatrčí, slepých uličiek a blata na severe Mesta, "
    "kam sa po zotmení sťahujú žobráci, tuláci a kejklíri z celého Paríža."
)

montfaucon = Room(
    "Šibenica Montfaucon",
    "Ponurá kamenná stavba so šestnástimi vysokými piliermi na holom návrší "
    "severovýchodne za hradbami Paríža, čnejúca nad krajinou ako pochmúrna silueta."
)

veze_matky_bozej.items.append("mosadzný ďalekohľad")
sorbonna.items.append("latinský pergamen")
namestie_greve.items.append("mestská pečať")

veze_matky_bozej.exits["dole"] = ostrov_cite

ostrov_cite.exits["hore"] = veze_matky_bozej
ostrov_cite.exits["západ"] = justicny_palac
ostrov_cite.exits["juh"] = maly_most
ostrov_cite.exits["sever"] = most_zmenarnikov

justicny_palac.exits["východ"] = ostrov_cite

maly_most.exits["sever"] = ostrov_cite
maly_most.exits["juh"] = univerzita

most_zmenarnikov.exits["juh"] = ostrov_cite
most_zmenarnikov.exits["sever"] = mesto

univerzita.exits["sever"] = maly_most
univerzita.exits["juh"] = sorbonna
univerzita.exits["východ"] = opactvo_saint_victor
univerzita.exits["západ"] = opactvo_saint_germain

sorbonna.exits["sever"] = univerzita
sorbonna.exits["juh"] = hora_sv_genovevy

hora_sv_genovevy.exits["sever"] = sorbonna

opactvo_saint_victor.exits["západ"] = univerzita
opactvo_saint_germain.exits["východ"] = univerzita

mesto.exits["juh"] = most_zmenarnikov
mesto.exits["východ"] = namestie_greve
mesto.exits["sever"] = trznica
mesto.exits["západ"] = stary_louvre

namestie_greve.exits["západ"] = mesto
namestie_greve.exits["východ"] = palac_saint_pol

trznica.exits["juh"] = mesto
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

player = Player(veze_matky_bozej)

while True:
    print(f"\n--- Poloha: {player.current_room.name} ---")
    print(player.current_room.description)
    print("." * 70)
    print("Možnosti pohybu:")
    for smer, cielova_miestnost in player.current_room.exits.items():
        print(f"  - {smer} -> {cielova_miestnost.name}")

    command = input("\nKtorým smerom sa chcete vydať? ").lower().strip()

    if command == "koniec":
        print("Ďakujeme za prehliadku starého Paríža!")
        break
    else:
        player.move(command)
