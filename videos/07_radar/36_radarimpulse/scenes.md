# 36 · Radarimpulse

Quelle: [TSF Kapitel 7](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/07_radar_primaer.tex) · Eigenständiges Lehrskript.

## 36_01 — Pulsfolgefrequenz und Wiederholintervall

Duration: 64
Visual: e36_prf

### Animation

Zeitachse mit regelmäßigen Sendepulsen und je einem Echo; Klammer für das Wiederholintervall T_PR. Rechts PRF, PRI, Kehrwertbeziehung und die Low-PRF-Grenzen 0,1 und 10 kHz.

### Voice-over

Ein Radar sendet nicht nur einen einzigen Impuls, sondern eine regelmäßige Folge. In der einfachsten Betriebsart wiederholt es die Pulse mit einer festen Pulsfolgefrequenz, englisch Pulse Repetition Frequency, kurz P R F, mit dem Formelzeichen f P R. Der zeitliche Abstand zwischen zwei Sendepulsen ist das Pulse Repetition Interval, kurz P R I, mit dem Symbol T P R. Es ist einfach der Kehrwert der Pulsfolgefrequenz. Als Bereich für Low-PRF nennt die Vorlesung Pulsfolgefrequenzen von null Komma eins bis zehn Kilohertz. Zehn Kilohertz bedeuten zehntausend Pulse pro Sekunde, also ein Wiederholintervall von hundert Mikrosekunden. Bei null Komma eins Kilohertz sind es zehn Millisekunden. Zwischen zwei Sendepulsen hört das Radar auf die Echos.

## 36_02 — Eindeutige Reichweite

Duration: 71
Visual: e36_unambiguous

### Animation

Zeitachse mit zwei Sendepulsen; das Empfangsfenster zwischen ihnen wird hervorgehoben, ein Echo wandert bis an sein Ende. Rechts Herleitung R_eindeutig = cT_PR/2 = c/(2f_PR) und die Werte für 10 kHz und 0,1 kHz.

### Voice-over

Wie weit darf ein Ziel höchstens entfernt sein, damit wir sein Echo eindeutig zuordnen können? Das Echo muss zurück sein, bevor der nächste Puls gesendet wird. Die längste Laufzeit, die wir eindeutig messen können, ist also das Wiederholintervall T P R. Setzen wir das in die Entfernungsformel ein, erhalten wir die eindeutige Reichweite: R eindeutig gleich c mal T P R durch zwei. Mit T P R gleich eins durch f P R wird daraus c durch zwei f P R. Eine hohe Pulsfolgefrequenz bedeutet also eine kleine eindeutige Reichweite. Rechnen wir die Grenzen des Low-PRF-Bereichs durch. Bei zehn Kilohertz ist T P R hundert Mikrosekunden, die eindeutige Reichweite beträgt fünfzehn Kilometer. Bei null Komma eins Kilohertz sind es zehn Millisekunden und eintausendfünfhundert Kilometer.

## 36_03 — Überreichweitenechos

Duration: 63
Visual: e36_second_trip

### Animation

Drei Sendepulse; das Echo des ersten Pulses trifft erst nach dem zweiten Puls ein. Ein grüner Bogen zeigt die wahre Laufzeit, ein pinker die scheinbare Laufzeit ab dem letzten Puls. Rechts die Folgerungen.

### Voice-over

Was passiert, wenn ein Ziel weiter entfernt ist als die eindeutige Reichweite? Sein Echo trifft erst ein, nachdem schon der nächste Puls gesendet wurde. Solche Echos heißen Überreichweitenechos. Das Radar weiß nicht, zu welchem Sendepuls das Echo gehört. Ordnet es das Echo dem letzten Puls zu, misst es eine viel zu kurze Laufzeit. Das Ziel erscheint dann nah, obwohl es tatsächlich weit entfernt ist. Stammt das Echo vom vorletzten Puls, ist die angezeigte Entfernung um genau die eindeutige Reichweite zu klein. Die Vorlesung hält fest: Ohne zusätzliche Entfernungsentflechtung können solche Echos einem falschen Sendezeitpunkt zugeordnet werden. Bei der Auslegung eines Radars muss man deshalb Pulsfolgefrequenz und gewünschte Reichweite aufeinander abstimmen.

