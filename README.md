# Programmeerimise projekt interaktiivne "choose your own adventure" mäng


## Sünopsis

Reede õhtul jõuad Pernavasse, kus plaan on lihtne: ela nädalavahetus üle ja mine koju legendina. Ees ootab sardiinipitsa, Emajõe liputaja, Rimi parkla bemmipoisid ja muud tegelased. Klubis kohtad salapärast tüdrukut, kelle nime sa päris kinni ei püüa ja tema armukadedat eksi, kes ilmub just siis kui asjad hästi lähevad. Iga otsus tõstab või langetab sinu aurat, ja aura otsustab, kas laupäeva õhtul oled kõige ägedam inimene rannabaaris või täielik NPC.


## AI Kasutus & Mis õpitud - RP

Üldprogramm ja paths.txt faili tegi Rauno Peets

AI kasutamine oli üsna mõõdukas spetsiifiliselt paths.txt faili koostamisel. Üsna projekti alguses saime RJK'ga kohtumisest paika selle mängu story-linei. Alustasime sellest, et me tegime tagurpidi puu mille mööda sai minna kuhu nooled viisid ja sedasi siis rääkida oma loo. Kuna tahtsime seda lugu ka erinevaks teha olenevalt sellest kas mängija on kogunud mingeid punkte mängu jooksul, siis tuginesin AI agentidele kes saaks teha mingil määral duplikaate kogu loost. 

See kogu mäng sisaldab 140 stseeni sisu mis on umbes ~6250 sõna kui välja arvata ~550 sõna veel valikunuppudel. Ma lasin Claude'l teha webapp tüüpi rakenduse mis aitas vaadata kogu storyline'i ka visuaalselt. Selle abil sai muuta kogu paths.txt faili ja aitas ka 50/50 või näiteks aurakontrollide sisse keevitamise lihtsamaks teha. See webapp ei ole sisaldatud github repos, kuna tegemist on /out of the scope/ tööriistaga (kuid saan vajadusel esitada, tegelikult väga huvitav tükk tarkvara).

