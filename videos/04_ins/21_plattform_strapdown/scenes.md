# 21 · Plattform- und Strapdown-INS

Quelle: [TSF Kapitel 4](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/04_ins_plattform.tex) · Eigenständiges Lehrskript.

## 21_01 — Zwei Bauweisen

Duration: 53
Visual: ins_plat_compare

### Animation

Links kardanische Plattform: Rahmen kippen mit dem Flugzeug, die Platte mit N- und E-Pfeil bleibt waagerecht. Rechts Flugzeugsilhouette mit fest eingebautem Sensor; beim Kippen neigen sich die Achsen x_B und z_B mit.

### Voice-over

Bei der Konstruktion eines INS gibt es zwei grundlegende Möglichkeiten. Links die stabilisierte Plattform: Kardanrahmen halten die Beschleunigungsmesser horizontal. So wird in den horizontalen Kanälen möglichst keine Erdschwere mitgemessen. Neigt sich das Flugzeug, regeln die Rahmen die Sensorlage nach. Rechts das Strap-down-System, wörtlich festgeschnallt. Hier sind die Sensoren fest mit dem Flugzeug verbunden. Neigt sich das Flugzeug, neigen sich die Sensorachsen mit. Die Kippung gegenüber der Erdbeschleunigung wird dann durch die fortlaufende Lageberechnung kompensiert, also mit genau der Drehmatrix aus Folge neunzehn. Kurz gesagt: Die Plattform stabilisiert mechanisch, das Strap-down-System transformiert numerisch.

## 21_02 — Drei Herausforderungen der Plattform

Duration: 52
Visual: ins_plat_challenges

### Animation

Erdkreis (schematisch); ein Flugzeug wandert über die Oberfläche, an jedem Ort zeigt ein Lotpfeil zum Mittelpunkt. Danach dreht sich die Erde, ein fester Ort samt Lotpfeil wandert mit. Rechts drei nummerierte Punkte.

### Voice-over

Eine mechanisch stabilisierte Plattform muss drei konstruktive Herausforderungen lösen. Erstens die mechanische Isolierung der Sensorplattform von den Bewegungen des Flugzeugs. Zweitens ändert sich die Lotrichtung, wenn das Flugzeug über die gekrümmte Erdoberfläche fliegt. Seht ihr die Pfeile? An jedem Ort zeigt unten in eine andere Richtung. Drittens dreht sich die Erde, und dadurch ändert sich auch an einem festen Ort die lokale Lotrichtung mit der Zeit. Damit eine genaue Messung möglich ist, müssen die Bewegungen der Plattform fortlaufend erfasst und durch entsprechende Lagekorrekturen ausgeglichen werden. Die Plattform wird also aktiv nachgeführt.

## 21_03 — Ausrichtung und Kardanaufbau

Duration: 60
Visual: ins_plat_gimbal

### Animation

Schematischer Kardanaufbau: Montagerahmen, zwei Ringe mit Pitch- und Roll-Motor, Platte mit Beschleunigungsmessern, Kreiseln und Azimut-Motor, daneben Pfeilkreuz N, E, vertikal. Rechts Initial Alignment und die Regelungsbausteine mit Vermerk „nicht prüfungsrelevant“.

### Voice-over

Bevor die Berechnung beginnt, muss die Plattform ausgerichtet werden, das sogenannte Initial Alignment. Sie wird an der Lotrichtung und an Nord ausgerichtet. Die Anfangsposition wird eingegeben. Im beschriebenen Startfall steht das Flugzeug, deshalb setzt man Anfangsgeschwindigkeit und Anfangsbeschleunigung null. Zum Aufbau: Auf einer kardanisch gelagerten Platte sitzen die Accelerometers und die Gyros. Die Rahmen hängen im Mounting frame, dem Montagerahmen, und werden von Azimuth motor, Pitch motor und Roll motor bewegt. Ein Pfeilkreuz mit Nord, Ost und Vertikale ordnet die Bewegungen räumlich ein. Die Regelung verbindet Beschleunigungsmesser und Kreisel über Schuler-Schleifen, Integratoren und eine Kosinus-Breitenkorrektur mit den Servoantrieben. Das vollständige Blockschaltbild dazu ist nicht prüfungsrelevant.

## 21_04 — Strap-down: alles fest verbaut

Duration: 52
Visual: ins_plat_strapdown

### Animation

Flugzeugmodell mit fest verbundenen Achsen x, y, z; es rollt und nickt, die Achsen drehen mit. Rechts die Größen a_x, a_y, a_z · u, v, w · p, q, r und der Hinweis „Lage wird gerechnet“.

### Voice-over

Im Strap-down-System liegen die Messachsen x, y und z fest im Flugzeug. Entlang dieser Achsen werden die Beschleunigungen a x, a y und a z gemessen. Die Geschwindigkeitskomponenten in diesen Achsen heißen u, v und w, die Drehraten p, q und r. Diese Bezeichnungen kennt ihr aus Kapitel eins. Anders als bei der stabilisierten Plattform führen die Sensoren jede Roll-, Nick- und Gierbewegung des Luftfahrzeugs mit aus. Die Ausrichtung wird daher rechnerisch mitgeführt: Aus den Drehraten wird laufend die Orientierungsmatrix fortgeschrieben. Statt Rahmen und Motoren übernimmt also der Rechner die Stabilisierung.

## 21_05 — Neigung aus der Schwerkraft

Duration: 73
Visual: ins_plat_tilt

### Animation