## 36_04 — Pulsdauer und radiale Auflösung

Duration: 74
Visual: e36_radial

### Animation

Oben eine Entfernungsachse mit Pulslänge l = cτ und zwei Zielen im Abstand ΔR; das zweite Ziel wandert nach hinten. Unten die beiden Echos auf der Zeitachse: Sie überlappen, bis der Abstand c·τ/2 erreicht ist. Rechts die Herleitung.

### Voice-over

Neben dem Abstand der Pulse spielt ihre Dauer eine Rolle. Ein Puls mit der Dauer Tau i ist im Raum ein Wellenzug mit der geometrischen Pulslänge l i gleich c mal Tau i. Bei einer Mikrosekunde sind das etwa dreihundert Meter. Nehmen wir zwei Ziele, die in Blickrichtung hintereinander liegen, mit dem Abstand Delta R. Das Echo des hinteren Ziels muss den zusätzlichen Abstand zweimal zurücklegen, hin und zurück. Es kommt also um zwei Delta R durch c später an. Die beiden Echos überlappen sich zeitlich, solange diese Verzögerung kleiner ist als die Pulsdauer. Getrennt erkennbar sind die Ziele erst, wenn zwei Delta R mindestens c mal Tau ist. Daraus folgt die radiale Auflösung: R min radial gleich l i durch zwei, gleich c mal Tau i durch zwei.

## 36_05 — Beispiel mit einer Mikrosekunde

Duration: 61
Visual: e36_res_example

### Animation

Zwei Zeitachsen untereinander: Bei 100 m Abstand verschmelzen die Echos zu einem verlängerten Echo, bei 200 m entstehen zwei getrennte Echos. Rechts τ = 1 µs, l ≈ 300 m, Schwelle 150 m.

### Voice-over

Die Vorlesung rechnet ein Beispiel mit einem Impuls von einer Mikrosekunde Dauer. Die räumliche Pulslänge beträgt dann etwa dreihundert Meter, die Trennschwelle c mal Tau durch zwei also rund hundertfünfzig Meter. Zwei Flugzeuge, die in Blickrichtung nur etwa hundert Meter auseinander liegen, lassen sich damit radial nicht sauber auflösen. Ihre Echos verschmelzen zu einem einzigen, verlängerten Echo. Bei einem Abstand von etwa zweihundert Metern liegt der Abstand über der Schwelle, und es erscheinen zwei getrennte Echos. Beachtet: Diese Aussage betrifft nur den radialen Abstand, also den Abstand entlang der Blickrichtung. Für Flugzeuge, die nebeneinander fliegen, gilt eine andere Grenze. Die schauen wir uns als Nächstes an.

## 36_06 — Laterale Auflösung

Duration: 61
Visual: e36_lateral

### Animation

Radarkeule mit Halbwertsbreite Θ; Kreisbögen in R und 2R zeigen, wie die Strahlbreite quer zur Blickrichtung wächst. Ein Zielpaar mit festem Abstand ist nah trennbar und fern nicht. Rechts die Formel.

### Voice-over

Liegen zwei Ziele in gleicher Entfernung nebeneinander, hilft die Pulsdauer nicht weiter. Hier entscheidet die Strahlbreite der Antenne. Die Vorlesung verwendet die Halbwertsbreite Theta, also den Winkelbereich, in dem die Antenne mindestens die halbe Leistung abstrahlt. In der Entfernung R überdeckt dieser Winkel einen Kreisbogen. Seine Länge ist der Kreisumfang zwei Pi R mal dem Anteil Theta durch dreihundertsechzig Grad. Das ist die laterale Auflösung, auch Winkelauflösung genannt. Ziele, die enger beieinander liegen, befinden sich gleichzeitig im Strahl und verschmelzen zu einem Echo. Je größer die Entfernung oder die Strahlbreite, desto größer muss der Abstand quer zur Blickrichtung sein. Bei doppelter Entfernung verdoppelt sich die geforderte Trennung.

## 36_07 — Trefferzahl pro Antennenumdrehung

Duration: 79
Visual: e36_hits

### Animation

