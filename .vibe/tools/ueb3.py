import sys; sys.path.insert(0, ".vibe/tools")
from uebung import *
replace("src/krieg-angst/ursachen.yaml", section([
 choice("single-choice","ursache-oder-anlass","Welche Aussage nennt eine Ursache des Krieges, nicht den Anlass?","Which statement names a cause of the war, not the occasion?",[
  ("Die Habsburger wollten im Reich mehr Macht, die Fürsten ihre Rechte behalten.","The Habsburgs wanted more power in the Empire, the princes wanted to keep their rights.",True,"Das ist ein tieferer Grund, kein einzelnes Ereignis.","That is a deeper reason, not a single event."),
  ("Protestantische Adlige warfen Statthalter aus dem Fenster der Prager Burg.","Protestant nobles threw governors out of a window of Prague castle.",False,"Das war der Anlass, der Funke.","That was the occasion, the spark."),
  ("Ein Bote brachte die Nachricht nach Wien.","A messenger brought the news to Vienna.",False,"Das ist eine Folge des Anlasses.","That is a result of the occasion."),
  ("Der Kaiser rief die Fürsten zu einer Versammlung.","The emperor called the princes to an assembly.",False,"Das ist eine Reaktion, keine tiefere Ursache.","That is a reaction, not a deeper cause.")],
  "Ursachen sind Gründe, die lange wirken. Der Anlass löst aus.","Causes are reasons that work for a long time. The occasion triggers."),
 choice("multiple-choice","luecken","Welche Lücken oder Spannungen des Religionsfriedens führten zum Krieg? Wähle alle.","Which gaps or tensions of the religious peace led to the war? Choose all.",[
  ("Die reformierte Richtung war nicht anerkannt, wuchs aber.","The Reformed branch was not recognised but grew.",True,"Die Pfalz wurde reformiert.","The Palatinate became Reformed."),
  ("Katholische Fürsten wollten Gebiete zurückgewinnen.","Catholic princes wanted to win areas back.",True,"Das schuf Misstrauen und Bündnisse.","That created distrust and alliances."),
  ("Die Fürsten durften die Konfession ihrer Untertanen nicht bestimmen.","The princes were not allowed to decide their subjects' denomination.",False,"Das durften sie seit 1555.","They could since 1555."),
  ("Union und Liga standen sich als Bündnisse gegenüber.","Union and League faced each other as alliances.",True,"Zwei Lager rüsteten.","Two camps armed.")],
  "Der Friede hielt Streit zurück, löste ihn aber nicht.","The peace held back dispute but did not solve it."),
 match("buendnisse","Wer gehört zu welchem Lager? Ordne zu.","Who belongs to which camp? Match.",[
  (("Union","Union"),("protestantische Fürsten, auch die reformierte Pfalz","Protestant princes, including the Reformed Palatinate")),
  (("Liga","League"),("katholische Fürsten, angeführt von Bayern","Catholic princes, led by Bavaria")),
  (("Habsburger","Habsburgs"),("Kaiser, der mehr Macht im Reich wollte","Emperor who wanted more power in the Empire"))],
  "Glaube und Macht liefen durch alle Lager.","Faith and power ran through all camps.",[("Hanse","Hanseatic League")]),
 choice("single-choice","fenstersturz-quelle","Ein Bericht über den Fenstersturz stammt von einem Anhänger des Kaisers. Wie liest du ihn?","A report on the defenestration comes from a follower of the emperor. How do you read it?",[
  ("Er zeigt, wie eine Seite die Tat sehen will, und ist mit anderen Berichten zu vergleichen.","It shows how one side wants to see the deed and must be compared with other reports.",True,"Quellen haben eine Sicht.","Sources have a view."),
  ("Er ist sicher richtig, weil er aus der Zeit stammt.","It is certainly right because it comes from the time.",False,"Auch Quellen wollen etwas.","Sources also want something."),
  ("Er ist wertlos, weil er nur eine Seite zeigt.","It is worthless because it shows only one side.",False,"Er zeigt die Sicht dieser Seite.","It shows this side's view."),
  ("Er ist eine Darstellung, weil er vom Kaiser handelt.","It is an account because it is about the emperor.",False,"Er stammt aus der Zeit, also ist er eine Quelle.","It comes from the time, so it is a source.")],
  "Quellenkärtchen fragen nach Verfasser, Leser und Absicht.","Source cards ask about author, readers and intention.")]))
