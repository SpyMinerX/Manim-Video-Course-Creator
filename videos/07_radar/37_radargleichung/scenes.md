# 37 · Die Radargleichung

Quelle: [TSF Kapitel 7](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/07_radar_primaer.tex) · Eigenständiges Lehrskript.

## 37_01 — Der isotrope Strahler

Duration: 57
Visual: e37_isotropic

### Animation

Punktquelle mit sich ausbreitenden Kugelwellen (im Schnitt als Kreise). Kreise bei R und 2R; derselbe Raumwinkel deckt bei 2R die vierfache Fläche. Rechts S_iso = P_TX/(4πR²).

### Voice-over

Wie stark ist das Echo, das zum Radar zurückkommt? Um das zu beantworten, verfolgen wir die Leistung Schritt für Schritt. Wir beginnen mit einem gedachten isotropen Strahler. Er strahlt die Sendeleistung P T X gleichmäßig in alle Richtungen ab. In der Entfernung R verteilt sich diese Leistung auf eine Kugeloberfläche. Deren Fläche ist vier Pi R Quadrat. Die Leistungsflussdichte, also die Leistung pro Fläche, ist deshalb S iso gleich P T X durch vier Pi R Quadrat. Verdoppeln wir die Entfernung, wird die Kugeloberfläche viermal so groß, und die Leistungsflussdichte sinkt auf ein Viertel. Das ist das bekannte Abstandsquadratgesetz.

## 37_02 — Antennengewinn

Duration: 54
Visual: e37_gain

### Animation

Der gestrichelte Kreis des isotropen Strahlers verformt sich zur gerichteten Antennenkeule, die auf ein Ziel zeigt. Rechts der Gewinn G_S und S_SRE = G_S·P_TX/(4πR²).

### Voice-over

Ein Radar strahlt aber nicht in alle Richtungen gleich, sondern bündelt seine Leistung mit einer gerichteten Antenne. Das beschreibt der Antennengewinn G S der Sendeantenne. Er gibt an, um welchen Faktor die Leistungsdichte in Hauptstrahlrichtung größer ist als beim isotropen Strahler mit gleicher Sendeleistung. Damit erhalten wir die Leistungsflussdichte am Ziel: S S R E gleich G S mal P T X durch vier Pi R Quadrat. Die Abhängigkeit von der Entfernung ändert sich dadurch nicht. Auch der gebündelte Strahl wird mit der Entfernung breiter, und die Leistungsdichte fällt weiter mit eins durch R Quadrat.

## 37_03 — Der Rückstreuquerschnitt

Duration: 50
Visual: e37_rcs

### Animation

Parallele Pfeile treffen auf ein Flugzeug; daneben ein gestricheltes Quadrat σ als äquivalente Fläche, von der Kreiswellen ausgehen. Rechts P_Target = σ·S_SRE und der Hinweis, dass σ nicht die Silhouette ist.

### Voice-over

Am Ziel trifft diese Leistungsdichte auf das Flugzeug. Wie viel davon wird zurückgestreut? Dafür führt man den Radar-Rückstreuquerschnitt Sigma ein. Man tut so, als hätte das Ziel eine Fläche Sigma, die die einfallende Leistung auffängt und gleichmäßig in alle Richtungen wieder abstrahlt. Die zurückgestreute äquivalente Leistung ist dann P Target gleich Sigma mal S S R E. Wichtig: Sigma ist eine äquivalente Rückstrahlfläche. Sie ist nicht unbedingt gleich der geometrischen Silhouette des Ziels. Eine kleine, günstig ausgerichtete Fläche kann viel stärker zurückstrahlen als eine große, ungünstig geneigte.

## 37_04 — Rückstrahlflächen im Vergleich

Duration: 58
Visual: e37_rcs_table

### Animation

Oben Metallkugel (πa²) und Metallplatte (σ_max = 4πA²/λ², σ_min ≈ 0). Unten wachsen Balken auf einer logarithmischen Achse für Sport-, Business-, Großraum- und Kampfflugzeug. Hinweis „historische Vergleichswerte“.

