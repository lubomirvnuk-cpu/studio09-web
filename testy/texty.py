"""Texty testov áut. Schvaľuje Lubo (dokument „Testy áut“). Najnovší test je prvý v zozname.
karta = číslo fotky do prehľadov, smer = kam sa auto na nej pozerá (vlavo/vpravo) – podľa toho sa skosí hrana, aby neodrezala predok.
pas = fotka do pásika na titulke (auto otočené doľava), jej zmenšenina je m.jpg v zložke testu."""

E220D = dict(
    adresa='mercedes-e220d', pas='01', pas_styl=' style="object-position:50% 40%"', slug='mercedes-e220d', dalsi='mercedes-c300e', auto='Mercedes E 220 d', kod='W214', celynazov='Mercedes-Benz E 220 d (W214)',
    smer='vpravo', podtitul='auto, v ktorom sa prestanete ponáhľať', mesiac='október 2026', zverejnene='2026-12-23', upravene='2026-12-23',
    titulok='Mercedes E 220 d (W214): skúsenosti, spotreba a test',
    popis='Skúsenosti s Mercedesom E 220 d W214: skutočná spotreba na diaľnici aj v kombinovanej jazde, čo mu vyčítam a čo skontrolovať pri kúpe jazdeného.',
    hlavna=('01', 'Mercedes E 220 d W214 v čiernej metalíze, pohľad spredu'), karta='02',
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
    adresa='mini-cooper', pas='03', slug='mini-cooper', dalsi='mercedes-e220d', auto='MINI Cooper Blackfriars', kod='', celynazov='MINI Cooper Blackfriars (F56)',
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
    adresa='peugeot-e-rifter', pas='01', slug='peugeot-e-rifter', dalsi='mercedes-v220d', auto='Peugeot e-Rifter', kod='', celynazov='Peugeot e-Rifter 50 kWh',
    smer='vlavo', podtitul='krabica, ktorá šetrí peniaze', mesiac='september 2026', zverejnene='2026-12-23', upravene='2026-12-23',
    titulok='Peugeot e-Rifter: skúsenosti, skutočný dojazd a test',
    popis='Skúsenosti s Peugeotom e-Rifter: skutočný dojazd v meste, na diaľnici aj v mraze, nabíjanie, čo mu odpustíte a komu sa hodí.',
    hlavna=('07', 'Peugeot e-Rifter Allure s otvorenými posuvnými dverami'), karta='01',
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
    adresa='mercedes-v220d', pas='01', slug='mercedes-v220d', dalsi='peugeot-e-rifter', auto='Mercedes V 220 d', kod='', celynazov='Mercedes-Benz V 220 d (W447)',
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

C300E = dict(
    adresa='mercedes-c300e', pas='02', slug='mercedes-c300e', dalsi='mercedes-e220d', auto='Mercedes C 300 e', kod='', celynazov='Mercedes-Benz C 300 e T (S206)',
    smer='vpravo', podtitul='v utorok elektromobil, v piatok kombi k moru', mesiac='september 2026', zverejnene='2026-12-23', upravene='2026-12-23',
    titulok='Mercedes C 300 e, plug-in hybrid: skúsenosti, dojazd a test',
    popis='Skúsenosti s plug-in hybridom Mercedes C 300 e: koľko naozaj prejde na elektrinu, spotreba s vybitou batériou a na čo sa pozrieť pri jazdenom.',
    hlavna=('01', 'Mercedes C 300 e kombi v čiernej metalíze'), karta='01',
    uvodfoto=('09', 'Husi za kufrom Mercedesu C 300 e pri jazere'),
    uvod=['Keď som toto auto fotil, prišli si ho obzrieť husi. Postavili sa za kufor, chvíľu súhlasne kývali hlavami a odišli. Zvyknú to pri ňom robiť aj ľudia.',
          'Toto je C 300 e kombi z roku 2023. 313 koní a batéria, na ktorú prejde niekoľko dní bez kvapky benzínu.'],
    telo=[
        ('text', 'Prvý dojem', [
            'Zvonka slušná čierna, vnútri svetlá koža. Je to ako sako s peknou podšívkou. Uprostred veľký displej, nad hlavou panoráma, večer jemné svetlo po celej kabíne.',
            'Svetlá koža má jednu výhodu: každé ráno máte pocit, že ste si priplatili. A nevýhody? Neviem, kde vznikol toľko omieľaný názor, že na bledohnedej vidno špinu a na čiernej nie. Podľa mňa je to skôr naopak.'],
         ('11', 'Svetlý kožený interiér Mercedesu C 300 e'), 'fl'),
        ('veta', 'Ráno vyrazíte a <b>nepočujete nič.</b>', ('08', 'Mercedes C 300 e kombi pri jazere'),
         'Motor spí, auto kĺže a prvých pár dní sa pozeráte na otáčkomer, či ste naozaj naštartovali.'),
        ('text', 'Za volantom', [
            'Na elektrinu ide aj po okreske a po obchvate, zvládne ňou aj 140 km/h po diaľnici.',
            'Potom stúpite na plyn a prebudí sa aj benzín. Prechod takmer necítiť, len sa zrazu pohnete rýchlejšie, než ste mali v pláne. Na stovke ste za 6,2 sekundy. 313 koní v nenápadnom komfortnom kombíku. V zapnutom športovom režime dokonca aj s prekvapivo pekným zvukovým prejavom.'],
         ('12', 'Volant a prístrojovka Mercedesu C 300 e'), ''),
        ('text', 'Koľko naozaj prejde na elektrinu', [
            'Papierovo 107 km. ADAC s rovnakou verziou nameral 84 km, v meste a v miernom počasí sa dá dostať na 90 až 100. Na bežnú cestu do práce a späť to stačí. Ak máte možnosť, doma ho zapojte každý večer a fungujete ako s elektromobilom, bez obmedzení.',
            'Najčastejšia otázka je, čo keď sa batéria minie. Nič. Ide ďalej ako bežný hybrid.'],
         ('20', 'Displej Mercedesu C 300 e po nabití: 100 %, dojazd na elektrinu 112 km'), 'fl'),
        ('bodyfoto', 'Drobnosti, ktoré mu odpustíte', [
            ('Kufor', 'Batéria si vzala kus miesta. Výrobca udáva pod roletou 360 litrov.'),
            ('Váha', 'Vyše dve tony cítiť pri prudkom brzdení, pri jazde nie.'),
            ('Bez rýchlonabíjania', 'Toto auto ho nemá, nabíja sa doma alebo v práci. V máloktorom prípade nám dáva rýchlonabíjanie v plug-ine zmysel, ale proti gustu...'),
            ('Chce disciplínu', 'Kto nenabíja, vozí batériu ako batožinu.'),
            ('Jazdný prejav plug-inu', 'Prevodovku kvôli charakteru celého systému cítite aj v čisto elektrickom režime. Chce to zvyk, ak nejakou náhodou prechádzate z čisto elektrického auta.')],
         ('19', 'Zadné svetlo a označenie C 300 e'), ''),
        ('body', 'Na čo sa pozrieť pri jazdenom plug-in hybride', '', [
            ('Zvolávacie akcie', 'Podľa VIN ich overí každý servis Mercedes-Benz.'),
            ('Servisná história', 'Benzínový motor potrebuje olej, aj keď jazdíte najmä na elektrinu.'),
            ('Upozornenia na palubnom počítači', 'Ak vidíte akékoľvek varovania o hybridnom systéme, ruky preč.')], ''),
    ],
    zaver=dict(nadpis='Naše céčko', foto=('02', 'Mercedes C 300 e T Avantgarde z ponuky Studio09'),
               text=['Kompletná servisná história, posledná prehliadka v septembri 2026. K tomu 360° kamera, vyhrievané predné sedadlá, elektrický kufor, otvárateľná panoráma či bezkľúčový štart. Stojí 35 790 € s DPH, bez DPH 29 098 €, s možnosťou odpočtu.'],
               verdikt='Kupujte ho, ak máte kde nabíjať a cez týždeň jazdíte do sto kilometrov denne. Nekupujte ho, ak zásuvku nemáte ani doma, ani v práci. Bola by ho škoda.'),
    otazky=[('Koľko prejde Mercedes C 300 e na elektrinu?', 'Výrobca udáva pri našom aute 107 km. V bežnej prevádzke rátajte s 80 až 100, v zime a na diaľnici je to menej.'),
            ('Aká je spotreba s vybitou batériou?', 'Podľa testu ADAC okolo 7,4 litra na 100 km. My sme sa v lete dostali omnoho nižšie, v zime však spotreba rastie.'),
            ('Má C 300 e rýchlonabíjanie?', 'Bolo to za príplatok. Toto konkrétne auto ho nemá. Z praxe ho v takomto aute považujeme za zbytočné.')],
    clanky=[('plug-in-hybrid', 'Plug-in hybrid: čo to je a aké má výhody'), ('wallbox-doma', 'Wallbox doma')],
    fotky=['01', '02', '08', '09', '11', '12', '19'],   # 20.jpg je výrez displeja z poradna/plug-in-hybrid/nabijanie.jpg
)

TOUAREG = dict(
    adresa='vw-touareg', pas='01', slug='vw-touareg', dalsi='mercedes-v220d', auto='VW Touareg 3.0 TDI', kod='', celynazov='Volkswagen Touareg 3.0 TDI 4Motion (2013)',
    smer='vpravo', podtitul='s pohodlím a rešpektom', mesiac='november 2026', zverejnene='2026-12-23', upravene='2026-12-23',
    titulok='VW Touareg 3.0 TDI (2013): skúsenosti, spotreba a test',
    popis='Skúsenosti s jazdeným VW Touareg 3.0 TDI V6: ako jazdí, koľko spotrebuje, čo utiahne, čo pri ňom strážiť a či je 245 000 km veľa.',
    hlavna=('03', 'VW Touareg 3.0 TDI 4Motion v tmavomodrej metalíze'), karta='03',
    uvod=['Do garáže sa nám trochu prekvapivo dostal Touareg z mája 2013. Trojlitrový šesťvalec s 245 koňmi, osemstupňový automat, stály pohon všetkých kolies.',
          'Väčšinou idem po elektromobiloch a hybridoch, no tento kúsok bol tak zachovalý, že som neodolal.'],
    telo=[
        ('text', 'Prvý dojem', [
            'Tmavomodrá metalíza, žiadne krikľavé chrómy. Zaparkuje pred reštauráciou aj pred lesom a nikde nevyzerá zle.',
            'Po nastúpení udrie do očí drevený volant. Naozaj drevený. V dobe, keď sú volanty plné dotykových plôšok, som sa ho chytil a nechcel pustiť. Drevený vzor je aj na stredovej konzole, sedadlá sú látkové a na každú vec je tu normálne tlačidlo. Po týždni v moderných autách je to dovolenka. Až som nepokojný z toho, ako dobre sa v ňom cítim.'],
         ('08', 'Drevený volant VW Touareg'), 'fl'),
        ('veta', '<b>Šesťvalec.</b> Tým by sa dalo skončiť.', ('17', 'Motor V6 TDI vo VW Touareg')),
        ('text', 'Za volantom', [
            'Naftový motor s 550 Nm nekričí a nenaháňa sa, jednoducho odtlačí dve tony, ako keď posuniete stoličku. Na stovke je za necelých osem sekúnd. V kabíne je pri tom ticho, za aké by sa nehanbili ani novšie autá, počuť iba luxusné pobrumkávanie spod kapoty.',
            'Napadajú mi samé klišé – podvozok žehlí, sedadlá sú ako kreslá a vy zistíte, že sa nemáte kam ponáhľať. Ak áno, stlačte plynový pedál a dostanete jednu po temene.'],
         ('06', 'Interiér VW Touareg s látkovými sedadlami'), ''),
        ('text', '', [
            'A keď treba ťahať? Utiahne tri a pol tony. Ťažné sa tu nevyberá z kufra a nemontuje na kolenách. Stlačíte tlačidlo vzadu v kufri a vysunie sa samo.'],
         ('15', 'Tlačidlo na vysunutie ťažného zariadenia v kufri VW Touareg'), 'fl'),
        ('bodyfoto', 'Drobnosti, ktoré mu odpustíte', [
            ('V meste je ho veľa', 'Je široký a dozadu toho príliš nevidno. Parkovacie senzory nie sú ozdoba. A spotreba? Ešteže nafta trochu zlacnela.'),
            ('Technika je z roku 2013', 'CarPlay tu nehľadajte. Len rádio a tlačidlá, ktoré sa dajú fyzicky stláčať.'),
            ('Prevádzka nie je ako pri Fabii', 'Veľké auto, veľké brzdy, veľké pneumatiky, veľké zrenice pri tankovaní.')],
         ('16', 'Parkovacie senzory na displeji VW Touareg'), ''),
        ('body', 'Čo pri týchto autách strážiť',
         'Touareg patrí v štatistikách porúch medzi lepší priemer a na technických kontrolách dopadá veľmi dobre. Pri kúpe by som sa však pozrel na tri veci:', [
            ('Olej', 'Najčastejšia a najdrahšia výčitka. Na zdvihák a pozrieť, či je motor aj prevodovka suchá.'),
            ('Rozvody', 'Pri studenom štarte počúvajte. Hrkanie od motora je drahý zvuk.'),
            ('Vzduchové pruženie, ak ho auto má', 'Pohodlné, ale kompresory odchádzajú. Naše auto má obyčajné pružiny, o jednu veľkú starosť menej.')], ''),
    ],
    zaver=dict(nadpis='Náš Touareg', foto=('01', 'VW Touareg 3.0 TDI 4Motion z ponuky Studio09'),
               text=['Originálny lak, vyplnená servisná knižka, nová STK aj EK bez chýb. Dva kľúče, letná aj zimná sada na diskoch, ťažné zariadenie. Stojí 10 790 €. V januári sa chystáme na servisnú prehliadku, nový majiteľ to bude mať bez starostí.'],
               verdikt='Kupujte ho, ak ťaháte príves, jazdíte na chatu alebo chcete veľké pohodlné auto za cenu ojazdenej Fabie. Nekupujte ho, ak ste zvyknutí dávať Ferimu „padíka“ za výmenu oleja a nič viac.'),
    otazky=[('Koľko utiahne Touareg 3.0 TDI?', 'Brzdený príves do 3 500 kg. Pozor na vodičák, na ťažký príves nestačí skupina B.'),
            ('Je 245 000 km veľa?', 'Na malý benzín áno. Na trojlitrový diesel s vyplnenou servisnou knižkou je to stredný vek.'),
            ('Koľko spotrebuje?', 'Počítajte v priemere s 8 a viac litrami nafty na 100 kilometrov pri slušnej jazde. Nie je to málo, no sadnite si, prejdite pár kilometrov a pochopíte.')],
    clanky=[('kupa-auta-od-predajcu-alebo-sukromnej-osoby', 'Auto zo zahraničia: od predajcu, alebo od súkromníka?'), ('leasing-dovezeneho-auta', 'Leasing dovezeného auta')],
    fotky=['01', '02', '03', '06', '08', '15', '16', '17'],
)

I4M50 = dict(
    adresa='bmw-i4-m50', pas='11', slug='', dalsi='peugeot-e-rifter', auto='BMW <span class="ml">i4</span> M50', kod='', celynazov='BMW i4 M50 Gran Coupé (G26)',
    smer='vlavo', podtitul='slušné auto s neslušným výkonom', mesiac='september 2026', zverejnene='2026-12-23', upravene='2026-12-23',
    titulok='BMW i4 M50: skúsenosti, skutočný dojazd a test',
    popis='Skúsenosti s BMW i4 M50: skutočná spotreba a dojazd v lete aj v mraze, ako jazdí na každý deň, čo mu odpustíte a na čo sa pozrieť pri kúpe jazdeného.',
    hlavna=('01', 'BMW i4 M50 v modrej metalíze'), karta='11',
    uvod=['Nenápadné kupé vám zmizne z dohľadu tak rýchlo, ako zmizlo z našej ponuky.',
          'Toto je BMW i4 M50 z augusta 2023, s pohonom všetkých kolies a 544 koňmi. Na stovke je za 3,9 sekundy. Má pritom päť dverí, poriadny kufor a miesto pre rodinu, takže si ho doma ľahko obhájite.'],
    telo=[
        ('text', 'Prvý dojem', [
            'Auto nevyzerá ako elektromobil a nijako na to neupozorňuje. Sedíte nízko, volant máte presne tam, kde ho chcete, a okolo vás je dobré, poctivé BMW. Koža, tlačidlá na volante, otočný ovládač medzi sedadlami.',
            'Zakrivený displej pôsobí moderne aj po troch rokoch. CarPlay na ňom beží cez celú šírku a mapa je konečne taká veľká, že ju vidí aj spolujazdec.',
            'Príjemne prekvapí kufor. Otvára sa aj so zadným oknom, má 470 litrov a po sklopení sedadiel 1 290. Do športového auta tak naložíte aj bicykel, kočík či menšiu skriňu.'],
         ('07', 'Palubná doska BMW i4 M50 so zakriveným displejom'), 'fl'),
        ('veta', 'S <span class="nl">i4</span> jazdíte bez zaváhania, bez hluku a <b>bez preraďovania.</b>', ('03', 'BMW i4 M50 zozadu')),
        ('text', 'Za volantom', [
            'V režime Sport Boost má na chvíľu k dispozícii celých 544 koní a 795 Nm. Spolujazdcovi to povedzte vopred, najmä ak má kávu alebo slabšie srdce. Bez srandy, s elektrickým M-kom som ako spolujazdec zažil „šupu“ do krku, nie je to nič príjemné.',
            'Viac ma však prekvapilo, ako pokojne vie toto BMW jazdiť. V režime Comfort je to tiché a kultivované auto na každý deň. Vzadu má vzduchové pruženie, tlmiče sa prispôsobujú ceste a bratislavské výtlky prejde zrelšie, než by ste od auta s červenými strmeňmi čakali.',
            'Váži takmer 2,3 tony a v zákrutách to tají veľmi dobre. Na mokrej ceste s tým ale treba počítať.',
            'K jazde si môžete pustiť aj zvuk, ktorý pre BMW zložil Hans Zimmer. M-kové vrčanie je najvýraznejšie v športovom režime a vôbec nelezie na nervy. Asi prvé auto, v ktorom som túto funkciu nechal zapnutú.'],
         ('09', 'Režim Sport Boost na displeji BMW i4 M50'), ''),
        ('text', 'Koľko naozaj prejde', [
            'Výrobca uvádza až 521 kilometrov. Nám aplikácia BMW za pár dní jazdenia ukázala priemer 19,8 kWh na 100 km, na 658 najazdených kilometroch. To vychádza asi na 380 km na jedno nabitie, pri normálnej jazde s občasným tikom v pravej nohe. Je to taká príjemná diagnóza.',
            'Databáza EV Database odhaduje takéto dojazdy:',
            [['', 'Mierne počasie', 'Mráz −10 °C'], ['Mesto', '635 km', '430 km'], ['Diaľnica (110 km/h)', '420 km', '325 km'], ['Kombinovane', '515 km', '375 km']],
            'Pri vyšších rýchlostiach ide spotreba hore rýchlo. Majiteľ z Nórska hlási pri teplotách okolo nuly a priemere 140 km/h asi 25 kWh na 100 km, pri 160 už 30.',
            'Na rýchlonabíjačke si auto vypýta až 205 kW a z 10 na 80 % je približne za 35 minút. Doma na 11 kW wallboxe ho nabijete za noc.'],
         ('10', 'Označenie M50 na zadnej časti BMW i4'), 'fl vysoka'),
        ('bodyfoto', 'Drobnosti, ktoré mu odpustíte', [
            ('Chuť na pneumatiky', '544 koní a 2,3 tony musí niekto preniesť na cestu. Jeden majiteľ na anglickom fóre menil celú sadu po 13-tisíc kilometroch, iný má aj po 29-tisíc stále pôvodné. Rozdiel medzi týmito vodičmi asi tušíte.'),
            ('Vzadu je tesnejšie', 'Strecha klesá, podlaha je kvôli batérii vyššie a uprostred prekáža tunel, ktorý zostal po spaľovacích súrodencoch. Deti nenamietajú, vysoký kamoš áno.'),
            ('Klíma je v displeji', 'Teplotu máte stále na očiach, na otočné koliesko však budete s láskou spomínať.'),
            ('Pod kapotou kufor nie je', 'Káble sa vozia vzadu pod podlahou.'),
            ('Dojazd na diaľnici', 'Na dlhej ceste zastavíte skôr než susedia v aerodynamickejšej Tesle. Vy sa však budete viac usmievať.')],
         ('05', 'Koleso BMW i4 M50 s červeným brzdovým strmeňom'), ''),
        ('body', 'Na čo sa pozrieť pri kúpe', 'Všeobecne pri každom i4 M50:', [
            ('Zvolávacie akcie podľa VIN', 'V rokoch 2023 až 2025 ich bolo viac: moduly batérie, nabíjacia jednotka (najmä autá vyrobené v lete 2022) a softvér pohonu. Oprava je zadarmo, ale pýtajte potvrdenie, že prebehla.'),
            ('Certifikát batérie', 'Nezávislé meranie trvá pár minút. Na batériu dáva BMW záruku 8 rokov alebo 160 000 km.'),
            ('Nabíjanie doma aj na rýchlonabíjačke', 'Vyskúšajte oboje. Keď odchádza nabíjacia jednotka, auto sa prestane nabíjať z wallboxu, kým rýchlonabíjačka môže ešte fungovať.'),
            ('Dvierka nabíjania', 'Otvorte a zavrite ich niekoľkokrát. Zaseknutý zámok patrí medzi najčastejšie sťažnosti majiteľov.'),
            ('Pneumatiky a disky', 'Vpredu a vzadu je iný rozmer, takže sa nedajú prehodiť medzi nápravami. Pozrite dezén aj na vnútornej strane a porovnajte rozmer s údajmi v technickom preukaze.'),
            ('Predná náprava', 'Na nerovnostiach počúvajte, či neklope. Majitelia spomínajú horné uloženie tlmičov.'),
            ('Či naozaj potrebujete M50', 'Slabšia verzia eDrive40 má rovnakú batériu a prejde s ňou ďalej.'),
            ('Či nepotrebujete M60', 'BMW vyrobilo ešte výkonnejší variant. Je to poriadna zverina.')], ''),
    ],
    zaver=dict(nadpis='Naše <span class="ml">i4</span>', foto=('02', 'BMW i4 M50, ktoré predalo Studio09'),
               text=['Prišlo z Nemecka po jednom majiteľovi, so 47 751 km, kompletným servisom v BMW a dvoma sadami kolies. Batériu mu zmerali testom AVILOO: 94,8 % po troch rokoch. Inzerát nevydržal ani celý deň, kým sa začali zbiehať záujemcovia. Novému majiteľovi sme pomohli aj s inštaláciou wallboxu.'],
               verdikt='Kupujte ho, ak chcete jedno auto na všetko a občas si potrebujete pripomenúť, prečo vás autá bavia. Nekupujte ho, ak vás zaujíma hlavne dojazd. V tom prípade berte eDrive40 a ušetrite aj na pneumatikách.'),
    otazky=[('Akú má BMW i4 M50 reálnu spotrebu?', 'My sme jazdili s priemerom 19,8 kWh na 100 km. Pri pokojnej jazde sa dá dostať k 17, na rýchlej diaľnici v zime počítajte s 25 a viac.'),
            ('Koľko prejde BMW i4 M50 v zime?', 'Pri mínus desiatich približne 325 km na diaľnici rýchlosťou 110 km/h a 430 km v meste.'),
            ('Ako rýchlo sa nabíja?', 'Najviac 205 kW na rýchlonabíjačke, z 10 na 80 % asi 35 minút. Doma zvládne 11 kW.'),
            ('M50, alebo eDrive40?', 'eDrive40 má 340 koní, pohon zadných kolies a väčší dojazd. M50 má pohon všetkých kolies a výkon, ktorý vôbec nepotrebujete. No presne preto si ho ľudia kupujú.')],
    clanky=[('wallbox-doma', 'Wallbox doma'), ('auto-na-objednavku', 'Auto na objednávku')],
    fotky=['01', '02', '03', '05', '07', '09', '10', '11'],
)

GLE350DE = dict(
    adresa='mercedes-gle-350de', pas='01', slug='', dalsi='mercedes-c300e', auto='Mercedes GLE 350 de', kod='', celynazov='Mercedes-Benz GLE 350 de 4MATIC (V167)',
    smer='vlavo', podtitul='medveď do zástrčky', mesiac='júl 2026', zverejnene='2026-12-23', upravene='2026-12-23',
    titulok='Mercedes GLE 350 de: skúsenosti, spotreba a test',
    popis='Skúsenosti s Mercedesom GLE 350 de: koľko prejde na elektrinu v lete a v zime, koľko nafty si pýta po vybití batérie a na čo sa pozrieť pri kúpe.',
    hlavna=('01', 'Mercedes GLE 350 de v čiernej metalíze na strnisku pri západe slnka'), karta='08',
    uvod=['<span class="rp"><i>Rodina:</i> Hmm… Nafta alebo elektrina?</span><span class="rp"><i>GLE 350 de:</i> Áno.</span>',
          'Toto je Mercedes GLE 350 de 4MATIC zo septembra 2022. Dvojlitrový diesel, elektromotor, spolu 320 koní a batéria s kapacitou 31,2 kWh, akú by mu závideli aj niektoré malé elektromobily.'],
    telo=[
        ('text', 'Prvý dojem', [
            'Nastúpite a hneď viete, kam išli peniaze. Dva veľké displeje, hliník, kľučky a madlá, za ktoré sa dá naozaj chytiť. Sedíte vysoko, vidíte ďaleko a kapota pred vami vás presvedčí, že prednosť máte vy. Nemusí to byť pravda.',
            'Vzadu je miesta presne na to, aby vám deti nekopali do sedačiek. V tomto aute sa aj zadné sedadlá nastavovali elektricky, každé zvlášť. Mimoriadne praktická vec.',
            'Kufor má 490 litrov, o 140 menej než bežné naftové GLE, keďže pod podlahou je batéria. Na rodinnú dovolenku vo štvorici už treba trochu skúseností z Tetrisu či ukladania riadu do umývačky.'],
         ('04', 'Interiér Mercedesu GLE 350 de s dvoma displejmi'), 'fl'),
        ('veta', 'Diesel do zásuvky robí málokto. Po pár týždňoch s ním <b>nechápem prečo.</b>', ('03', 'Mercedes GLE 350 de zozadu')),
        ('text', 'Za volantom', [
            'Plne nabité GLE ide na elektrinu až do 140 km/h. V meste je ticho, ťah prichádza okamžite a dve a pol tony sa rozbieha s ľahkosťou, ktorá k takejto postave vôbec nesedí.',
            'Keď je energie málo alebo šliapnete naplno, pridá sa diesel. Prechod je hladký, zvuk už menej. Pod veľkou záťažou počuť, že vpredu pracuje štvorvalec. Pri ustálenej jazde po diaľnici ho však prestanete vnímať a na stovku dobehne veľké SUV len za 6,8 sekundy.',
            'Navigácia si vie elektrinu rozdeliť na trasu a nechať ju na mesto, kde dáva najväčší zmysel. Stačí zadať cieľ a prestať jej do toho hovoriť.'],
         ('07', 'Volant a prístrojovka Mercedesu GLE 350 de'), ''),
        ('text', 'Koľko naozaj spotrebuje', [
            'Po nabití nám prístrojovka v júli ukazovala maximálne 98 km na elektrinu a k tomu asi 800 km na naftu. V teplom počasí som sa reálne na elektrinu dostal na 90 až 100 km, rakúsky magazín Alles Auto nameral 84.',
            'Bežný týždeň tak prejdete bez nafty, ak máte kde nabíjať. Keď sa batéria minie, diesel si na diaľnici vypýta 6 až 7 litrov. Na auto s hmotnosťou nad 2,5 tony je to úplná paráda, dvojliter od Mercedesu je v tomto frajer.',
            'V zime rátajte s citeľne menším dojazdom okolo 60 kilometrov.',
            'Z wallboxu sa nabije do plna približne za 4 hodiny (7,4 kW). Niektoré kusy majú aj rýchlonabíjanie do 60 kW, čo je pri plug-in hybride vzácnosť. Zvážte, či ho potrebujete.'],
         ('06', 'Nabíjacia zásuvka Mercedesu GLE 350 de'), 'fl'),
        ('bodyfoto', 'Drobnosti, ktoré mu odpustíte', [
            ('Zvuk pod plynom', 'Pri predbiehaní počuť štvorvalec. Ku GLE mi to úplne nepasuje, ale kompenzuje to spotreba.'),
            ('Šírka cez dva metre', 'V starších garážach zložte zrkadlá a zadržte dych.'),
            ('Dotykové plôšky na volante', 'Reagujú aj vtedy, keď ste nič nechceli. Zvyknete si.'),
            ('Menší kufor', 'Batéria si zobrala 140 litrov.'),
            ('Dve palivá, dvojaká starostlivosť', 'Diesel chce servis a AdBlue, batéria zásuvku. Kto nenabíja, vozí 31 kWh len tak na výlet.')],
         ('05', 'Kufor Mercedesu GLE 350 de'), ''),
        ('body', 'Na čo sa pozrieť pri kúpe', 'Všeobecne pri tomto modeli (GLE V167, roky 2020 až 2023):', [
            ('Zvolávacie akcie podľa VIN', 'Nemecký úrad ich pri tomto GLE eviduje takmer tridsať. Väčšina kusov bola na firmu a v servise ich spravili, overiť to však treba.'),
            ('Nabíjací kábel a zásuvka', 'Vyskúšajte nabíjanie priamo na mieste.'),
            ('Brzdy', 'Auto často brzdí elektromotorom, kotúče potom korodujú. Pozrite aj zadné.'),
            ('Podvozok', 'Klopanie na nerovnostiach a vôľa v riadení, taká hmotnosť sa niekde prejaví. Auto so vzduchovým podvozkom má stáť rovno aj po noci na parkovisku. Servis podvozku pri GLE nie je lacná záležitosť, na vzduchu sa viete dostať na cenu menšej jazdenky.'),
            ('Olej a chladiaca kvapalina', 'Najmä pri vyššom nájazde pozrite, či motor nikde nepresakuje.'),
            ('Vietor okolo predného skla', 'Na diaľnici počúvajte, či pri stĺpiku nehučí. Vyskytuje sa to často.'),
            ('Servisná knižka', 'Mercedes chce pri týchto autách servis každý rok, bez ohľadu na to, koľko z toho ste jazdili na elektrinu.')], ''),
    ],
    zaver=dict(nadpis='Naše GLE', foto=('02', 'Mercedes GLE 350 de, ktorý predalo Studio09'),
               text=['Prišlo z Nemecka po jednom majiteľovi, so 142 857 km, kompletnou servisnou históriou v Mercedese a bez náznaku nehody. TÜV ho videl v máji, v júli už malo na tachometri 147 500. Nedalo sa na ňom toľko nejazdiť… Nové zadné brzdy, veľká servisná prehliadka, dve sady kolies. V auguste odišlo k vysmiatemu novému majiteľovi.'],
               verdikt='Kupujte ho, ak máte kde nabíjať, cez týždeň jazdíte po okolí a párkrát do roka ťaháte rodinu alebo príves cez pol Európy. Utiahne 2 700 kg. Nekupujte ho, ak ho nemáte kde zapojiť. Bežné naftové GLE bude ľahšie, lacnejšie a s väčším kufrom.'),
    otazky=[('Koľko prejde GLE 350 de na elektrinu?', 'V lete 80 až 100 km, v zime okolo 60. Výrobca uvádza približne 100.'),
            ('Aká je spotreba s prázdnou batériou?', 'Na diaľnici 6 až 7 litrov nafty, pri rýchlej jazde alebo v meste cez 8.'),
            ('Dá sa GLE 350 de nabíjať na rýchlonabíjačke?', 'Iba ak má príplatkové rýchlonabíjanie. Potom sa na 80 % dostane asi za 20 minút.'),
            ('Oplatí sa diesel v plug-in hybride?', 'Ak jazdíte dlhé trasy, áno. Po vybití batérie spotrebuje menej než podobne ťažký benzínový plug-in.')],
    clanky=[('plug-in-hybrid', 'Plug-in hybrid: čo to je a aké má výhody'), ('wallbox-doma', 'Wallbox doma')],
    fotky=['01', '02', '03', '04', '05', '06', '07', '08'],
)

# Poradie v sekcii /testy/ (určil Lubo 23. 12.). Fotky „karta“ sú vybrané tak, aby sa strany striedali: vľavo, vpravo, vľavo…
TESTY = [I4M50, E220D, GLE350DE, C300E, V220D, MINI, RIFTER, TOUAREG]

# Pásik „Testujeme autá z ponuky“ na titulke, prvé dva aj v Poradni. Len autá v ponuke, predané vypadnú samy.
# MINI naschvál posledné (Lubo 23. 12.: už má záujemcov).
TITULKA = [C300E, V220D, E220D, RIFTER, TOUAREG, MINI]
