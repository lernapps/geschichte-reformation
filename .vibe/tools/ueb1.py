import sys; sys.path.insert(0, ".vibe/tools")
from uebung import *
# luther
replace("src/luther/luther.yaml", section([
 choice("single-choice","these-36","Was folgt aus diesem Satz Luthers für den Ablassbrief?","What follows from this sentence of Luther's for the indulgence letter?",[
  ("Für die Vergebung ist er nicht nötig, wenn jemand echte Reue hat.","It is not needed for forgiveness if someone truly repents.",True,"Luther sah die Reue als den Weg, nicht den Brief.","Luther saw repentance as the way, not the letter."),
  ("Er ist nötig, aber nur für Menschen ohne Reue.","It is needed, but only for people without repentance.",False,"Das dreht Luthers Satz um.","That turns Luther's sentence around."),
  ("Er gilt nur, wenn ihn der Papst selbst unterschreibt.","It counts only if the pope signs it himself.",False,"Davon spricht Luther hier nicht.","Luther does not speak of that here."),
  ("Er ersetzt die Reue, wenn man genug dafür zahlt.","It replaces repentance if one pays enough for it.",False,"Genau das lehnte Luther ab.","Luther rejected exactly that.")],
  "Luther setzt Reue und Gnade gegen den Kauf von Vergebung.","Luther sets repentance and grace against buying forgiveness.",
  mat_quote("Jeder Christ, der wahre Reue hat, erhält volle Vergebung von Strafe und Schuld, auch ohne Ablassbrief.","Every Christian who is truly sorry receives full forgiveness of punishment and guilt, even without an indulgence letter.","Martin Luther","95 Thesen, These 36 (Latein)","95 Theses, thesis 36 (Latin)",1517,"eigene Übersetzung aus dem Lateinischen","own translation from the Latin")),
 choice("multiple-choice","luther-gegen-papstkirche","Welche Aussagen vertrat Luther, nicht die Kirche des Papstes seiner Zeit? Wähle alle.","Which statements did Luther hold, and not the pope's Church of his time? Choose all.",[
  ("Die Bibel ist die höchste Richtschnur für den Glauben.","The Bible is the highest guide for faith.",True,"Luther: Was in der Bibel steht, zählt mehr als Kirchenregeln.","Luther: what the Bible says counts more than Church rules."),
  ("Wer Gott vertraut, wird gerettet, nicht durch Leistungen.","Whoever trusts God is saved, not by achievements.",True,"Das ist sein Kern: Glauben statt Leistung.","That is his core: faith instead of achievement."),
  ("Der Papst hat bei Streitfragen des Glaubens das letzte Wort.","In questions of faith the pope has the last word.",False,"Das war die Sicht der Papstkirche.","That was the view of the papal Church."),
  ("Fromme Werke und Ablässe verkürzen die Strafen nach dem Tod.","Pious works and indulgences shorten punishments after death.",False,"Das lehrte die Kirche, Luther widersprach.","The Church taught that, Luther disagreed.")],
  "Luther setzte auf Bibel und Glauben, die Papstkirche auf Tradition, Papst und Werke.","Luther relied on the Bible and faith, the papal Church on tradition, pope and works."),
 match("folgen-zuordnen","Was folgte aus welchem Ereignis? Ordne zu.","What followed from which event? Match.",[
  (("Die Thesen werden gedruckt und verbreitet","The theses are printed and spread"),("Der Streit um den Ablass wird öffentlich","The dispute about indulgences becomes public")),
  (("Luther weigert sich in Worms zu widerrufen","Luther refuses to recant at Worms"),("Der Kaiser spricht die Reichsacht über ihn aus","The emperor puts him under the imperial ban")),
  (("Der Kurfürst versteckt Luther","The elector hides Luther"),("Das Neue Testament entsteht auf Deutsch","The New Testament appears in German"))],
  "Jede Folge hing am Ereignis davor, auch an den Entscheidungen von Kaiser und Kurfürst.","Each effect depended on the event before, also on decisions of emperor and elector.",
  [("Der Papst wird Anhänger Luthers","The pope becomes a follower of Luther"),("Die Bauern bekommen ihre Freiheit","The farmers get their freedom")]),
 order("luthers-weg","Bringe Luthers Weg in die richtige Reihenfolge.","Put Luther's path in the right order.",[
  ("Er schreibt die Thesen gegen den Ablass.","He writes the theses against indulgences."),("Der Papst schließt ihn aus der Kirche aus.","The pope expels him from the Church."),
  ("Er steht vor dem Reichstag in Worms.","He stands before the Diet at Worms."),("Er lebt versteckt auf der Wartburg.","He lives in hiding at the Wartburg."),
  ("Er übersetzt das Neue Testament ins Deutsche.","He translates the New Testament into German.")],"Von den Thesen über Bann und Worms zur Wartburg und zur Übersetzung.","From the theses through ban and Worms to the Wartburg and the translation."),
 choice("single-choice","hans-hoffnung","Hans meint: Wenn Gnade ein Geschenk ist, muss er keine Abgaben mehr zahlen. Passt das zu Luthers Lehre?","Hans thinks: if grace is a gift, he need not pay dues any more. Does that fit Luther's teaching?",[
  ("Nein, Luther sprach von Gnade im Glauben, nicht von Abgaben an Herren.","No, Luther spoke of grace in faith, not of dues to lords.",True,"Hans verbindet zwei Dinge, die bei Luther getrennt sind.","Hans links two things that are separate for Luther."),
  ("Ja, Luther wollte alle Abgaben an Grundherren abschaffen.","Yes, Luther wanted to abolish all dues to landlords.",False,"Davon schrieb Luther nicht.","Luther did not write about that."),
  ("Ja, aber nur die Abgaben an den Papst fielen weg.","Yes, but only the dues to the pope would end.",False,"Auch das sagt Luthers Lehre nicht aus.","Luther's teaching does not say that either."),
  ("Nein, denn Luther hielt Gnade für käuflich.","No, because Luther thought grace could be bought.",False,"Das Gegenteil ist der Fall.","The opposite is true.")],
  "Hans liest seine Hoffnung in Luthers Worte hinein. Das ist eine Sicht, nicht Luthers Lehre.","Hans reads his hope into Luther's words. That is a view, not Luther's teaching.")]))