replace("src/krieg-angst/folgen.yaml", section([
 choice("single-choice","folgen-kette","Warum traf der Krieg die Dörfer so hart, obwohl Schlachten meist weit weg waren?","Why did the war hit the villages so hard although battles were mostly far away?",[
  ("Die Heere versorgten sich bei den Bauern und nahmen Vieh und Vorräte.","The armies supplied themselves from the farmers and took cattle and supplies.",True,"Daraus folgten Hunger und Not.","Hunger and hardship followed."),
  ("Die Dörfer mussten selbst Soldaten für den Kaiser stellen.","The villages had to supply soldiers for the emperor themselves.",False,"Das war nicht der Hauptgrund für die Not.","That was not the main reason for the hardship."),
  ("Der Kaiser zerstörte Dörfer, die ihm nicht gehorchten.","The emperor destroyed villages that did not obey him.",False,"Das war nicht die Regel.","That was not the rule."),
  ("Die Bauern verließen freiwillig ihre Äcker für den Krieg.","The farmers left their fields voluntarily for the war.",False,"Die Not zwang sie dazu, nicht der Wunsch.","Hardship forced them, not wishes.")],
  "Das Heer lebte vom Land, also traf es die Dörfer.","The army lived off the land, so it hit the villages."),
 choice("single-choice","quelle-simplicissimus","Warum ist Grimmelshausens Szene eine wertvolle, aber nicht fehlerfreie Quelle?","Why is Grimmelshausen's scene a valuable but not flawless source?",[
  ("Er schrieb nach eigener Erfahrung, aber als Roman mit erfundener Handlung.","He wrote from experience, but as a novel with an invented plot.",True,"Das Kärtchen nennt es Tradition: absichtlich geschrieben.","The card calls it intentional: written on purpose."),
  ("Er war als Kind im Krieg und erinnert sich an nichts mehr.","He was a child in the war and remembers nothing.",False,"Er war als junger Mann Soldat.","He was a soldier as a young man."),
  ("Er schrieb während des Krieges für den Kaiser.","He wrote during the war for the emperor.",False,"Sein Roman erschien 20 Jahre nach dem Krieg.","His novel appeared twenty years after the war."),
  ("Er schrieb die Szene aus Büchern anderer ab.","He copied the scene from other people's books.",False,"Das sagt das Kärtchen nicht.","The card does not say that.")],
  "Auch ein Roman kann zeigen, wie Menschen den Krieg erlebten.","Even a novel can show how people experienced the war."),
 choice("multiple-choice","bevoelkerung","Was erklärt, dass in manchen Gebieten viel mehr Menschen starben als in anderen? Wähle alle.","What explains that in some areas far more people died than in others? Choose all.",[
  ("Heere zogen dort oft durch und blieben lange.","Armies passed through there often and stayed long.",True,"Auf der Karte siehst du die Zugwege.","On the map you see the routes."),
  ("Hunger und Seuchen folgten den Plünderungen.","Hunger and disease followed the plunder.",True,"Beides kam zusammen.","Both came together."),
  ("Abgelegene Gegenden blieben oft verschont.","Remote areas were often spared.",True,"Auch das erklärt die Unterschiede.","That also explains the differences."),
  ("In allen Gebieten starb genau ein Drittel.","In all areas exactly a third died.",False,"Ein Drittel ist nur ein Durchschnitt.","A third is only an average.")],
  "Die Zahl ist ein Durchschnitt: Wege der Heere, Hunger und Seuchen machten den Unterschied.","The figure is an average: routes of armies, hunger and disease made the difference."),
 order("weg-zum-hunger","Ordne die Kette der Folgen im Dorf.","Put the chain of effects in the village in order.",[
  ("Söldner ziehen durch das Dorf und nehmen Vieh und Vorräte.","Mercenaries pass through the village and take cattle and supplies."),
  ("Die Bauern können ihre Äcker nicht bestellen.","The farmers cannot work their fields."),
  ("Die Ernte fällt aus.","The harvest fails."),("Hunger schwächt die Menschen, Seuchen breiten sich aus.","Hunger weakens people, diseases spread.")],
  "Aus der Gewalt wurde Hunger, aus dem Hunger Krankheit.","Violence became hunger, hunger became illness.")]))
