# 40 · SLAR und SAR

Quelle: [TSF Kapitel 7](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/07_radar_slar.tex) · Eigenständiges Lehrskript.

## 40_01 — Seitensicht-Radar: die Geometrie

Duration: 68
Visual: e40_geometry

### Animation

Querschnitt quer zur Flugrichtung: Flugzeug in Frontansicht, Höhe, Strahlfächer zum Boden, Schrägentfernung, Bodenentfernung, Einfallwinkel, Abbildungsstreifen mit Nah- und Fernbereich und die Auslassungszone unter dem Flugzeug. Schematisch, nicht maßstäblich.

### Voice-over

Bisher stand das Radar am Boden und suchte den Luftraum ab. Jetzt drehen wir die Situation um. Ein Side Looking Airborne Radar, kurz SLAR, blickt vom Flugzeug aus quer zur Flugrichtung seitlich auf einen Bodenstreifen. Im Querschnitt seht ihr die wichtigen Begriffe. Das Flugzeug fliegt in einer bestimmten Höhe. Die direkte Linie vom Radar zu einem Bodenpunkt ist die Schrägentfernung, ihre Projektion auf den Boden die Bodenentfernung. Der Winkel, unter dem der Strahl auf den Boden trifft, ist der Einfallwinkel. Wir messen ihn hier gegen die Senkrechte. Der Strahl beleuchtet einen Abbildungsstreifen mit einer bestimmten Streifenbreite. Seine dem Flugzeug zugewandte Kante ist der Nahbereich, die entfernte der Fernbereich. Direkt unter dem Flugzeug bleibt eine Auslassungszone, die nicht abgebildet wird.

## 40_02 — Auflösung in Flugrichtung

Duration: 64
Visual: e40_azimuth

### Animation

Draufsicht: Das Flugzeug fliegt nach oben, der Strahlfächer zeigt zur Seite und hinterlässt Bildzeilen. Dann zwei Zielpaare mit gleichem Abstand: im Nahbereich getrennt, im Fernbereich gleichzeitig im Strahl.

### Voice-over

Beim Vorwärtsflug tastet das SLAR den Boden streifenweise ab. Jeder Puls liefert eine Bildzeile quer zur Flugrichtung, und mit der Bewegung des Flugzeugs entsteht Zeile für Zeile ein Bild. Wie fein ist dieses Bild in Flugrichtung? Von oben betrachtet ist der Strahl ein Fächer mit der Halbwertsbreite der Antenne. Der beleuchtete Abschnitt wächst mit der Entfernung. Zwei benachbarte Bodenziele im Nahbereich liegen nicht gleichzeitig im Strahl und werden getrennt. Liegen zwei Ziele mit demselben Abstand im Fernbereich, befinden sie sich gleichzeitig im Strahl und verschmelzen. Das Auflösungsvermögen in Flugrichtung hängt bei einer realen Antennenöffnung also von der Schrägentfernung und der Halbwertsbreite des Strahls ab. Dieser Effekt begrenzt die Auflösung eines realen Seitensichtradars.

## 40_03 — Synthetische Apertur

Duration: 69
Visual: e40_sar

### Animation

Flugweg mit fünf Messpositionen, deren Strahlen alle dasselbe Bodenziel treffen; Klammer „synthetische Apertur“ von der ersten bis zur letzten Beobachtung. Rechts unten das Prinzipbild mit zwei Empfängern und Baseline.

### Voice-over

Wie lässt sich die Auflösung in Flugrichtung verbessern, ohne eine riesige Antenne zu bauen? Die Antwort ist das Synthetic Aperture Radar, kurz SAR. Während das Flugzeug vorbeifliegt, bleibt ein Bodenziel eine ganze Weile im Strahl. Das Radar misst es also mehrfach, aus vielen Positionen entlang des Flugwegs. Diese Mehrfachmessungen werden kohärent ausgewertet, also einschließlich ihrer Phaseninformation. Anschaulich vergrößert man so die Antenne künstlich. Die wirksame, synthetische Apertur ist der Weg, den das Flugzeug von der ersten bis zur letzten Beobachtung des Ziels zurücklegt. Ein weiteres Prinzipbild der Vorlesung zeigt zwei räumlich getrennte Empfangsstellen an einem Flugzeug. Ihren Abstand nennt man Baseline. Aus den verschiedenen Empfangsorten gewinnt man zusätzliche räumliche Information. Das Bild ist als Prinzip gemeint, nicht als exaktes Rechenmodell.

## 40_04 — Doppler beim Überflug

Duration: 79
Visual: e40_doppler

### Animation