Draufsicht: Ein Strahlkegel rotiert um das Radar und überstreicht ein Flugzeug; während des Überstreichens erscheinen einzelne Treffer. Rechts Herleitung von t_Θ = Θ/(6n) s und z_i = f_PR·Θ/(6n).

### Voice-over

Ein rotierendes Rundsichtradar beleuchtet ein Ziel bei jedem Umlauf nur kurz. Wie viele Pulse treffen es dabei? Die Antenne dreht sich mit n Umdrehungen pro Minute. Eine Umdrehung dauert also sechzig Sekunden durch n. Das Ziel bleibt im Strahl, solange die Antenne den Winkel Theta überstreicht. Das ist der Anteil Theta durch dreihundertsechzig Grad einer Umdrehung. Damit ist die Beleuchtungszeit t Theta gleich sechzig Sekunden durch dreihundertsechzig Grad mal n, mal Theta. Gekürzt sind das Theta durch sechs n Sekunden, mit Theta in Grad. In dieser Zeit sendet das Radar mit der Pulsfolgefrequenz f P R. Die Trefferzahl ist also z i gleich f P R mal Theta durch sechs n. Je mehr Treffer, desto größer ist die Chance, das Ziel zu erkennen. Eine schnellere Drehung verringert die Trefferzahl, eine höhere Pulsfolgefrequenz oder ein breiterer Strahl erhöht sie.

## 36_08 — Pulskompression

Duration: 77
Visual: e36_compression

### Animation

Drei kleine Frequenz-Zeit-Diagramme: lineare FM (Chirp), nichtlineare FM, Phasenmodulation mit +1/−1. Unten ein langer Chirp, der durch ein Empfangsfilter zu einem kurzen Echo komprimiert wird.

### Voice-over

Hier steckt ein Zielkonflikt. Ein langer Impuls transportiert viel Energie und liefert damit ein kräftiges Echo. Ohne weitere Verarbeitung verschlechtert er aber die Entfernungsauflösung, denn die hängt ja von c mal Tau durch zwei ab. Die Lösung heißt Pulskompression. Der lange Sendeimpuls wird dafür in seinem Inneren moduliert. Die Vorlesung unterscheidet drei Prinzipien. Bei der linearen Frequenzmodulation steigt die Momentanfrequenz während des Impulses gleichmäßig an. Man nennt das einen Chirp. Bei der nichtlinearen Frequenzmodulation ändert sich die Frequenz nicht mit konstanter Steigung, die Frequenzkurve ist gekrümmt. Bei der Phasenmodulation besteht der Impuls aus Abschnitten mit unterschiedlicher Phasenlage, beschrieben durch die Vorzeichen plus eins und minus eins. Ein passendes Empfangsfilter erkennt dieses Muster und komprimiert das lange Echo zu einem kurzen Zeit-Echo. So nutzt man die Energie des langen Impulses und erhält trotzdem eine gute Auflösung.

## 36_09 — Kontrollfragen

Duration: 53
Visual: e36_quiz

### Animation

Drei Fragen (PRF 10 kHz, τ = 1 µs, doppelte Drehzahl), Denkpause, dann die Lösungen 15 km, 150 m und halbe Trefferzahl.

### Voice-over

Zum Abschluss drei Kontrollfragen. Erstens: Ein Radar arbeitet mit einer Pulsfolgefrequenz von zehn Kilohertz. Wie groß ist die eindeutige Reichweite? Zweitens: Wie groß ist die radiale Auflösung bei einer Pulsdauer von einer Mikrosekunde? Drittens: Was passiert mit der Trefferzahl, wenn sich die Antenne doppelt so schnell dreht? Haltet an und überlegt. Die Lösungen: Die eindeutige Reichweite beträgt c durch zwei f P R, also fünfzehn Kilometer. Die radiale Auflösung ist c mal Tau durch zwei, rund hundertfünfzig Meter. Und bei doppelter Drehzahl n halbiert sich die Trefferzahl, weil n im Nenner steht.

## 36_10 — Nächste Folge: Die Radargleichung

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Als Nächstes verfolgen wir die Energie eines Radarimpulses auf ihrem Weg und sehen, warum bei doppelter Entfernung nur ein Sechzehntel zurückkommt.
