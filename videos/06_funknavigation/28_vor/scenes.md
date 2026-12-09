# 28 · VOR

Quelle: [TSF Kapitel 6](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/06_funknavigation.tex) · Eigenständiges Lehrskript.

## 28_01 — Radials: Richtungen von der Station weg

Duration: 77
Visual: e28_radials
### Animation

Kompassrose um die VOR-Station mit magnetisch Nord; Radials als Strahlen, Radial 090 nach Osten und 270 nach Westen hervorgehoben. Ein Flugzeug auf dem 090-Radial fliegt mit Kurs 270 zur Station und dreht anschließend auf der Stelle: Das Radial bleibt gleich.

### Voice-over

Das VHF Omnidirectional Range, kurz VOR oder Drehfunkfeuer, liefert keine relative Peilung wie das NDB, sondern sogenannte Radials. Ein Radial ist eine Halbgerade, die an der Bodenstation beginnt und von ihr weg verläuft. Die Richtung wird magnetisch angegeben, bezogen auf magnetisch Nord. Das Radial null neun null zeigt also von der Station nach Osten, das Radial zwei sieben null nach Westen. Achtung, ein klassischer Denkfehler: Wer sich auf dem Radial null neun null befindet, steht östlich der Station. Will dieses Flugzeug zur Station fliegen, muss es nach Westen fliegen, also mit Kurs zwei sieben null. Das Radial beschreibt den Ort relativ zur Station, nicht automatisch den Kurs, den ihr fliegt. Ein großer Vorteil gegenüber dem NDB: Das Radial hängt nicht vom Steuerkurs des Flugzeugs ab. Egal, wohin die Nase zeigt, ihr steht auf demselben Radial.

## 28_02 — Das Leuchtturmprinzip

Duration: 65
Visual: e28_lighthouse
### Animation

Rotierender Lichtstrahl um die Station; bei jedem Norddurchgang ein Rundumblitz. Ein Beobachter im Osten misst die Zeit zwischen Blitz und Strahl; ein Winkelbogen wächst bis 90°, auf einer Zeitachse wird Δt = T/4 markiert.

### Voice-over

Wie erfährt ein Empfänger, auf welchem Radial er steht? Die Vorlesung nutzt ein anschauliches Bild: einen Leuchtturm. Sein Lichtstrahl rotiert gleichmäßig. Jedes Mal, wenn der Strahl genau nach Norden zeigt, leuchtet zusätzlich ein Blitz in alle Richtungen auf. Das ist das Bezugssignal. Ein Beobachter irgendwo in der Umgebung sieht zuerst den Blitz und etwas später den Strahl. Je weiter er im Uhrzeigersinn von Norden entfernt steht, desto länger dauert es. Braucht der Strahl für eine volle Umdrehung die Zeit T, dann gilt für den Winkel: Zeitunterschied durch T mal dreihundertsechzig Grad. Ein Viertel der Umlaufzeit bedeutet also neunzig Grad, der Beobachter steht östlich. Genau dieses Prinzip steckt im VOR, nur elektronisch statt optisch.

## 28_03 — Zwei Signale, eine Phasendifferenz

Duration: 69
Visual: e28_phase
### Animation

Zwei 30-Hz-Sinuskurven untereinander (Referenz und richtungsabhängig); oben links wandert ein Empfänger um die Station, die variable Kurve verschiebt sich mit, die Phasendifferenz wird als Pfeil und Zahlenwert angezeigt. Schematisch.

### Voice-over

Beim elektronischen VOR übernehmen zwei Signale mit je dreißig Hertz die Rolle von Blitz und Strahl. Das erste ist das Referenzsignal. Seine Phase ist in allen Richtungen gleich, wie der Rundumblitz. Das zweite ist das richtungsabhängige Signal. Seine Phase hängt davon ab, in welcher Richtung der Empfänger von der Station aus steht, wie beim rotierenden Strahl. Der Empfänger vergleicht beide Signale und misst ihre Phasendifferenz Delta Phi. Diese Phasendifferenz legt das Radial fest. Wandert der Empfänger um die Station herum, verschiebt sich die variable Kurve gegenüber der Referenz. Nach einem vollen Umlauf ist die Verschiebung wieder bei null angekommen. Eine volle Periode von dreihundertsechzig Grad Phase entspricht also dreihundertsechzig Grad Richtung. Die gezeichneten Kurven sind schematisch und zeigen keine konkrete Sendersignalform.

## 28_04 — Hilfsträger, Kennung und Kenndaten

Duration: 71
Visual: e28_signal
### Animation

Schematische Frequenzachse des Modulationsinhalts: 30-Hz-Anteil, 1020-Hz-Kennung und 9,96-kHz-Hilfsträger, der zwischen 9,48 und 10,44 kHz pendelt. Rechts die Kenndatentabelle.

### Voice-over

