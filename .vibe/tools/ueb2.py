import sys; sys.path.insert(0, ".vibe/tools")
from uebung import *
replace("src/bauern-fuersten/bauernkrieg.yaml", section([
 choice("single-choice","zwei-freiheiten","Ein Bauer sagt: Wir sind frei, denn Christus hat uns erlöst, also zahlen wir keine Dienste mehr. Wie hätte Luther geantwortet?","A farmer says: We are free, for Christ has redeemed us, so we pay no more labour services. How would Luther have answered?",[
  ("Christliche Freiheit gilt im Glauben, im Alltag bleibst du der Obrigkeit untertan.","Christian freedom holds in faith, in daily life you stay subject to authority.",True,"So verband Luther Freiheit und Gehorsam.","That is how Luther combined freedom and obedience."),
  ("Du hast recht, Frondienste widersprechen der Bibel und müssen enden.","You are right, labour services contradict the Bible and must end.",False,"So argumentierten die Bauern, nicht Luther.","That is how the farmers argued, not Luther."),
  ("Frei bist du erst, wenn der Papst dir Freiheit gibt.","You are free only when the pope gives you freedom.",False,"Luther lehnte den Papst als Quelle ab.","Luther rejected the pope as a source."),
  ("Wer frei sein will, muss sich dem Kaiser anschließen.","Whoever wants to be free must join the emperor.",False,"Davon sprach Luther nicht.","Luther did not speak of that.")],
  "Dasselbe Wort Freiheit meinte für die Bauern ein Leben ohne Zwang, für Luther Freiheit im Glauben.","The same word freedom meant for the farmers a life without coercion, for Luther freedom in faith."),
 choice("multiple-choice","bauern-warum-gescheitert","Warum scheiterte der Aufstand? Wähle alle.","Why did the uprising fail? Choose all.",[
  ("Die Bauern hatten weniger Waffen und kaum geübte Kämpfer.","The farmers had fewer weapons and hardly any trained fighters.",True,"Die Fürsten hatten Söldner und Geschütze.","The princes had mercenaries and cannon."),
  ("Die Haufen waren nicht gut verbunden und hatten keine gemeinsame Führung.","The bands were poorly linked and had no common leadership.",True,"Jeder Haufen handelte für sich.","Each band acted for itself."),
  ("Luther und viele Fürsten stellten sich gegen sie.","Luther and many princes turned against them.",True,"Damit fehlte ihnen Rückhalt.","So they lacked support."),
  ("Der Kaiser hatte ihre Forderungen sofort erfüllt.","The emperor had met their demands at once.",False,"Das geschah nicht.","That did not happen.")],
  "Schwäche im Heer und fehlende Unterstützung kamen zusammen.","Weakness in the army and missing support came together."),
 match("forderung-grund","Welche Forderung gehört zu welchem Anliegen? Ordne zu.","Which demand belongs to which concern? Match.",[
  (("Den Pfarrer selbst wählen","Choosing the priest themselves"),("Der Glaube soll nach der Bibel gelebt werden.","Faith should be lived according to the Bible.")),
  (("Weniger Frondienste","Fewer labour services"),("Die Arbeit für den Herrn soll Zeit für den eigenen Acker lassen.","Work for the lord should leave time for their own field.")),
  (("Ende der Leibeigenschaft","End of serfdom"),("Christus hat alle erlöst, also sind alle frei.","Christ redeemed all, so all are free."))],
  "Die Bauern verbanden Alltag und Glauben.","The farmers linked everyday life and faith.",
  [("Der König soll abgesetzt werden.","The king should be deposed.")]),
 order("bauernkrieg-reihenfolge","Bringe die Ereignisse in die richtige Reihenfolge.","Put the events in the right order.",[
  ("Bauern schreiben ihre Forderungen auf.","Farmers write down their demands."),("Die Herren lehnen ab und der Aufstand wächst.","The lords refuse and the uprising grows."),
  ("Fürsten besiegen die Bauern bei Frankenhausen.","Princes defeat the farmers at Frankenhausen."),("Anführer wie Thomas Müntzer werden hingerichtet.","Leaders like Thomas Müntzer are executed.")],
  "Zuerst die Forderungen, dann Ablehnung und Aufstand, dann die Niederlage.","First the demands, then refusal and uprising, then the defeat.")]))
