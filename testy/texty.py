"""Texty testov áut. Schvaľuje Lubo (dokument „Testy áut“). Najnovší test je prvý v zozname.
karta = číslo fotky do prehľadov, smer = kam sa auto na nej pozerá (vlavo/vpravo) – podľa toho sa skosí hrana, aby neodrezala predok."""

E220D = dict(
    adresa='mercedes-e220d', slug='mercedes-e220d', dalsi='mercedes-v220d', auto='Mercedes E 220 d', kod='W214', celynazov='Mercedes-Benz E 220 d (W214)',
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
    adresa='mini-cooper', slug='mini-cooper', dalsi='mercedes-e220d', auto='MINI Cooper Blackfriars', kod='', celynazov='MINI Cooper Blackfriars (F56)',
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

RIFTER = dict(
    adresa='peugeot-e-rifter', slug='peugeot-e-rifter', dalsi='mercedes-v220d', auto='Peugeot e-Rifter', kod='', celynazov='Peugeot e-Rifter 50 kWh',
    smer='vpravo', podtitul='krabica, ktorá šetrí peniaze', mesiac='september 2026', zverejnene='2026-12-23', upravene='2026-12-23',
    titulok='Peugeot e-Rifter: skúsenosti, skutočný dojazd a test',
    popis='Skúsenosti s Peugeotom e-Rifter: skutočný dojazd v meste, na diaľnici aj v mraze, nabíjanie, čo mu odpustíte a komu sa hodí.',
    hlavna=('07', 'Peugeot e-Rifter Allure s otvorenými posuvnými dverami'), karta='03',
    uvod=['S e-Rifterom vám pred kaviarňou nikto závidieť nebude. Pred obchodom s nábytkom áno. A to ešte nevideli tabuľku s nákladmi.',
          'Toto je e-Rifter Allure z júna 2025. Elektromobil so 136 koňmi a 52 kWh batériou je bohužiaľ často prehliadanou voľbou, pritom ide o mimoriadne univerzálne auto, ktoré poteší podnikateľov i rodiny.'],
    telo=[
        ('text', 'Prvý dojem', [
            'Posuvné dvere sú vynález, ktorý oceníte prvýkrát na tesnom parkovisku. Deti ich môžu otvoriť, ako chcú, a susedovo auto to prežije. Kufor má 775 litrov a po sklopení sedadiel 3 000. V Bratislave by to makléri klasifikovali ako garsónku.',
            'Po kabíne je rozhádzaných asi 180 litrov priehradiek, poličiek a schránok. O dva týždne neviete, kde máte okuliare, možno ani čivavu.'],
         ('13', 'Kufor Peugeotu e-Rifter so sklopenými sedadlami'), 'fl'),
        ('veta', 'A moja obľúbená drobnosť: tento elektromobil štartujete <b>kľúčikom.</b>', ('10', 'Kľúčik v zapaľovaní Peugeotu e-Rifter'),
         'Obyčajným, v zapaľovaní. V elektrickom aute z roku 2025 mi to vyčarilo úsmev. Má to svoju logiku, keďže rovnaký model je dostupný aj v spaľovacích verziách.'),
        ('text', 'Za volantom', [
            'Volant je „pežoťácky“ malý, riadenie ľahké a na to, aká je to skriňa, sa v meste otáča veľmi ochotne. Sedíte vysoko, cez obrovské okno vidíte všetko. Elektromotor ťahá hneď a potichu.',
            'Má tri režimy a v každom iný výkon. V úspornom okolo 80 koní, plných 136 dostanete až v najsilnejšom. Na bežný deň stačí ten stredný. Ak prechádzate zo spaľováku, aj bežný režim sa vám bude zdať ako výkonný športiak. Elektrické kone sa pocitovo počítajú trochu inak.',
            'V zákrutách sa auto nakláňa. Dá sa to brať ako chyba, alebo ako rada. Mne po dvoch dňoch došlo, že s ním jazdím slušnejšie, za čo mi manželka poďakovala.'],
         ('09', 'Volant a palubná doska Peugeotu e-Rifter'), ''),
        ('text', 'Koľko naozaj prejde', [
            'Výrobca sľubuje 320 km. V meste a v miernom počasí to nie je rozprávka, na diaľnici áno. Databáza EV Database odhaduje takéto dojazdy:',
            [['', 'Mierne počasie', 'Mráz −10 °C'], ['Mesto', '345 km', '240 km'], ['Diaľnica (110 km/h)', '200 km', '160 km'], ['Kombinovane', '260 km', '195 km']],
            'Na rýchlonabíjačke sa z 10 na 80 % dostane asi za pol hodiny, k dispozícii je 100 kW DC nabíjanie. Doma či v práci na wallboxe rýchlosť riešiť nemusíte. Batéria je typu LFP, môžete ju pokojne nabíjať doplna, dokonca sa to odporúča.'],
         ('17', 'Nabíjacia zásuvka Peugeotu e-Rifter'), 'fl'),
        ('bodyfoto', 'Drobnosti, ktoré mu odpustíte', [
            ('Vietor na diaľnici', 'Tvar škatule má svoju cenu, hlučnosť aj spotreba pri 130 rastú. Ak jazdíte okolo 110 km/h, výrazne vás to neobmedzí.'),
            ('Tvrdé plasty', 'Na pohladenie nie sú. Na utretie po deťoch áno.'),
            ('Piate dvere sú obrovské', 'Pri stene si nechajte miesto.'),
            ('Prívesu sa veľmi nepoteší', 'Utiahne 750 kg.'),
            ('Malý volant nízko pred vami', 'Niekomu môže zakrývať prístroje, treba si naň chvíľu zvykať. Všetky ostatné volanty vám potom budú pripomínať autobus.')],
         ('14', 'Otvorené piate dvere Peugeotu e-Rifter'), ''),
    ],
    zaver=dict(nadpis='Náš e-Rifter', foto=('01', 'Peugeot e-Rifter Allure z ponuky Studio09'),
               text=['Po servisnej prehliadke v autorizovanom servise (prehliadky sú inak veľmi lacné). Batériu sme nechali zmerať, certifikát AVILOO hovorí 98,3 %. Na samotnú batériu dáva výrobca záruku 8 rokov alebo 160 000 km. Stojí 26 900 € s DPH, bez DPH 21 870 €, s možnosťou odpočtu. Stále je v platnej továrenskej záruke (do 6/2027).'],
               verdikt='Kupujte ho, ak máte deti, psa, živnosť alebo všetko naraz a jazdíte do 100 až 250 kilometrov denne (čo nie je málo). Nekupujte ho, ak každý týždeň brázdite diaľnicu do Košíc. V tom prípade máme pre vás v ponuke niečo iné.'),
    otazky=[('Koľko prejde e-Rifter v zime?', 'Pri mínus desiatich rátajte s asi 240 km v meste.'),
            ('Je e-Rifter to isté ako ë-Berlingo alebo Combo-e?', 'Technicky sú to súrodenci. Líšia sa vzhľadom, výbavou a cenou, batériu a motor majú rovnaké.'),
            ('Hodí sa pre živnostníka?', 'Áno. Cez deň vozí náradie, poobede deti. Pri kúpe na firmu si navyše viete uplatniť odpočet DPH. V akej výške, to závisí od používania.')],
    clanky=[('kolko-stoji-jazda-na-elektrinu', 'Koľko stojí jazda na elektrinu'), ('odpocet-dph-pri-kupe-auta', 'Odpočet DPH pri kúpe auta')],
    fotky=['01', '03', '07', '09', '10', '13', '14', '17'],
)

V220D = dict(
    adresa='mercedes-v220d', slug='mercedes-v220d', dalsi='peugeot-e-rifter', auto='Mercedes V 220 d', kod='', celynazov='Mercedes-Benz V 220 d (W447)',
    smer='vlavo', podtitul='chata pre siedmich', mesiac='november 2026', zverejnene='2026-12-23', upravene='2026-12-23',
    titulok='Mercedes V 220 d (W447): skúsenosti, spotreba a test',
    popis='Skúsenosti so sedemmiestnym Mercedesom V 220 d: skutočná spotreba, ako jazdí, koľko miesta má pre rodinu a či sa báť nájazdu 179 000 km.',
    hlavna=('02', 'Mercedes V 220 d Edition lang v sivej metalíze'), karta='01',
    uvod=['Sú rodiny, ktoré sa do auta zmestia. A potom sú rodiny, ktoré berú aj babku, psa a tri bicykle. Pre tie druhé vymyslel Mercedes „véčko“.',
          'Toto je dlhá, sedemmiestna V 220 d Edition zo septembra 2020, po modernizácii, so 163 koňmi a deväťstupňovým automatom. Pri nej vás začne baviť vozenie vzduchu.'],
    telo=[
        ('text', 'Prvý dojem', [
            'Zvonka auto, ktoré nebudí pozornosť. Potom odsuniete bočné dvere a zistíte, že ste si kúpili menší byt na kolesách. Sedadlá stoja v koľajniciach, dajú sa posúvať aj vybrať. Medzi nimi sa vyklopí stolík, na ktorom rozložíte karty aj večeru.',
            'Vzadu majú cestujúci vlastné ovládanie klímy na strope. Tým sa skončila najstaršia rodinná hádka na svete.',
            'A vpredu? Sedíte ako kapitán a pozeráte sa ostatným na strechu. Displej, navigácia, CarPlay, všetko ako v osobnom Mercedese.'],
         ('16', 'Sedadlá v koľajniciach v Mercedese V 220 d'), 'fl'),
        ('veta', 'Čakal som dodávku, dostal som <b>prerastený osobák.</b>', ('04', 'Mercedes V 220 d zozadu')),
        ('text', 'Za volantom', [
            'Véčko sa vedie ľahko, automat radí bez vynucovania pozornosti a na diaľnici sa dá normálne rozprávať aj s tými vzadu.',
            '163 koní znie na taký dom skromne, 380 Nm krútiaceho momentu je už slušná hodnota. Pretekať nebudete, no predbehnúť kamión zvládnete bez tlačenia očami.',
            'Prekvapila ma obratnosť. Auto má vyše päť metrov a pritom sa otočí na necelých dvanástich. Na bežnom sídlisku som necúval častejšie než s dlhším kombíkom.'],
         ('12', 'Palubná doska Mercedesu V 220 d'), ''),
        ('bodyfoto', 'Drobnosti, ktoré mu odpustíte', [
            ('Sedadlá sú ťažké', 'Jedno samostatné má 37 kíl. Vybrať sa dajú, ale nie je to aktivita na každé ráno.'),
            ('Občas niečo zavrzne', 'Veľké dvere, dlhý rázvor a veľa koľajníc urobia svoje.'),
            ('Garáž si odmerajte vopred', 'Dĺžka je 5,14 metra. Po zaparkovaní a zavretí brány sa nedostanem k vínu. Smutné.'),
            ('Športové rezanie zákrut nie', 'Je vysoké a dáva to najavo.')],
         ('19', 'Batožinový priestor Mercedesu V 220 d za tretím radom sedadiel'), 'fl'),
        ('text', '179 000 km: veľa, alebo málo?', [
            'Pri benzínovom mestskom aute by som váhal. Tu nie. Rovnaký rad motorov, vnútri Mercedesu označený OM 654, majú aj taxíky. Nemecký magazín auto motor und sport písal o E-čku s týmto motorom, ktoré najazdilo 820 000 km. Internetom kolovali aj príbehy od firmy z východu Slovenska, ktorej véčka už majú na displeji 2 milióny kilometrov a na vrakovisko sa nechystajú.',
            'Pri každom véčku z rokov 2019 až 2021 si dajte podľa VIN overiť zvolávacie akcie. Týkali sa chladenia, palivového vedenia, kabeláže a pri malej časti áut aj motora.'],
         ('21', 'Prístrojovka Mercedesu V 220 d'), ''),
    ],
    zaver=dict(nadpis='Naše véčko', foto=('10', 'Mercedes V 220 d Edition lang z ponuky Studio09'),
               text=['Nehavarované, dva kľúče, servisná história, nebolo využívané ako taxi. K tomu odnímateľné ťažné, adaptívny tempomat a cúvacia kamera. Stojí 33 900 €. Bez zmeškaných zvolávačiek. Drobné stopy používania na ňom nájdete, na svoj nájazd je však mimoriadne zachovalé. V tomto prípade nie je možný odpočet DPH, keďže je od súkromnej osoby. Kompenzujeme to však výnimočnou cenou, ktorá sa na slovenskom trhu blíži sumám po odpočte.'],
               verdikt='Kupujte ho, ak vás je viac ako päť, vozíte klientov alebo beriete na dovolenku aj to, čo tam nikdy nepoužijete. Nekupujte ho, ak jazdíte väčšinou sami. Bude vám v ňom smutno.'),
    otazky=[('Koľko spotrebuje Mercedes V 220 d?', 'Rátajte s ôsmimi litrami. Silnejšiemu V 300 d nameral ADAC 8,2 litra v priemere, 7 mimo mesta a 10 na diaľnici. Moja priemerka sa pohybovala okolo 7,4 litra. Cestou z Hamburgu som sa pokojným tempom (na diaľnici okolo 125 km/h) dostal pod 7 litrov.'),
            ('Zmestí sa sedem ľudí aj s batožinou?', 'Áno, a v tom je čaro véčka. Aj za tretím radom zostáva kufor s objemom okolo 1 000 litrov.'),
            ('Stačí 163 koní?', 'Na rodinu a diaľnicu áno. Ak pravidelne ťaháte ťažký príves alebo jazdíte plne naložení cez hory, porozmýšľajte nad silnejšou verziou. Za tú si však priplatíte.')],
    clanky=[('kupa-auta-od-predajcu-alebo-sukromnej-osoby', 'Auto zo zahraničia: od predajcu, alebo od súkromníka?'), ('leasing-dovezeneho-auta', 'Leasing dovezeného auta')],
    fotky=['01', '02', '04', '10', '12', '16', '19', '21'],
)

# Poradie: prvé dva sú na titulke veľké a v Poradni, ostatné na titulke v riadkoch. MINI naschvál posledné (Lubo 23. 12.: už má záujemcov).
TESTY = [V220D, RIFTER, E220D, MINI]
