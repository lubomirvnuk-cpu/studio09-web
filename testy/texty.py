"""Texty testov áut. Schvaľuje Lubo (dokument „Testy áut“). Najnovší test je prvý v zozname.
karta = číslo fotky do prehľadov, smer = kam sa auto na nej pozerá (vlavo/vpravo) – podľa toho sa skosí hrana, aby neodrezala predok."""

E220D = dict(
    adresa='mercedes-e220d', slug='mercedes-e220d', auto='Mercedes E 220 d', kod='W214', celynazov='Mercedes-Benz E 220 d (W214)',
    smer='vlavo', podtitul='auto, v ktorom sa prestanete ponáhľať', mesiac='október 2026', zverejnene='2026-12-23', upravene='2026-12-23',
    titulok='Mercedes E 220 d (W214): skúsenosti, spotreba a test',
    popis='Skúsenosti s Mercedesom E 220 d W214: skutočná spotreba na diaľnici aj v kombinovanej jazde, čo mu vyčítam a čo skontrolovať pri kúpe jazdeného.',
    hlavna=('01', 'Mercedes E 220 d W214 v čiernej metalíze, pohľad spredu'), karta='01',
    uvod=['Niektoré autá vás chcú ohromiť. E-čko vás chce upokojiť. Sadnete si, zavriete dvere a svet zrazu hovorí tichšie.',
          'Toto je E 220 d Avantgarde z novembra 2025. Má mimoriadne vydarený dvojlitrový diesel so 197 koňmi, k nemu malý elektromotor, deväťstupňový automat a pohon zadných kolies.'],
    telo=[
        ('text', 'Prvý dojem', [
            'Čierna metalíza, maska posiata drobnými hviezdami a hviezdy aj v zadných svetlách. Naživo to pôsobí skôr elegantne než vystatovačne.',
            'Vnútri je prístrojovka jeden veľký displej, druhý máte v strede a okolo vás tlmené svetlo, ktorému si farbu vyberiete sami. Sedadlá majú látkový stred, takže sa na nich v lete neprilepíte a v zime vďaka vyhrievaniu neprimrznete. Možno z nich nerazí luxus ako z brúsenej kože, no na praktické jazdenie sú veľmi príjemné.',
            'Ak by ste v tejto výbave predsa len zatúžili po niečom nadštandardnom, k dispozícii je obrovská panoráma nad predným aj zadným radom sedadiel, ktorá interiér presvetlí a dodá mu úplne iný charakter.'],
         ('14', 'Maska Mercedesu E 220 d s drobnými hviezdami'), 'fl'),
        ('text', 'Za volantom', [
            'Tento dvojliter patrí k tomu najkultúrnejšiemu, čo medzi štvorvalcovými dieslami existuje. Vibrácie sa do interiéru prenášajú len pri prudšom stlačení plynu, inak o ňom prakticky neviete.',
            'Na semafore motor zhasne a znova naskočí tak jemne, že si to všimnete iba na otáčkomeri. Stará sa o to mild hybrid. Pri rozbehu pridá do 23 koní navyše, a tak sa takmer päťmetrové auto pohne bez zaváhania. V eko režime si po uvoľnení plynu len tak potichu plachtí.',
            'Naozaj ho však pochopíte až na diaľnici. To ticho, komfort, vlastný svet... Auto som priviezol z okolia Mníchova po vlastnej osi a po niekoľkohodinovej ceste som sa, čestné slovo, cítil oddýchnutý.',
            'A spotreba? Pri predpisovej jazde po diaľnici hlboko pod 5 litrov. Rakúske a nemecké diaľnice, kde je viacero rýchlostných obmedzení, dokonca stlačili v mojom prípade spotrebu pod 4 litre na 3,7 litra (!) na 100 kilometrov.'],
         ('07', 'Interiér Mercedesu E 220 d s digitálnou prístrojovkou'), 'vysoka'),
        ('veta', 'Palubák v takomto režime po dotankovaní ukazoval dojazd okolo <b>1 600 km.</b><br>To nie je preklep.', ('05', 'Mercedes E 220 d zozadu')),
        ('bodyfoto', 'Drobnosti, ktoré mu vyčítam', [
            ('Dotykové plôšky na volante', 'Chcú cvik. Trafiť sa do správnej úrovne hlasitosti je chirurgický zákrok.'),
            ('Pár plastov, ktoré sem nepatria', 'Páčky na výduchoch alebo zadná strana opierok hlavy. V aute za takéto peniaze si to všimnete.'),
            ('Drobné ergonomické nedostatky', 'Okrem dotykových plôšok mi prekáža občasné nechcené otvorenie priehradky lakťom či neposlušné výsuvné kľučky (reagujú o zlomok sekundy neskôr, než potrebujete, keď sa ponáhľate a občas si ich tak nechcene naspäť zasuniete).'),
            ('Podvozok', 'Bez vzduchu je trochu tvrdší, než som čakal. Ako odškodné je menej nákladný na údržbu.')],
         ('09', 'Volant Mercedesu E 220 d s dotykovými plôškami'), ''),
        ('body', 'Na čo sa pozrieť pri kúpe',
         'Generácia W214 sa predáva od roku 2023, takže dlhodobé štatistiky porúch zatiaľ neexistujú. Podľa toho, čo sa doteraz ukázalo, by som pri kúpe skontroloval toto:', [
            ('Zvolávacie akcie', 'Podľa VIN ich overí každý servis Mercedes-Benz. Doteraz sa týkali najmä kabeláže prevodovky pri verziách 4x4 (výroba do februára 2024) a softvéru asistentov (do januára 2024).'),
            ('Displeje a softvér', 'Najčastejšia sťažnosť majiteľov sú zamrznuté alebo samovoľne reštartované obrazovky. Väčšinou pomohla aktualizácia, preto sa pýtajte, kedy ju auto dostalo naposledy. Pri skúšobnej jazde vyskúšajte navigáciu, prepojenie s telefónom aj parkovaciu kameru.'),
            ('Asistenti', 'Zapnite adaptívny tempomat, ak ho auto má, vedenie v pruhu a parkovacie senzory. Na prístrojovke nesmie zostať žiadne chybové hlásenie.'),
            ('48-voltový systém', 'Motor má na semafore zhasnúť a hladko naskočiť. Pozor na hlásenia o batérii, hlavne ak auto dlhšie stálo.'),
            ('Studený štart', 'Príďte skôr, než predajca auto zohreje. Po zahriatí má motor stíchnuť a nemá svietiť AdBlue ani filter pevných častíc.'),
            ('Podvozok', 'Zistite, či má auto klasické pruženie, alebo vzduchové. Vzduch je pohodlnejší, no po záruke drahší na opravu. Po noci státia nesmie byť žiadny roh nižšie.'),
            ('Kľučky a ovládanie', 'Vyskúšajte všetky štyri výsuvné kľučky, dotykové plôšky na volante, okná a panorámu.'),
            ('Záruka a servis', 'Overte, odkedy záruka beží a či v digitálnej servisnej knižke nechýba žiadna predpísaná prehliadka.')],
         'A jedna všeobecná rada: nekupujte diesel, ak jazdíte päť kilometrov do práce a späť. Potrebuje sa zohriať a prečistiť si filter. Na krátke trasy vám radšej poradím niečo iné.'),
    ],
    zaver=dict(nadpis='Naše E-čko', foto=('02', 'Mercedes E 220 d Avantgarde z ponuky Studio09'),
               text=['Jeden majiteľ, 28 000 km, záruka do novembra 2027, letná aj zimná sada pneumatík v cene. Stojí 49 900 € s DPH, bez DPH 40 569 €, s možnosťou odpočtu. Stále s vôňou novoty a bez akýchkoľvek problémov tak, ako očakávate od predvádzačky u dílera.'],
               verdikt='Kupujte ho, ak veľa jazdíte a chcete prísť oddýchnutí. Nekupujte ho, ak hľadáte športovca. Toto auto nesúťaží, toto auto cestuje.'),
    otazky=[('Koľko spotrebuje Mercedes E 220 d?', 'Výrobca udáva 4,8 litra. V testoch vychádzalo 6,2 až 6,6 litra pri svižnejšej jazde, pokojný vodič sa pod 5 litrov dostane bez akýchkoľvek ťažkostí. Ja v kombinovanom režime registrujem hodnotu 4,7 litra.'),
            ('Je E 220 d hybrid?', 'Je to mild hybrid. Elektromotor pomáha pri rozbehu, len na elektrinu však auto nejazdí a nabíjať ho netreba.'),
            ('Dá sa pri tomto kuse odpočítať DPH?', 'Áno, cena je s DPH. Koľko si odpočítate, závisí od toho, ako auto používate. Viac v článku <a href="/poradna/odpocet-dph-pri-kupe-auta/">Odpočet DPH pri kúpe auta</a>.')],
    clanky=[('odpocet-dph-pri-kupe-auta', 'Odpočet DPH pri kúpe auta'), ('hybrid-plug-in-alebo-elektro', 'Hybrid, plug-in, alebo elektro?')],
    fotky=['01', '02', '05', '07', '09', '14'],
)