replace("src/bauern-fuersten/religionsfriede.yaml", section([
 choice("single-choice","friede-fall","1556 will ein Fürst, der vom katholischen zum lutherischen Glauben wechselt, dass seine Untertanen mitgehen. Was sagt der Religionsfriede?","In 1556 a prince who changes from Catholic to Lutheran wants his subjects to come along. What does the religious peace say?",[
  ("Er darf es, und wer nicht will, muss auswandern dürfen.","He may, and whoever does not want to must be allowed to emigrate.",True,"Das ist der Grundsatz „Wessen Land, dessen Religion“.","That is the principle 'whose land, his religion'."),
  ("Er darf es nur, wenn die Untertanen einzeln zustimmen.","He may only if the subjects agree one by one.",False,"Die Untertanen wurden nicht gefragt.","The subjects were not asked."),
  ("Er darf es nur mit Erlaubnis des Papstes.","He may only with the pope's permission.",False,"Der Friede ersetzte diese Erlaubnis.","The peace replaced that permission."),
  ("Er darf es nicht, weil Gebiete katholisch bleiben müssen.","He may not, because areas must stay Catholic.",False,"Der Fürst durfte wählen.","The prince was allowed to choose.")],
  "Der Fürst entschied, die Untertanen konnten nur folgen oder gehen.","The prince decided, the subjects could only follow or leave."),
 choice("multiple-choice","friede-grenzen","Was ließ der Religionsfriede offen? Wähle alle.","What did the religious peace leave open? Choose all.",[
  ("Die reformierte Richtung war nicht anerkannt.","The Reformed branch was not recognised.",True,"Sie blieb ein Streitpunkt.","It remained a point of dispute."),
  ("Wer als Untertan eine andere Konfession wollte, hatte kein Recht darauf.","A subject who wanted another denomination had no right to it.",True,"Nur Auswandern war erlaubt.","Only emigrating was allowed."),
  ("Wie ein Bischof, der übertritt, sein Amt behält, war nicht geklärt.","How a bishop who converts keeps his office was not settled.",False,"Dazu gab es eine Regel, den geistlichen Vorbehalt.","There was a rule on it, the ecclesiastical reservation."),
  ("Wer 1555 katholisch oder lutherisch war, blieb im Reich verboten.","Whoever was Catholic or Lutheran in 1555 stayed banned in the Empire.",False,"Beide Konfessionen waren erlaubt.","Both denominations were allowed.")],
  "Der Friede regelte viel, ließ aber Streitpunkte offen.","The peace settled much but left points of dispute open."),
 match("sicht-friede","Wie sah wer den Frieden? Ordne zu.","How did each see the peace? Match.",[
  (("Ein lutherischer Fürst","A Lutheran prince"),("Gewinn: Meine Konfession ist im Reich anerkannt.","Gain: my denomination is recognised in the Empire.")),
  (("Ein reformierter Prediger","A Reformed preacher"),("Verlust: Meine Richtung ist nicht eingeschlossen.","Loss: my branch is not included.")),
  (("Ein Bauer im lutherischen Land, der katholisch bleiben will","A farmer in a Lutheran land who wants to stay Catholic"),("Zwang: Ich muss mitgehen oder wegziehen.","Coercion: I must go along or move away."))],
  "Der Friede nutzte den Fürsten, nicht allen Menschen gleich.","The peace helped the princes, not all people equally.",
  [("Der Kaiser, der alle Fürsten besiegt hat","The emperor who has defeated all princes")]),
 order("weg-zum-frieden","Ordne den Weg zum Frieden.","Put the way to the peace in order.",[
  ("Fürsten schließen den Schmalkaldischen Bund.","Princes form the Schmalkaldic League."),("Der Kaiser siegt über den Bund.","The emperor defeats the League."),
  ("Die Fürsten wehren sich erneut.","The princes resist again."),("Der Reichstag in Augsburg regelt den Glauben.","The Diet in Augsburg settles faith.")],
  "Zwischen Krieg und Frieden vergingen nur wenige Jahre.","Only a few years lay between war and peace."),
 choice("multiple-choice","urteil-bauern","War die Reformation für die Bauern ein Gewinn? Welche Belege sprechen dagegen, welche dafür? Wähle alle, die dagegen sprechen.","Was the Reformation a gain for the farmers? Which evidence speaks against it, which for it? Choose all that speak against it.",[
  ("Luther rief die Fürsten gegen den Aufstand auf.","Luther called on the princes against the uprising.",True,"Die Bauern hatten keinen Fürsprecher.","The farmers had no advocate."),
  ("Der Religionsfriede band die Untertanen an den Glauben des Landesherrn.","The religious peace tied subjects to the faith of the ruler.",True,"Die Bauern konnten nicht wählen.","Farmers could not choose."),
  ("Die Bibel gab es nun auf Deutsch, auch für die Bauern.","The Bible was now available in German, also for the farmers.",False,"Das spricht dafür.","That speaks for it."),
  ("Die Bauern konnten ihre Pfarrer aus der Bibel messen.","The farmers could measure their priests by the Bible.",False,"Auch das spricht dafür.","That also speaks for it.")],
  "Für die Bauern brachte die Reformation neue Hoffnung und die Bibel, aber kaum mehr Freiheit.","For the farmers the Reformation brought new hope and the Bible, but hardly more freedom.")]))
