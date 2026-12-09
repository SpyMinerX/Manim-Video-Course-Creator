# 09 · Pitot-Statik-System

Quelle: [TSF Kapitel 2](https://github.com/SpyMinerX/FFI-TSF/blob/main/kapitel/02_barometrische_instrumente.tex) · Eigenständiges Lehrskript.

## 09_01 — Gesamtdruck und statischer Druck

Duration: 53
Visual: baro_pitot_tube

### Animation

Strömung fließt auf ein Prandtl-Staurohr zu; die Frontöffnung staut die Luft bis zum Stillstand (Gesamtdruck), seitliche Bohrungen nehmen den statischen Druck ab. Zwei Leitungen führen nach hinten.

### Voice-over

Barometrische Instrumente arbeiten mit statischem Druck und teilweise zusätzlich mit Gesamtdruck. Der statische Druck ist der Druck der umgebenden Luft. Wir greifen ihn über Bohrungen ab, an denen die Luft parallel vorbeiströmt. Den Gesamtdruck gewinnt ein Pitotrohr. Seine Öffnung zeigt nach vorn in die Strömung. Die Luft wird darin bis zum Stillstand aufgestaut, und der Druck steigt über den statischen Druck hinaus. Ein Prandtl-Staurohr vereint beide Entnahmestellen in einer Sonde: vorne die Öffnung für den Gesamtdruck, seitlich die Bohrungen für den statischen Druck. Aus diesen beiden Drücken entstehen Fahrt, Höhe und Steigrate.

## 09_02 — Die Verschaltung im Flugzeug

Duration: 52
Visual: baro_ps_system

### Animation

Schema nach der Abbildung der Mitschrift: Pitotrohr mit Heizung, Gesamtdruckleitung zum Fahrtmesser, Static Port mit Leitung zu Fahrtmesser, Variometer und Höhenmesser, alternative statische Quelle. Druckimpulse laufen durch die Leitungen.

### Voice-over

Wie sind die Instrumente angeschlossen? Die Gesamtdruckleitung vom Pitotrohr führt nur zum Fahrtmesser. Die statische Leitung von der statischen Druckentnahme, dem Static Port, verzweigt sich: Sie versorgt den Fahrtmesser, das Variometer und den Höhenmesser. Der Fahrtmesser braucht also beide Drücke, denn er misst eine Differenz. Höhenmesser und Variometer kommen mit dem statischen Druck allein aus. Die schematische Abbildung der Mitschrift zeigt außerdem eine Heizung am Pitotrohr, eine Ablaufbohrung und eine alternative statische Druckquelle. Diese Verschaltung ist der Schlüssel, um später zu verstehen, welche Anzeige bei einer verstopften Leitung falsch wird.

## 09_03 — Sonden am Flugzeug

Duration: 51
Visual: baro_probe_layout

### Animation

Seitenansicht des vorderen Rumpfes mit Pitotsonden und statischen Sonden für Captain, F/O und Standby; darunter ein Rumpfquerschnitt mit symmetrischen statischen Entnahmen und schräger Anströmung im Schiebeflug.

### Voice-over

Bei größeren Flugzeugen werden Pitotrohre und statische Drucksonden redundant angeordnet. In der exemplarischen Airbus-Anordnung gibt es getrennte Druckabnahmen für den Captain, den First Officer und das Standby-System. So hängt nicht die gesamte Luftdateninformation an einer einzigen Sonde. Die statischen Entnahmestellen sind symmetrisch auf beiden Rumpfseiten verteilt. Im Schiebeflug wird die eine Rumpfseite stärker angeströmt als die andere. Durch die symmetrische Anordnung verringert sich dieser Lagefehler. Außerdem sollen die Sonden dort sitzen, wo die Strömung möglichst tangential und wenig gestört verläuft. Unsere Skizze ist schematisch und zeigt keine reale Einbauposition.

## 09_04 — Staudruck und Fahrt

Duration: 70
Visual: baro_dynamic_pressure

### Animation

Zwei Drucksäulen p_s und p_ges, die Differenz als Staudruck markiert; die Fahrt steigt, der Staudruck wächst quadratisch, ein Punkt läuft auf der Parabel mit. Rechts die Formeln.

### Voice-over

Der Fahrtmesser verwendet die Druckdifferenz zwischen Gesamtdruck und statischem Druck. Diese Differenz ist der dynamische Druck, auch Staudruck genannt: Delta p gleich p ges minus p s gleich p dyn. Im vereinfachten inkompressiblen Modell, also mit der Bernoulli-Gleichung, gilt: Der Staudruck ist ein halb Rho v Quadrat. Anschaulich wird die Bewegungsenergie der Strömung beim Aufstauen in Druck umgewandelt. Lösen wir nach v auf, erhalten wir: v gleich Wurzel aus zwei Delta p durch Rho. Für eine korrekte Rechnung setzt ihr Delta p in Pascal und Rho in Kilogramm pro Kubikmeter ein, dann kommt v in Metern pro Sekunde heraus. Achtung: In der Formel steht die Dichte. Der Fahrtmesser misst sie aber nicht. Er ist typischerweise auf die Normbedingungen der Standardatmosphäre bezogen.

## 09_05 — Rechenbeispiel: Staudruck bei 100 m/s

Duration: 63
Visual: baro_q_example

### Animation

Zwei Balken im gleichen Maßstab: statischer Druck 1013 hPa und Staudruck 61 hPa. Rechts die Rechnung mit ISA-Dichte und 100 m/s sowie die Rückrechnung.

### Voice-over

Wie groß ist so ein Staudruck? Wir nehmen die ISA-Dichte am Meeresspiegel, eins Komma zwei zwei fünf fünf Kilogramm pro Kubikmeter, und eine Geschwindigkeit von hundert Metern pro Sekunde. Diesen Wert nennt die Mitschrift als ungefähre Grenze, ab der die Kompressibilität wichtig wird. Ein halb mal eins Komma zwei zwei fünf fünf mal hundert zum Quadrat ergibt sechstausendeinhundertsiebenundzwanzig Komma fünf Pascal. Das sind rund einundsechzig Hektopascal. Im Vergleich zum statischen Druck von gut eintausend Hektopascal ist das nur etwa ein Sechzehntel. Der Fahrtmesser muss also eine kleine Differenz zwischen zwei großen Drücken genau erfassen. Umgekehrt: Setzen wir diese Druckdifferenz in die Wurzelformel ein, erhalten wir wieder hundert Meter pro Sekunde.

## 09_06 — Die Markierungen am Fahrtmesser

Duration: 66
Visual: baro_asi_arcs

### Animation

Skalenkreis ohne Zahlenwerte; weißer, grüner und gelber Bogen nacheinander, Grenzstriche V_S0, V_S1, V_FE, V_NO und V_NE; zum Schluss läuft der Zeiger über die Bereiche.

### Voice-over

Der Fahrtmesser trägt farbige Skalenbögen und Grenzgeschwindigkeiten. Der weiße Bogen kennzeichnet den Geschwindigkeitsbereich für den Klappenbetrieb. Sein unteres Ende ist V S null, die Überziehgeschwindigkeit in Landekonfiguration. Sein oberes Ende ist V F E, die maximale Geschwindigkeit bei ausgefahrenen Klappen. Der grüne Bogen ist der normale Betriebsbereich. Er beginnt bei V S eins, der Überziehgeschwindigkeit in eingefahrener Konfiguration, und endet bei V N O, der Obergrenze des normalen Betriebsbereichs. Darüber folgt der gelbe Vorsichtsbereich, in dem besonders zurückhaltend gesteuert wird. Den Abschluss bildet V N E, die niemals zu überschreitende Geschwindigkeit. Im Original ist das eine rote Linie, in unserer Skizze ist sie rosa. Die Skala hat bewusst keine Zahlen, denn die Werte sind flugzeugspezifisch.

## 09_07 — Kontrollfrage: Wer braucht welchen Druck?

Duration: 47
Visual: baro_port_quiz

### Animation

Drei Instrumente nebeneinander mit der Frage; nach der Pause erscheinen die Anschlüsse: Fahrtmesser mit Gesamt- und statischem Druck, Höhenmesser und Variometer nur mit statischem Druck.

### Voice-over

Kontrollfrage: Welche der drei Instrumente benötigen den Gesamtdruck, und welche kommen mit dem statischen Druck aus? Überlegt kurz, bevor die Lösung erscheint. Der Fahrtmesser braucht beide Drücke, denn er zeigt eine Druckdifferenz an. Der Höhenmesser braucht nur den statischen Druck; er übersetzt ihn über die Normalatmosphäre in eine Höhe. Auch das Variometer hängt nur am statischen Druck; es reagiert auf dessen zeitliche Änderung. Merkt euch diese Zuordnung gut. In der Folge über Messfehler fragen wir, was passiert, wenn eine dieser Leitungen verstopft.

## 09_08 — Nächste Folge: IAS, CAS, EAS, TAS und Mach

Duration: 12
Visual: teaser

### Animation

Endbildschirm: links ein 16:9-Rahmen für die nächste Folge mit dem Hinweis „Nächste Folge“, rechts SpyMiner-Logo und ein Platzhalterkreis für den Link zu spyminer.dev/lectures/tsf; Titel der folgenden Folge als Überschrift.

### Voice-over

Nächstes Mal sehen wir, warum der Fahrtmesser in großer Höhe deutlich weniger anzeigt, als das Flugzeug tatsächlich durch die Luft fliegt.