Flugzeug fliegt an einem Bodenziel vorbei; die Sichtlinie und die radiale Geschwindigkeitskomponente drehen mit. Rechts oben entsteht synchron der Verlauf der Dopplerfrequenz: positiv vor dem Ziel, null querab, negativ danach. Darunter f'_an und f'_ab.

### Voice-over

Wie trennt die Signalverarbeitung die vielen Messungen? Sie nutzt die Dopplerverschiebung, um die Einzelmessungen zu korrelieren. Stellt euch vor, das Flugzeug nähert sich einem Bodenziel. Die radiale Geschwindigkeit v zeigt auf das Ziel zu, und die empfangene Frequenz ist erhöht: f Strich an gleich f mal c durch c minus v. Nach dem Überflug entfernt sich das Flugzeug, und die Frequenz sinkt: f Strich ab gleich f mal c durch c plus v. Vor dem Ziel ist die Dopplerfrequenz also positiv, nach dem Überflug negativ. Genau querab ist die radiale Geschwindigkeit null. Jedes Ziel hinterlässt so einen charakteristischen Verlauf, der seine Lage entlang der Flugrichtung verrät. Die Vorlesung gibt diese Gleichungen bewusst als vereinfachte Näherung an. Ein historisches Beispiel für den Vorzeichenwechsel stammt aus dem Seitensicht-Radar-System A N U P D sechs von Goodyear Aerospace aus dem Jahr neunzehnhunderteinundsiebzig.

## 40_05 — Schrägentfernung und Bodenentfernung

Duration: 65
Visual: e40_slant_ground

### Animation

Radar über dem Boden, fünf Ziele mit gleichem Bodenabstand. Kreisbögen um das Radar übertragen die Schrägentfernungen auf eine Bildachse: Im Nahbereich rücken die Marken eng zusammen, im Fernbereich fast gleichabständig. Rechts Slant Range Image und Ground Range Image.

### Voice-over

Das Radar misst Entfernungen entlang des Strahls, also Schrägentfernungen. Ein Bild, das diese Werte direkt darstellt, heißt Slant Range Image. Rechnet man sie auf die horizontale Bodenentfernung um, erhält man das Ground Range Image. Seht euch an, was dabei passiert. Wir legen fünf Ziele mit gleichem Bodenabstand auf den Boden. Im Nahbereich, wo der Strahl steil auftrifft, ändert sich die Schrägentfernung von Ziel zu Ziel nur wenig. Im Fernbereich, wo der Strahl flach einfällt, ändert sie sich fast so stark wie die Bodenentfernung. Im Schrägentfernungsbild wird der Nahbereich deshalb zusammengestaucht. Daraus folgt auch: Die radiale Bodenauflösung verschlechtert sich bei steilem Blickwinkel, weil derselbe Unterschied in der Schrägentfernung einer größeren Strecke am Boden entspricht.

## 40_06 — Radarschatten

Duration: 53
Visual: e40_shadow

### Animation

Radar links oben, ein Berg im Nahbereich; der Strahl streift den Gipfel und trifft dahinter erst wieder den Boden, dazwischen liegt der Schatten. Der Berg wird in den Fernbereich verschoben, der Schatten wird länger.

### Voice-over

Bei seitlicher Bodenabtastung erzeugen Höhenunterschiede im Gelände geometrische Verzerrungen. Die erste ist der Radarschatten. Der Strahl trifft die dem Radar zugewandte Seite eines Berges. Hinter dem Gipfel liegt aber eine Bodenfläche, die die Radarstrahlen nicht erreichen. Von dort kommt kein Echo, im Bild bleibt diese Fläche dunkel. Wie lang der Schatten ist, hängt von der Höhe des Berges und vom Blickwinkel ab. Im Fernbereich, wo der Strahl flacher einfällt, werden die Schatten länger. Das Schattenmodell der Vorlesung unterscheidet die beleuchtete Fläche, die Wellenfront, die Verzerrung und den Schatten, jeweils abhängig vom lokalen Einfallwinkel.

## 40_07 — Verlagerung und Layover

Duration: 55
Visual: e40_layover

### Animation

Ein flacher Berg: Kreisbögen um das Radar bilden Gipfel und Fuß auf die Bildachse ab, der Gipfel ist zum Radar hin verlagert. Dann ein steiler, zugewandter Hang: Der Weg zur Spitze ist kürzer als zum Fuß, die Spitze erscheint vor dem Fuß.

### Voice-over

Die zweite Verzerrung betrifft die Lage des Gipfels. Weil das Radar nach Schrägentfernung sortiert, erscheint ein Gipfel im Bild gegenüber seiner tatsächlichen Bodenprojektion horizontal verlagert, und zwar zum Radar hin. Wie stark, hängt von der Geländehöhe und vom Blickwinkel ab. Bei steilen, dem Sensor zugewandten Bergflanken wird es noch extremer. Dann ist der Weg zur Bergspitze kürzer als der Weg zum Bergfuß. Die Spitze erscheint in der Entfernungsachse vor dem Fuß. Das nennt man Layover. Merkt euch die drei Verzerrungen: Schatten hinter dem Berg, Verlagerung des Gipfels und Layover bei steilen Flanken. Sie sind zu unterscheiden.