# kritik
replace("src/luther/kritik.yaml", section([
 choice("single-choice","ablass-wirkung","Ein Händler zahlt 1517 für einen Ablassbrief. Was verspricht er sich davon?","In 1517 a merchant pays for an indulgence letter. What does he hope for?",[
  ("Dass Strafen für seine Sünden nach dem Tod kürzer werden","That punishments for his sins after death become shorter",True,"So lehrte es die Kirche damals.","That is what the Church taught then."),
  ("Dass er sein Geschäft in der Stadt steuerfrei führen darf","That he may run his business in town free of tax",False,"Das hat mit dem Ablass nichts zu tun.","That has nothing to do with indulgences."),
  ("Dass der Pfarrer ihn von der Kirchensteuer befreit","That the priest exempts him from church dues",False,"Abgaben und Ablass sind zweierlei.","Dues and indulgences are two things."),
  ("Dass er das Recht bekommt, die Bibel vorzulesen","That he gets the right to read the Bible aloud",False,"Das erlaubte kein Ablass.","No indulgence allowed that.")],
  "Ein Ablass sollte Strafen für Sünden verkürzen.","An indulgence was meant to shorten punishments for sins."),
 choice("multiple-choice","kritik-gruende","Welche Missstände kritisierten Menschen um 1500? Wähle alle.","Which abuses did people criticise around 1500? Choose all.",[
  ("Geistliche, die Ämter kauften und sich kaum um ihre Gemeinde kümmerten","Clergy who bought offices and hardly cared for their community",True,"Das kritisierten viele.","Many criticised this."),
  ("Der Verkauf von Ablassbriefen, auch für den Bau in Rom","The sale of indulgence letters, also for building in Rome",True,"Das löste Luthers Thesen aus.","This triggered Luther's theses."),
  ("Dass die Kirche Taufe und Abendmahl überhaupt feierte","That the Church celebrated baptism and communion at all",False,"Daran zweifelten fast alle nicht.","Almost nobody doubted that."),
  ("Dass die Bibel nur auf Latein zu lesen war","That the Bible could only be read in Latin",True,"Wer kein Latein konnte, verstand sie nicht.","Whoever knew no Latin did not understand it.")],
  "Kritisiert wurden Geld, Ämter und fehlender Zugang zur Bibel, nicht der Glaube an sich.","Criticised were money, offices and missing access to the Bible, not the faith itself."),
 match("kritik-sicht","Wer kritisiert was? Ordne die Sicht dem Menschen zu.","Who criticises what? Match the view with the person.",[
  (("Ich zahle jedes Jahr Abgaben und verstehe die lateinische Messe nicht.","I pay dues every year and do not understand the Latin Mass."),("Hans, Bauer","Hans, farmer")),
  (("Ich will, dass der Ablass nicht mit dem Evangelium vereinbar ist, und frage die Gelehrten.","I want to ask the scholars whether indulgences fit the gospel."),("Luther, Professor","Luther, professor")),
  (("Mit dem Ablass bezahle ich den Bau der Peterskirche und meine Schulden.","With indulgences I pay for St Peter's and my debts."),("Erzbischof Albrecht","Archbishop Albrecht"))],
  "Jede Sicht hängt an dem, was die Person wollte: Alltag, Glaube oder Geld.","Each view depends on what the person wanted: everyday life, faith or money.",
  [("Kaiser Karl","Emperor Charles")]),
 order("weg-des-geldes","Ordne den Weg des Geldes beim Ablass.","Put the path of the money in the indulgence in order.",[
  ("Ein Prediger kommt in die Stadt.","A preacher comes to town."),("Menschen zahlen Geld für einen Ablassbrief.","People pay money for an indulgence letter."),
  ("Das Geld geht an die Kirche.","The money goes to the Church."),("Die Kirche baut davon die Peterskirche.","The Church builds St Peter's with it.")],
  "So floss das Geld vom Markt bis nach Rom.","That is how money flowed from the market to Rome.")]))