replace("src/krieg-angst/friede.yaml", section([
 choice("single-choice","glaube-friede","Wer hatte nach dem Westfälischen Frieden im Reich gleiche Rechte?","Who had equal rights in the Empire after the Peace of Westphalia?",[
  ("Katholiken, Lutheraner und Reformierte","Catholics, Lutherans and Reformed",True,"Die Reformierten kamen neu dazu.","The Reformed were new."),
  ("Katholiken und Lutheraner, wie 1555","Catholics and Lutherans, as in 1555",False,"Das galt vor dem Krieg.","That was the rule before the war."),
  ("Alle Menschen, auch ohne Konfession","All people, even without a denomination",False,"Freie Glaubenswahl kam viel später.","Free choice of faith came much later."),
  ("Nur die Konfession des Kaisers","Only the emperor's denomination",False,"Der Kaiser verlor Macht.","The emperor lost power.")],
  "1648 schloss auch die reformierte Konfession ein.","1648 also included the Reformed denomination."),
 choice("multiple-choice","friede-folgen","Was änderte sich 1648 für Macht und Gebiete? Wähle alle.","What changed in 1648 for power and territory? Choose all.",[
  ("Fürsten behielten Rechte, die Macht des Kaisers wurde kleiner.","The princes kept rights, the emperor's power became smaller.",True,"Das Reich blieb ein Bund vieler Herrschaften.","The Empire stayed an association of many lordships."),
  ("Schweden bekam Vorpommern, Frankreich Teile des Elsass.","Sweden got Western Pomerania, France parts of Alsace.",True,"Mächte von außen gewannen Land.","Outside powers gained land."),
  ("Die Niederlande und die Schweiz galten als eigene Staaten.","The Netherlands and Switzerland counted as states of their own.",True,"Sie lösten sich vom Reich.","They broke away from the Empire."),
  ("Der Kaiser bestimmte nun die Konfession jedes Landes.","The emperor now decided the denomination of every land.",False,"Das taten weiter die Landesherren.","The rulers still did that.")],
  "Die Macht des Kaisers sank, Fürsten und äußere Mächte gewannen.","The emperor's power sank, princes and outside powers gained."),
 match("friede-sicht","Wie bewertet wer den Frieden? Ordne zu.","How does each judge the peace? Match.",[
  (("Ein reformierter Fürst","A Reformed prince"),("Endlich sind wir im Reich anerkannt.","At last we are recognised in the Empire.")),
  (("Der Kaiser","The emperor"),("Meine Macht im Reich ist kleiner geworden.","My power in the Empire has become smaller.")),
  (("Anna im Dorf","Anna in the village"),("Hoffentlich ziehen keine Heere mehr durch.","I hope armies will no longer pass through."))],
  "Der Friede war für jede Seite etwas anderes.","The peace meant something different for each side.",[("Der Papst, der den Frieden begrüßte","The pope who welcomed the peace")]),
 choice("single-choice","urteil-friede","Der Friede gilt als Friedensordnung. Welche Aussage passt als Urteil?","The peace counts as a peace order. Which statement fits as a judgement?",[
  ("Er schuf Regeln für den Streit um den Glauben, löste aber nicht jeden Konflikt.","It created rules for the dispute about faith but did not solve every conflict.",True,"Er schützte drei Konfessionen, nicht alle Menschen.","It protected three denominations, not all people."),
  ("Er brachte allen Menschen Glaubensfreiheit.","It brought freedom of faith to all people.",False,"Das kam erst viel später.","That came much later."),
  ("Er beendete danach jeden Krieg in Europa.","It ended every war in Europe afterwards.",False,"Es gab weiter Kriege.","There were still wars."),
  ("Er brachte keine Veränderung, alles blieb wie 1555.","It brought no change, everything stayed as in 1555.",False,"Reformierte und Gebiete änderten sich.","The Reformed and territories changed.")],
  "Ein Urteil nennt Gewinn und Grenze.","A judgement names gain and limit.")]))