### Voice-over

Die Vorlesung gibt dazu eine vereinfachte Modellübersicht. Eine Metallkugel mit dem Radius a hat den Rückstreuquerschnitt Pi a Quadrat. Bei einer ebenen Metallplatte mit der Fläche A hängt alles von der Ausrichtung ab. Senkrecht angestrahlt erreicht sie maximal vier Pi A Quadrat durch Lambda Quadrat, schräg angestrahlt fast null. Für Flugzeuge nennt die Übersicht mittlere Werte. Sportflugzeuge liegen bei etwa fünf bis zehn Quadratmetern, Businessjets bei zehn bis zwanzig, Großraumflugzeuge bei zwanzig bis hundert und Kampfflugzeuge bei nur null Komma drei bis fünf Quadratmetern. Versteht diese Zahlen als historische Vergleichswerte. In der Praxis schwanken sie stark mit Frequenz, Ausrichtung und Objektgeometrie.

## 37_05 — Der Rückweg

Duration: 72
Visual: e37_return

### Animation

Radar links, Ziel rechts. Hinweg als gebündelter Strahl, Rückweg als Kugelwelle vom Ziel; beide Wege tragen den Faktor 1/(4πR²). Rechts Schritt für Schritt die Leistungsdichte S_rück mit Verlustfaktor L(f).

### Voice-over

Jetzt kommt der entscheidende Schritt. Das Ziel strahlt die Leistung P Target wieder ab, und das Echo breitet sich näherungsweise wieder kugelförmig aus. Auf dem Rückweg zum Radar verteilt es sich also erneut auf eine Kugeloberfläche vier Pi R Quadrat. Die Leistungsdichte am Radar ist daher P Target durch vier Pi R Quadrat. Setzen wir P Target ein, steht im Nenner zweimal vier Pi R Quadrat, also vier Pi R Quadrat zum Quadrat. Dazu kommt ein Verlustfaktor L von f, der zusätzliche Ausbreitungsverluste beschreibt. Das Ergebnis ist die Leistungsdichte des Echos: S rück gleich Sigma G S P T X durch vier Pi R Quadrat zum Quadrat, mal eins durch L von f. Hin- und Rückweg schwächen das Signal also jeweils mit R hoch minus zwei.

## 37_06 — Effektive Apertur und Radargleichung

Duration: 84
Visual: e37_equation

### Animation

Antenne mit effektiver Aperturfläche fängt einfallende Pfeile auf. Rechts P_RX = S_rück·A_eff, A_eff = G_Eλ²/(4π), G_E = G_S = G und die eingerahmte Radargleichung; die drei Faktoren 4π leuchten nacheinander auf.

### Voice-over

Am Radar fängt die Antenne einen Teil dieser Leistungsdichte auf. Maßgeblich ist ihre effektive Aperturfläche A eff. Die Empfangsleistung ist P R X gleich S rück mal A eff. Die effektive Fläche hängt mit dem Empfangsgewinn G E und der Wellenlänge Lambda zusammen: A eff gleich G E Lambda Quadrat durch vier Pi. In der Vorlesung benutzt das Radar dieselbe Antenne zum Senden und Empfangen, also ist G E gleich G S gleich G. Setzen wir alles ein. Im Zähler stehen P T X, G Quadrat, Lambda Quadrat und Sigma. Im Nenner sammeln sich zweimal vier Pi aus den Kugelflächen und ein weiteres vier Pi aus der Apertur, zusammen vier Pi hoch drei, außerdem R hoch vier und der Verlustfaktor. Das ist die Radargleichung: P R X gleich P T X G Quadrat Lambda Quadrat Sigma durch vier Pi hoch drei R hoch vier L von f.

## 37_07 — Was R hoch minus vier bedeutet

Duration: 65
Visual: e37_r4

### Animation