# ausbreitung
replace("src/luther/ausbreitung.yaml", section([
 choice("single-choice","flugblatt-wirkung","Ein Gegner Luthers druckt ein Flugblatt, das Luther als Teufelsdiener zeigt. Was sagt es über die Zeit?","An opponent of Luther prints a flysheet that shows Luther as the devil's servant. What does it tell about the time?",[
  ("Beide Seiten nutzten Bilder, um zu überzeugen, nicht um zu berichten.","Both sides used pictures to convince, not to report.",True,"Flugblätter waren Werbung für eine Sicht.","Flysheets were advertising for a view."),
  ("Nur Luthers Anhänger druckten Flugblätter.","Only Luther's followers printed flysheets.",False,"Auch Gegner druckten Blätter.","Opponents printed sheets too."),
  ("Das Blatt zeigt, wie Luther wirklich aussah und lebte.","The sheet shows how Luther really looked and lived.",False,"Ein Flugblatt zeichnet ein Bild nach eigenem Willen.","A flysheet draws a picture as it wants."),
  ("Flugblätter durften nur der Kaiser drucken lassen.","Only the emperor was allowed to have flysheets printed.",False,"Drucker konnten sie billig herstellen.","Printers could make them cheaply.")],
  "Ein Flugblatt will überzeugen. Es zeigt eine Sicht.","A flysheet wants to convince. It shows a view."),
 choice("multiple-choice","ausbreitung-gruende","Was half der Reformation, sich auszubreiten? Wähle alle.","What helped the Reformation to spread? Choose all.",[
  ("Billige Drucke, die man auch laut vorlesen konnte","Cheap prints that could also be read aloud",True,"So erreichten sie auch Menschen, die nicht lesen konnten.","So they also reached people who could not read."),
  ("Fürsten, die selbst über die Kirche im Land bestimmen wollten","Princes who wanted to decide about the Church in their land",True,"Sie schützten die Lehre oder führten sie ein.","They protected the teaching or introduced it."),
  ("Ein Befehl des Kaisers, überall Luthers Lehre einzuführen","An order of the emperor to introduce Luther's teaching everywhere",False,"Der Kaiser war gegen Luther.","The emperor was against Luther."),
  ("Städte, in denen Händler Neuigkeiten weitertrugen","Towns where traders carried news on",True,"Märkte und Städte waren Orte der Neuigkeiten.","Markets and towns were places of news.")],
  "Druck, Fürsten und Städte wirkten zusammen.","Printing, princes and towns worked together."),
 match("begriffe-ausbreitung","Ordne zu.","Match.",[
  (("Protestanten","Protestants"),("Anhänger der Lehre, die 1529 in Speyer protestierten","Followers of the teaching who protested at Speyer in 1529")),
  (("Konfession","Denomination"),("Glaubensrichtung mit eigener Lehre und eigenem Gottesdienst","Faith with its own teaching and its own service")),
  (("Flugblatt","Flysheet"),("Einzelnes Blatt mit Bild und kurzem Text, das überzeugen soll","Single sheet with picture and short text meant to convince"))],
  "Diese Wörter brauchst du im nächsten Kapitel.","You need these words in the next chapter.",
  [("Tagebuch eines Mönchs, das nie gedruckt wurde","Diary of a monk that was never printed")]),
 order("weg-des-blattes","Ordne den Weg eines Flugblatts.","Put the path of a flysheet in order.",[
  ("Ein Maler zeichnet das Bild.","A painter draws the picture."),("Der Drucker druckt viele Blätter.","The printer prints many sheets."),
  ("Händler tragen sie in die Städte.","Traders carry them to the towns."),("Jemand liest es im Wirtshaus laut vor.","Someone reads it aloud in the inn.")],
  "So kamen Bild und Text zu Menschen, die nicht lesen konnten.","That is how picture and text reached people who could not read."),
 choice("single-choice","karte-lesen","Auf der Karte sind 1530 Sachsen und Hessen lutherisch, Bayern katholisch. Was folgt?","On the map in 1530 Saxony and Hesse are Lutheran, Bavaria Catholic. What follows?",[
  ("Der Glaube hing schon jetzt davon ab, welcher Fürst ein Gebiet regierte.","Faith already depended on which prince ruled an area.",True,"Die Fürsten bestimmten die Kirche im Land.","The princes decided the Church in the land."),
  ("Die Menschen konnten ihre Konfession frei wählen.","People could choose their denomination freely.",False,"Das kam erst viel später.","That came much later."),
  ("Der Kaiser hatte die Konfessionen im Reich festgelegt.","The emperor had fixed the denominations in the Empire.",False,"Er bekämpfte die neue Lehre.","He fought the new teaching."),
  ("Katholiken und Lutheraner wohnten überall gemischt.","Catholics and Lutherans lived mixed everywhere.",False,"Die Karte zeigt zusammenhängende Gebiete.","The map shows connected areas.")],
  "Aus der Karte liest man: Die Konfession folgte dem Landesherrn.","From the map you read: the denomination followed the ruler.")]))