MINI = dict(
    adresa='mini-cooper', slug='mini-cooper', auto='MINI Cooper Blackfriars', kod='', celynazov='MINI Cooper Blackfriars (F56)',
    smer='vpravo', podtitul='besný drobec, z ktorého nechcete vystúpiť', mesiac='december 2026', zverejnene='2026-12-23', upravene='2026-12-23',
    titulok='MINI Cooper (F56): skúsenosti, spotreba a spoľahlivosť',
    popis='Skúsenosti s MINI Cooper F56 s trojvalcom 1.5 a automatom: ako jazdí, koľko spotrebuje, čo sa na ňom kazí a na čo sa pozrieť pri kúpe jazdeného.',
    hlavna=('01', 'MINI Cooper Blackfriars vo svetlosivej metalíze s čiernou strechou'), karta='01',
    uvod=['Sú autá, ktoré si kupujete rozumom. A potom je tu MINI. Rozum vám povie, že za rovnaké peniaze zoženiete väčšie auto s normálnym kufrom. Má pravdu. Lenže rozum v ňom ešte nikdy neprešiel dve zákruty za sebou.',
          'Toto je Cooper zo špeciálnej edície Blackfriars. 1,5-litrový benzínový trojvalec s turbom a 136 koňmi, šesťstupňový automat a panoráma. V garáži ho mám len krátko, no priznávam, že po jeho kľúči siaham častejšie než po iných.'],
    telo=[
        ('text', 'Prvý dojem', [
            'Toto MINI vás dostane ešte v stoji. Karoséria v unikátnej svetlosivej metalíze, čierna strecha, čierne sedemnástky a na blatníku malý nápis Blackfriars. Je to štvrť v Londýne, kde kedysi hrávala Shakespearova divadelná spoločnosť. Edícia bola určená pre Francúzsko a na výbave nešetrili: panoramatická strecha, LED svetlá, navigácia a sedadlá v kombinácii kože a látky.',
            'Vnútri je to ihrisko pre dospelých. Motor neštartujete tlačidlom, ale červeným páčkovým prepínačom ako v lietadle. V strede palubnej dosky svieti veľký kruh s farebným lemom a otáčkomer s tachometrom sedia rovno na stĺpiku volantu. Praktické to pri čistení veľmi nie je. No nudné ani trochu.'],
         ('10', 'Interiér MINI Cooper Blackfriars s okrúhlym stredovým displejom'), 'fl'),
        ('text', 'Za volantom', [
            'Sedíte nízko, kolesá máte v rohoch a na každý pohyb volantom príde odpoveď hneď. Všetci píšu o motokáre. Chcel som byť originálny, ale lepšie prirovnanie nemám. V tom istom kruhovom objazde, kde iné autá len pretrpíte, si tu dáte pokojne ešte jedno kolo navyše.',
            'Trojvalec ma prekvapil. Čakal som mixér, dostal som ochotný motor, ktorý „táhne vocpodu“ a na stovku pustí MINI za necelých osem sekúnd. Na papieri to nie je žiadna senzácia. Lenže v aute, kde sedíte tak blízko pri ceste, je sedemdesiatka pocitovou stovkou. Klasický šesťstupňový automat k nemu sedí, v meste necítiť, že radí.',
            'Panoráma je v kategórii štýlových áut veľmi príjemný bonus. Presvetlí interiér a v teplejších mesiacoch dodáva jazde dvojnásobne lepší pocit.'],
         ('17', 'Otvorená panoramatická strecha MINI Cooper'), ''),
        ('veta', 'Rozum v ňom ešte nikdy neprešiel <b>dve zákruty za sebou.</b>', ('04', 'MINI Cooper Blackfriars zozadu')),
        ('body', 'Drobnosti, ktoré mu odpustíte', '', [
            ('Podvozok je tuhý', 'Na sedemnástkach vám povie o každej dážďovke na ceste.'),
            ('Vzadu je miesto skôr núdzové', 'Deti v sedačke áno, dvaja dospelí maximálne na pár minút. Na dovolenku vo štvorici nie.'),
            ('Kufor má 211 litrov', 'Veľký nákup zvládne, veľký kočík a batožinu naraz nie. Po sklopení sedadiel je z neho 731 litrov.'),
            ('Na diaľnici ho počuť', 'Je to mestské auto a nehanbí sa za to.'),
            ('Otáča sa ako väčšie auto', 'Na takú malú karosériu má prekvapivo veľký polomer otáčania, 10,8 metra.'),
            ('Trojvalec je trojvalec', 'Auto je živé, no vibrujúci prejav trojvalca v nižších otáčkach nemusí sadnúť každému.')], ''),
        ('bodyfoto', 'Čo sa na ňom kazí', [
            ('Štartovacia batéria', 'Keď MINI nechá niekoho v štichu, býva to väčšinou ona. Vymeniť ju je našťastie maličkosť.'),
            ('Tlmiče a pružiny', 'Tuhý podvozok a horšie cesty robia svoje.'),
            ('Panoráma', 'Prejdite sa po rozbitej ceste a počúvajte, či nehrká.'),
            ('Olej', 'Pýtajte sa na servisnú históriu.')],
         ('19', 'Nápis Blackfriars na blatníku MINI Cooper'), 'fl',
         ['Prekvapivo málo. Nemecký autoklub ADAC ho v štatistike porúch radí medzi najspoľahlivejšie autá a práve motorizáciu so 136 koňmi označuje za ideálnu voľbu. Ani technické kontroly TÜV sa naň nesťažujú, najčastejšie vytýkajú svetlá.',
          'Aj tak by som sa pri každom jazdenom MINI tejto generácie pozrel na pár vecí:']),
    ],
    zaver=dict(nadpis='Naše MINI', foto=('03', 'MINI Cooper Blackfriars z ponuky Studio09'),
               text=['Nehavarované, v originálnom laku a po servise. Históriu sme preverili v Cebii, bez záznamu o poškodení, certifikát k dispozícii. Má nové pneumatiky, dva kľúče a STK aj EK do novembra 2028. Je čerstvo po servise u autorizovaného partnera BMW a jazdí parádne.'],
               verdikt='Kupujte ho, ak jazdíte sami alebo vo dvojici a chcete, aby vás bavila aj cesta po rožky. Ak vozíte kočík alebo často jazdíte dlhšie trasy po diaľnici, radšej vám ukážem niečo iné.'),
    otazky=[('Koľko MINI Cooper spotrebuje?', 'V teste ADAC mal Cooper priemer 5,2 litra, v meste 6,1. V bežnom živote rátajte skôr so siedmimi litrami, pri krátkych mestských trasách aj viac. Ja som sa však ani pri dynamickej jazde v meste nedostal v priemere vyššie ako zhruba 8 litrov.'),
            ('Je trojvalec v MINI spoľahlivý?', 'Áno. Problémy s ložiskami sa spájajú s prvými kusmi do jari 2015. Modely z roku 2018 sú overené, motory sa používajú aj v obľúbených modeloch BMW.'),
            ('Hodí sa MINI ako rodinné auto?', 'Ako druhé výborne. Ako jediné skôr pre dvoch.'),
            ('Čím sa líši Blackfriars od bežného Coopera?', 'Výbavou. V základe má čierne 17-palcové kolesá, LED svetlomety, navigáciu, panoramatickú strechu a zadné parkovacie senzory.')],
    clanky=[('kupa-auta-od-predajcu-alebo-sukromnej-osoby', 'Auto zo zahraničia: od predajcu, alebo od súkromníka?'), ('leasing-dovezeneho-auta', 'Leasing dovezeného auta')],
    fotky=['01', '03', '04', '10', '17', '19'],
)

TESTY = [MINI, E220D]