Wie werden die beiden Dreißig-Hertz-Signale übertragen, ohne sich zu vermischen? Eines der beiden wird über einen Hilfsträger mit neun Komma neun sechs Kilohertz übertragen. Dieser Hilfsträger ist frequenzmoduliert: Seine Momentanfrequenz schwankt durch die Dreißig-Hertz-Modulation zwischen neun Komma vier acht und zehn Komma vier vier Kilohertz. Das sind plus minus vierhundertachtzig Hertz um die Mittenfrequenz. Dazu kommt ein Ton mit tausendzwanzig Hertz. Er trägt die Kennung, mit der die Station akustisch identifiziert wird. Zu den Kenndaten: VOR sendet im UKW-Bereich von hundertacht bis hundertsiebzehn Komma neun sieben fünf Megahertz, im Raster von fünfzig Kilohertz. Die Sendeleistung beträgt etwa hundert Watt. Das Modulationsprinzip ist Amplitudenmodulation mit frequenzmoduliertem Hilfsträger. Die Polarisation ist horizontal, also anders als beim NDB. Die Vorlesung nennt eine Reichweite von fünfundzwanzig bis hundertdreißig Seemeilen.

## 28_05 — OBS, CDI und TO/FROM

Duration: 74
Visual: e28_cdi
### Animation

Links Karte mit VOR und gewählter Kurslinie 000; ein Flugzeug liegt östlich der Linie, korrigiert nach links und überfliegt dann die Station. Rechts ein CDI, dessen Nadel mitwandert, und eine TO/FROM-Anzeige, die beim Überflug umschaltet.

### Voice-over

Im Cockpit stellt ihr den gewünschten Kurs am Omni Bearing Selector ein, kurz OBS. Der Course Deviation Indicator, kurz CDI, zeigt dann die seitliche Abweichung von dieser Kurslinie. Die Nadel zeigt, ob die gewählte Kurslinie links oder rechts von der tatsächlichen Flugzeugposition liegt. Hier haben wir Kurs null null null eingestellt und fliegen nach Norden auf die Station zu, liegen aber etwas zu weit östlich. Die Kurslinie liegt links von uns, also steht die Nadel links. Wir korrigieren nach links, die Nadel wandert zur Mitte. Zusätzlich zeigt die Anzeige TO oder FROM. TO bedeutet: Der gewählte Kurs führt zur Station hin. FROM bedeutet: Er führt von der Station weg. Wenn wir die Station überfliegen, springt die Anzeige von TO auf FROM, obwohl wir den Kurs gar nicht geändert haben.

## 28_06 — Schweigekegel und Fehler

Duration: 58
Visual: e28_cone
### Animation

Seitenansicht: VOR mit schmalem Schweigekegel (etwa 12°), der mit der Höhe breiter wird; ein Flugzeug überfliegt die Station und am kleinen Instrument erscheint die rote Warnflagge. Rechts die Fehlerliste.

### Voice-over

Wie beim NDB gibt es auch über dem VOR einen Schweigekegel. Die Vorlesung nennt eine Kegelöffnung von ungefähr zwölf Grad. Das ist deutlich schmaler als beim NDB. Trotzdem gilt: Je höher ihr fliegt, desto breiter ist der Kegel auf eurer Flughöhe. In großer Höhe umfasst er mehrere Seemeilen Durchmesser. Im Schweigekegel ist keine zuverlässige Richtungsinformation verfügbar. Das Instrument zeigt das mit einer roten Warnflagge an. Daneben nennt die Vorlesung drei Fehlergruppen: Mehrwegeausbreitung, bei der reflektierte Signale das direkte Signal überlagern; Phasenfehler im Empfänger, denn die ganze Richtungsinformation steckt ja in einer Phasenmessung; und Bedienfehler, zum Beispiel eine falsch eingestellte Kurslinie am OBS.

## 28_07 — Kontrollfrage: Radial oder Peilung?

Duration: 67
Visual: e28_quiz
### Animation

Zwei Fragen mit Denkpause und Lösung: Unterschied Radial/NDB-Peilung; OBS-Einstellung und TO/FROM auf dem Radial 270.

### Voice-over

Zwei Kontrollfragen. Erstens: Was unterscheidet ein VOR-Radial von einer NDB-Peilung? Denkt kurz nach. Die NDB-Peilung wird relativ zur Flugzeuglängsachse gemessen und ändert sich, sobald das Flugzeug dreht. Ein Radial ist dagegen magnetisch referenziert und an der Station festgemacht; es hängt nicht vom Steuerkurs ab. Zweitens: Ein Flugzeug befindet sich auf dem Radial zwei sieben null und will direkt zur Station. Welchen Kurs stellt es am OBS ein, und was zeigt TO/FROM? Das Radial zwei sieben null liegt westlich der Station. Zur Station geht es also nach Osten, mit Kurs null neun null, und die Anzeige zeigt TO. Nach dem Überflug zeigt sie FROM, und ihr fliegt dann auf dem Radial null neun null von der Station weg.

## 28_08 — Nächste Folge: DME

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Nächstes Mal messen wir mit Doppelimpulsen die Entfernung zur Station und klären, warum die Anzeige direkt über der Station nicht null wird.