Diagramm der relativen Empfangsleistung über der relativen Entfernung: R⁻⁴-Kurve und zum Vergleich R⁻²-Kurve; Markierungen bei 2R mit 1/4 und 1/16. Rechts die Folgerungen.

### Voice-over

Was bedeutet diese Gleichung praktisch? Bei sonst konstanten Größen nimmt die Empfangsleistung mit R hoch minus vier ab. Verdoppelt sich die Entfernung, kommt nur noch ein Sechzehntel der Leistung an. Bei zehnfacher Entfernung ist es ein Zehntausendstel. Wer die Reichweite verdoppeln will, braucht bei sonst gleichen Größen also die sechzehnfache Sendeleistung. Zum Vergleich ist eine Kurve mit R hoch minus zwei eingezeichnet. So fällt die Leistung, wenn das Signal nur einen Weg zurücklegen muss, wie bei der aktiven Antwort eines Transponders, die wir beim Sekundärradar kennenlernen. Die Gleichung verknüpft Sendeleistung, Wellenlänge, Antennengewinn, Entfernung, Rückstreuquerschnitt und Ausbreitungsverluste. Ob ein Ziel erkannt wird, entscheidet am Ende, ob sich sein Echo noch deutlich vom Rauschen abhebt.

## 37_08 — Praxisbeispiel: ECR 90

Duration: 66
Visual: e37_ecr90

### Animation

Schematischer Bug eines Kampfflugzeugs mit Radarantenne; daneben eine Welle mit λ ≈ 3 cm im Vergleich zum Antennendurchmesser. Rechts Kenndaten und die Probe c/λ = 10 GHz.

### Voice-over

Ein luftgestütztes Praxisbeispiel aus der Vorlesung ist das E C R neunzig des Eurofighter zweitausend. Es wird als Multimode-Dopplerradar der dritten Generation im I-J-Band beschrieben. Seine Grundkonstruktion beruht auf der Technologie des Blue Vixen. Die Wellenlänge liegt bei etwa drei Zentimetern, der Frequenzbereich bei ungefähr acht bis zwölf Gigahertz. Das passt zusammen: c durch drei Zentimeter ergibt zehn Gigahertz. Hier seht ihr zwei Ideen dieses Kapitels in der Praxis. Die Pulskompression erlaubt eine relativ geringe Pulsleistung bei erhöhter durchschnittlicher Leistung und damit eine günstige Kombination aus Reichweite und Entfernungsauflösung. Und weil die Apertur im Verhältnis zur Wellenlänge groß ist, erreicht auch eine relativ kleine Bordantenne eine gute Winkelgenauigkeit. Die Zeichnung ist schematisch und nicht maßstäblich.

## 37_09 — Kontrollfrage

Duration: 49
Visual: e37_quiz

### Animation

Aufgabe „Entfernung verdoppelt“, Denkpause, dann 1/16, Faktor 16 bei der Sendeleistung und Bonusfrage zum doppelten σ.

### Voice-over

Kontrollfrage: Ein Ziel entfernt sich auf die doppelte Entfernung, alle anderen Größen bleiben gleich. Auf welchen Anteil sinkt die Empfangsleistung? Und um welchen Faktor müsste man die Sendeleistung erhöhen, um wieder dieselbe Empfangsleistung zu erhalten? Haltet an und rechnet. Wegen R hoch minus vier sinkt die Empfangsleistung auf ein Sechzehntel. Um das auszugleichen, braucht man die sechzehnfache Sendeleistung, denn P R X ist proportional zu P T X. Bonusfrage: Was bringt ein doppelt so großer Rückstreuquerschnitt? Die doppelte Empfangsleistung, denn Sigma steht linear im Zähler.

## 37_10 — Nächste Folge: Sekundärradar – Mode A und C

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Beim nächsten Mal antwortet das Flugzeug selbst: Wir entschlüsseln, wie ein Transponder mit wenigen Pulsen Kennung und Flughöhe zur Bodenstation funkt.