Lokale Horizontale, Lotnormale, gekippte Sensorachsen x und z, Schwerepfeil g nach unten, Winkel δΘ (übertrieben). Projektion von g auf die Sensorachse x. Danach dreht ein Kompassring um die Vertikale, die Projektion bleibt gleich: Heading nicht beobachtbar.

### Voice-over

Wie richtet man ein Strap-down-System im Stand aus? Man nutzt die Schwerkraft. Betrachten wir einen Beschleunigungsmesser, der um einen kleinen Winkel Delta Theta gegen die lokale Horizontale gekippt ist. Die Schwerkraft zeigt senkrecht nach unten. Auf die gekippte Sensorachse x fällt nun ein Teil davon. In der Vorzeichenkonvention der Vorlesung gilt f x gleich g mal Sinus Delta Theta und f z gleich minus g mal Kosinus Delta Theta. Für kleine Winkel wird daraus f z ungefähr minus g und f x ungefähr g mal Delta Theta. Aus f x können wir also den Nickfehler schätzen, für die andere Kippachse analog aus der Querbeschleunigung. Aber Achtung: Eine Drehung um die Vertikale ändert die Schwereprojektion nicht. Das Heading lässt sich im Stillstand deshalb nicht allein aus der Schwerkraft bestimmen.

## 21_06 — Bias oder Verkippung?

Duration: 67
Visual: ins_plat_bias

### Animation

Balken für f_x, zusammengesetzt aus Bias-Anteil und Schwereanteil. Die Plattform dreht sich um 180° um ihre Hochachse: Der Bias-Anteil bleibt, der Schwereanteil wechselt das Vorzeichen. Rechts beide Messgleichungen und die Auflösung über Summe und Differenz.

### Voice-over

Jetzt wird es knifflig. Ein Beschleunigungsmesser hat meist auch einen systematischen Offset, Delta b x. Im Stand misst er deshalb f x gleich Delta b x plus g mal Delta Theta. Eine einzige Messung verrät nicht, welcher Anteil vom Bias und welcher von der tatsächlichen Verkippung stammt. Beide Fehler sind im Stillstand korreliert. Der Trick: Während der anfänglichen Ausrichtung dreht man die Plattform um hundertachtzig Grad um ihre Hochachse. Der Bias gehört zum Sensor und dreht mit, sein Vorzeichen bleibt. Die Neigung gehört dagegen zur Lage gegenüber der Lotrichtung. Nach der Drehung zeigt die Sensorachse in die Gegenrichtung, und der Schwereanteil wechselt das Vorzeichen. Aus Summe und Differenz der beiden Messungen lassen sich Bias und Kippfehler trennen.

## 21_07 — Strap-down-Rechenkette im NED-System

Duration: 70
Visual: ins_plat_chain

### Animation

Blockschaltbild: f^B → C^N_B → f^N → Summe mit g^N → a^N → ∫ (v₀) → v^N → ∫ (R₀) → R^N; unten ω^B → ∫ω → C^N_B; gestrichelte Schuler-Rückführung. Vermerk: vollständiges Regelungsdiagramm nicht prüfungsrelevant.

### Voice-over

So sieht die Strap-down-Rechenkette im NED-System aus. Links kommt die gemessene Kraft f B in Flugzeugkoordinaten herein. Die Matrix C N B transformiert sie nach NED, wir erhalten f N. Die Matrix selbst wird aus der Winkelgeschwindigkeit Omega B fortgeführt, das ist der untere Zweig. Dann wird die Schwere g N zugerechnet, also kompensiert, und es entsteht die Beschleunigung a N. Es folgen zwei Integratoren: Mit der Anfangsgeschwindigkeit v null entsteht v N, mit der Anfangsposition R null die Position R N. Gestrichelt seht ihr die Rückführung, im Original als Schuler loop beschriftet, mit Blöcken eins durch R E und Kosinus der Breite. Die vollständige Ausführung dieses Regelungsdiagramms ist als nicht prüfungsrelevant gekennzeichnet. Merken solltet ihr die Grundidee: drehen, Schwere kompensieren, zweimal integrieren.

## 21_08 — Kontrollfrage: Plattform oder Strap-down?

Duration: 58
Visual: ins_plat_quiz

### Animation

Zwei Fragen aus der Mitschrift, Denkpause, dann die Antworten als Gegenüberstellung mechanisch/numerisch und Schwerkraft ⟂ Drehung um die Vertikale.

### Voice-over

Zwei Kontrollfragen aus der Mitschrift. Erstens: Wodurch unterscheiden sich stabilisierte Plattform und Strap-down-System? Zweitens: Wieso ist das Heading im Stillstand nicht allein aus der Schwerkraftprojektion messbar? Haltet kurz an. Zur ersten Frage: Die Plattform hält die Beschleunigungsmesser mechanisch über Kardanrahmen und Motoren horizontal und nach Nord ausgerichtet. Beim Strap-down-System sind die Sensoren fest mit dem Flugzeug verbunden, und die Lage wird rechnerisch über die Drehmatrix kompensiert. Zur zweiten Frage: Die Schwerkraft zeigt senkrecht nach unten. Dreht man das Flugzeug um die Vertikale, bleibt ihre Projektion auf die Sensorachsen gleich. Nick- und Rollfehler lassen sich so schätzen, die Drehung um die Hochachse nicht.

## 21_09 — Nächste Folge: ECEF, NED und geodätische Koordinaten

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Wo genau ist das Flugzeug, wenn die Erde ein abgeplattetes Ellipsoid ist? Nächstes Mal verbinden wir NED mit erdzentrierten Koordinaten und rechnen um.