## 40_08 — Einfallwinkel und Helligkeit

Duration: 55
Visual: e40_incidence

### Animation

Geländeprofil mit zugewandtem Hang, Ebene und abgewandtem Hang; parallele Strahlen und Flächennormalen. Darunter ein Helligkeitsstreifen: hell, mittel, dunkel.

### Voice-over

Die Helligkeit eines Radarechos hängt nicht nur vom Material ab, sondern auch vom lokalen Auftreffwinkel der Welle. Entscheidend ist der lokale Einfallwinkel, also der Winkel zwischen Strahl und Flächennormale am jeweiligen Hang. Ein dem Radar zugewandter Hang hat einen kleinen lokalen Einfallwinkel. Er streut viel Energie zurück und erscheint hell. Ebener Boden liefert eine nominale, mittlere Helligkeit. Ein abgewandter Hang wird nur flach getroffen, mit großem lokalem Einfallwinkel, und erscheint dunkel. Wesentlich ist also: Gleiche Materialien können bei anderer Geländeneigung unterschiedlich intensiv zurückstreuen. Wer ein Radarbild interpretiert, darf hellere Flächen deshalb nicht automatisch als anderes Material deuten.

## 40_09 — Erdkrümmung und Signal-Rausch-Verhältnis

Duration: 57
Visual: e40_curvature_snr

### Animation

Links ein gekrümmtes Erdstück mit Radar darüber; an einem nahen und einem fernen Punkt zeigen die Normalen in verschiedene Richtungen. Rechts eine schematische SNR-Kurve, die mit der Entfernung abfällt.

### Voice-over

Zwei weitere Effekte betreffen große Entfernungen. Erstens die Erdkrümmung. Bei großen Entfernungen darf man die Erdoberfläche nicht pauschal als Ebene annehmen. An der gekrümmten Oberfläche ändern sich die lokale Normalenrichtung und damit der Einfallwinkel entlang des Strahls. Wer trotzdem mit einem flachen Boden rechnet, erhält Abbildungsfehler. Zweitens die Signalstärke. Mit wachsender Schrägentfernung werden die Echos schwächer. Der ferne Abschnitt ist wegen des längeren Wegs schlechter ausgeleuchtet und liefert bei sonst gleichen Bedingungen ein schwächeres Echo. Das beschreibt das Signal-Rausch-Verhältnis, englisch Signal-to-Noise Ratio, kurz S N R, also das Verhältnis von Signal- zu Rauschleistung. Es nimmt über der Entfernung ab.

## 40_10 — Kontrollfragen

Duration: 52
Visual: e40_quiz

### Animation

Drei Fragen zu Layover, SAR und radialer Bodenauflösung; Denkpause, dann die Lösungen.

### Voice-over

Kontrollfragen zum Abschluss. Erstens: Im Radarbild erscheint eine Bergspitze vor ihrem Fuß. Wie heißt dieser Effekt, und wann tritt er auf? Zweitens: Warum verbessert ein SAR die Auflösung in Flugrichtung? Drittens: Wo ist die radiale Bodenauflösung schlechter, im Nahbereich oder im Fernbereich? Haltet an und überlegt. Die Lösungen: Das ist Layover. Es tritt bei steilen, dem Radar zugewandten Hängen auf. Ein SAR wertet viele Messungen entlang des Flugwegs kohärent aus und erzeugt so eine synthetische, viel längere Apertur. Und die radiale Bodenauflösung ist im Nahbereich schlechter, wo der Blickwinkel steil ist.

## 40_11 — Kursabschluss

Duration: 29
Visual: e40_finale

### Animation

Die sieben Kapitel erscheinen als Kette von Kästen (Grundlagen → Barometrie → Kreisel → INS → Flugnavigation → Funk / GNSS → Radar), Radar leuchtet auf. Darunter „Messen · Modellieren · Navigieren“ und „Danke fürs Zuschauen!“.

### Voice-over

Damit sind wir am Ende des Kurses angekommen. Wir haben mit den Grundlagen begonnen und sind über Barometrie, Kreisel und Inertialnavigation zur Flugnavigation gekommen, dann zu Funknavigation und GNSS und schließlich zum Radar. Überall stand dieselbe Idee dahinter: messen, modellieren, navigieren. Vielen Dank fürs Zuschauen und viel Erfolg bei der Prüfung!