replace("src/krieg-angst/hexen.yaml", section([
 choice("multiple-choice","hexen-ursachen","Was trug dazu bei, dass Menschen als Hexen verfolgt wurden? Wähle alle.","What contributed to people being persecuted as witches? Choose all.",[
  ("Not durch Krieg, Hunger und Missernten, die man erklären wollte","Hardship through war, hunger and failed harvests that people wanted to explain",True,"Wer Not erklären will, sucht Schuldige.","Whoever wants to explain hardship looks for someone to blame."),
  ("Folter, die Geständnisse und Namen herauspresste","Torture that forced out confessions and names",True,"Jeder Name zog neue Verfahren nach sich.","Every name led to new trials."),
  ("Anzeigen aus der Nachbarschaft genügten oft als Verdacht","Accusations from the neighbourhood were often enough as suspicion",True,"Gerüchte konnten tödlich sein.","Rumours could be deadly."),
  ("Es gab sichere Beweise, dass die Angeklagten zaubern konnten","There was sure proof that the accused could do magic",False,"Beweise gab es nicht, nur erzwungene Geständnisse.","There was no proof, only forced confessions.")],
  "Angst, Gerüchte und Folter verstärkten sich.","Fear, rumours and torture reinforced each other."),
 choice("single-choice","junius-brief","Was zeigt der Brief von Junius über die Verfahren?","What does the letter of Junius show about the trials?",[
  ("Auch ein angesehener Bürgermeister geriet hinein, und Folter erzwang sein Geständnis.","Even a respected mayor was caught and torture forced his confession.",True,"Er schreibt, dass er unschuldig ist.","He writes that he is innocent."),
  ("Wer Bürgermeister war, wurde nie verdächtigt.","Whoever was mayor was never suspected.",False,"Junius war Bürgermeister.","Junius was a mayor."),
  ("Junius gestand freiwillig, um anderen zu helfen.","Junius confessed voluntarily to help others.",False,"Der Brief sagt, Folter erzwang es.","The letter says torture forced it."),
  ("Das Gericht prüfte genau, ob Zauberei bewiesen war.","The court checked carefully whether magic was proved.",False,"Geständnisse unter Folter zählten.","Confessions under torture counted.")],
  "Quellen der Opfer sind selten und wichtig.","Sources from the victims are rare and important."),
 match("hexen-sicht","Wer sieht die Verfolgung wie? Ordne zu.","Who sees the persecution how? Match.",[
  (("Ein Richter in Bamberg","A judge in Bamberg"),("Wir bekämpfen das Böse, das uns Not bringt.","We fight the evil that brings us hardship.")),
  (("Johannes Junius","Johannes Junius"),("Ich bin unschuldig, Folter hat mich zum Geständnis gebracht.","I am innocent, torture made me confess.")),
  (("Ein Nachbar nach einer Missernte","A neighbour after a failed harvest"),("Irgendjemand muss schuld sein.","Someone must be to blame."))],
  "Dieselbe Verfolgung sah für Richter, Opfer und Nachbarn anders aus.","The same persecution looked different to judges, victims and neighbours.",[("Ein Arzt, der Seuchen wissenschaftlich erklärt","A doctor who explains diseases scientifically")]),
 order("kette","Ordne die Kette einer Verfolgung.","Put the chain of a persecution in order.",[
  ("Ein Unglück geschieht, zum Beispiel eine Missernte.","A misfortune happens, for example a failed harvest."),
  ("Jemand wird verdächtigt und angezeigt.","Someone is suspected and reported."),
  ("Folter erzwingt ein Geständnis und Namen.","Torture forces a confession and names."),
  ("Weitere Menschen werden angeklagt.","More people are accused.")],"So wuchs aus einer Anzeige eine Kette.","That is how one accusation grew into a chain.")]))
