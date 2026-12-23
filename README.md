# Kraft-Logbuch

Trainingstagebuch für Krafttraining als installierbare Web-App (PWA): Übungen mit einzelnen Sätzen (Wiederholungen und Gewicht) eintragen und die Kraftentwicklung im Diagramm verfolgen.

Die Daten bleiben nur auf dem Gerät (localStorage). Mit „Daten sichern“ lässt sich eine Sicherungsdatei erstellen.

## Ernährung

Der Bereich „Ernährung“ durchsucht über 7.000 Lebensmittel mit Makro- und Mikronährstoffen und rechnet die Tagessummen zusammen.

Nährwertdaten: Max Rubner-Institut (2025): Bundeslebensmittelschlüssel (BLS), Version 4.0. Karlsruhe. Lizenz: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Umgewandelt aus [mafeu/waistline-bls](https://github.com/mafeu/waistline-bls) in das kompakte Format `foods.json` (Skript: `tools/build_foods.py`); Vitamin B6, Kupfer, Mangan und Transfette wurden wegen fehlerhafter Umrechnung weggelassen, Werte auf drei signifikante Stellen gerundet.

Zusätzlich enthält `foods.json` 30 berechnete Gerichte (z. B. Hirschgulasch, Chicken Curry, Poke Bowl), deren Nährwerte aus BLS-Zutaten nach Rezept berechnet sind (Schätzwerte). Lebensmittel lassen sich in Gramm oder in Portionen (Teller, Scheibe, Stück, EL …) eintragen.

## Technik-Check

Der Bereich „Technik“ wertet Videos oder Fotos einer Übung direkt auf dem Gerät aus (nichts wird hochgeladen): Gelenkwinkel, Wiederholungen, Tempo und typische Fehler für Kniebeuge, Kreuzheben, Ausfallschritt, Liegestütz, Dips, Bizepscurls und Schulterdrücken – die Übung wird bei Videos automatisch erkannt.

Bewegungserkennung: [MediaPipe Pose Landmarker](https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker) (`@mediapipe/tasks-vision` 1.5.0 und Modell `pose_landmarker_lite`), © The MediaPipe Authors, Apache License 2.0 – liegt unter `vendor/mediapipe/`.