Siin on siis kujutatud story-line'i puu:
![puu](https://i.imgur.com/bxPAKJt.png)

Siin on nimekiri asjadest mida mainInteface.py failis aitas AI teha (Collaborative effort):
- Stseeni metadata handling.
- Tkinter ja pygame bugfix. Nad ei tööta macil koos hästi.

Kindlasti oli keeruline selle projekti jooksul meenutada kuidas tkinter töötab. Ma olen sellega varasemalt kokku puutunud, kuid see oli aastaid tagasi. Ma ikka tükk ajust ragistasin ajusid kas sellest kuidas mingisugust korrapärast "algoritmi" koostada, et kuidas edasi ja edasi saab (need indeksid ja valikud ja tekstid ja kõike).


## AI Kasutus & Mis õpitud - RJK

Minimängud tegi Rauno Jonas Küngas

AI, kasutamine oli võrdlemisi väike - kasutasin seda alguses, et saada aru kuidas pygame'i liides töötab, ning et raskematest kohtadest, kust mina ei osanud edasi minna, aru saada. Kasutasin põhiliselt Google'i Gemini't

Lisaks kasutasin AI-d, et toota paar sprite'i mängude jaoks ja et teisendada internetist leitud pildid .png failideks. 

AI kasutamisel oli pidevamaks probleemiks see, et AI ei saanud aru mida ma soovisin saada temalt, seega oli see väga hariv promptimise õpetus. Kõige rohkem tekitas raskusi AI kasutamisel just piltide meelepäraseks saamine. 

Muus kohas tekitas raskusi põhiliselt mõte "mida nüüd", sest mängude loomine (ja üleüldse programmeerimine) on minu jaoks võrdlemisi uus asi. 

Harrastasin ka võtet, mida ma nimetan "reverse vibe-code"-imiseks, kus ma seletan AI-le, mida ma tahan, et mingi spetsiifiline koodijupp teeb ja siis AI antud vihjete abil kirjutan koodi ise. 


Mida ma õppisin:

Kuidas pygame'i moodul töötab ja kuidas luua lihtsamaid 2d mänge. Õppisin ka mõnd-teist muude pythoni moodulite kohta. Pean tõdema, et ei oodanud, et mängude tegemine nii raske on, kusjuures erilist raskust valmistas tihtilugu piltide ekraanile saamine ja loogika, mis selle taga peitus.

Lisaks õppisin ka seda, et mängude jaoks piltide leidmine kipub olema tihti tülikam, kui mängude enda kirjutamine, kuigi mängude asset'ite leidmine on väiksema ajakuluga, siis on see kindlalt tülikam.


### Mängude lühikokkuvõte - RJK 

Minimängud tegi Rauno Jonas Küngas

AI, kasutamine oli võrdlemisi väike - kasutasin seda alguses, et saada aru kuidas pygame'i liides töötab, ning et raskematest kohtadest, kust mina ei osanud edasi minna, aru saada. Kasutasin põhiliselt Google'i Gemini't

Lisaks kasutasin AI-d, et toota paar sprite'i mängude jaoks ja et teisendada internetist leitud pildid .png failideks. 

AI kasutamisel oli pidevamaks probleemiks see, et AI ei saanud aru mida ma soovisin saada temalt, seega oli see väga hariv promptimise õpetus. Kõige rohkem tekitas raskusi AI kasutamisel just piltide meelepäraseks saamine. 

Muus kohas tekitas raskusi põhiliselt mõte "mida nüüd", sest mängude loomine (ja üleüldse programmeerimine) on minu jaoks võrdlemisi uus asi. 

Harrastasin ka võtet, mida ma nimetan "reverse vibe-code"-imiseks, kus ma seletan AI-le, mida ma tahan, et mingi spetsiifiline koodijupp teeb ja siis AI antud vihjete abil kirjutan koodi ise. 


Mida ma õppisin:

Kuidas pygame'i moodul töötab ja kuidas luua lihtsamaid 2d mänge. Õppisin ka mõnd-teist muude pythoni moodulite kohta. Pean tõdema, et ei oodanud, et mängude tegemine nii raske on, kusjuures erilist raskust valmistas tihtilugu piltide ekraanile saamine ja loogika, mis selle taga peitus.

Lisaks õppisin ka seda, et mängude jaoks piltide leidmine kipub olema tihti tülikam, kui mängude enda kirjutamine, kuigi mängude asset'ite leidmine on väiksema ajakuluga, siis on see kindlalt tülikam.

#### lendaja.py

Lendaja.py mõte oli toota flappy birdi laadne mäng. Lendaja oli ka esimene mäng, mis valmis. Lendaja põhimõte on järgnev: mängja kontrollib ainult enda y koordinaati, millele mõjub pidevalt gravitatsioon (ehk iga mängu põhitsükli osaga liidetakse y koordinaadile, sest pygame'i koordinaadid on koordinaat-teljestiku 4. sektoris) mille vastu mängija saab input nuppu vajutades liikuda hetkeks üles poole. Torudega kokkupõrked on loodud kasutades pygame'i sisse ehitatud funktsiooni (objekt).colliderect. Punktide lugemine toimub sama funktsiooniga, kuid erineva "toruga", mis on nähtamatu ja asub kahe toru vahel.

#### peksja.py

Peksja mõte oli teha button-mashing mäng. Peksja oli teine mäng, mis valmis. Selle mängu põhimõte on järgnev: mängijale antakse ette suvaline täht või number (tühik ja muud sümbolid või funktsiooniga nupud on välja jäetud), mida ta peab vajutama korduvalt, et üleval seisev progressiriba täita. Progressiriba töötab sarnaselt linnuke.py linnu gravitatsioonile, ehk iga tsükkel (mis on 1/60 sekundist) lahutatakse selle pikkuselt maha väikene osa. Mängija saab selle vastu töötada ekraanil kuvatud nuppu vajutades. Ekraanil kuvatud nupp valitakse välja string ja random mooduleid kasutades. Mängija võidab, kui progressiriba saab täidetud ja kaotab, kui progressiriba läheb tühjaks. Lisaks on selles programmis ka rohkem animeerimist, kui seda oli lendajas (kus oli ainult "linnu" nurga muutmine vastavalt selle kiirusele). 

#### sõit.py

Sõidu mõte oli toota road96's leiduvate auto episoodide (kus mängija peab vältima vastutulevat liiklust) laadne mäng, kuid 2d's. Sõidus ei saa ka mängija "vabalt" liikuda, vaid on pidevalt fikseeritud y koordinaadi peal, kuid saab vahetada sõiduradu. Mäng loob iga kindla intervalli tagant (mis muutub) uue auto, mis sõidab mängijale vastu ja kustutab auto, kui mängija kas A) sõidab otsa sellele või B) Auto lahkub ekraanilt. Suvalise auto ja mängija auto kokkupuute leidmiseks kasutatakse (objekt).colliderect(objekt) funktsiooni. Teise autoga kokkupõrkel võetakse mängija eludest maha 20% ja surutakse ta teisele rajale. Erinevalt peksja.py'st on siin mängus progressiriba keskele poole kahanev (ehk see väheneb mõlemast suunast korraga). 
