# DBS II – Aufgabenblatt 4: Einfügen in einen B+-Baum

Implementiert `BPlusTree.insert(key, value)` in [bplus_tree.py](bplus_tree.py).
Bearbeitet die Aufgabe in den bisherigen Gruppen. Gebt bis **Mittwoch, 06.01.2027,
23:59 Uhr** die Datei **`bplus_tree.py`** in
[Moodle](https://moodle.hpi.de/course/view.php?id=1214) ab.

## Der Baum

Ein leerer Baum hat ein Blatt als Wurzel. Der Parameter `n` ist eine positive
ganze Zahl und gibt die maximale Anzahl von Schlüsseln pro Knoten an.
Ein innerer Knoten hat also höchstens
`n + 1` Kinder. Die Baumhöhe zählt Kanten: Ein einzelnes Blatt hat Höhe 0.

Die Klassen in [tree.py](tree.py) verwenden gewöhnliche Python-Listen:

- Ein `LeafNode` speichert die Schlüssel sortiert in `keys`. Zum Schlüssel
  `keys[i]` gehört die Referenz `values[i]`. `next_leaf` zeigt auf das nächste
  Blatt in Schlüsselreihenfolge. Beim letzten Blatt ist der Verweis `None`.
- Ein `InnerNode` speichert Trennschlüssel in `keys` und die zugehörigen
  Teilbäume in `children`. Jeder Trennschlüssel ist der kleinste Schlüssel
  im Teilbaum unmittelbar rechts davon. Bei `keys = [7]` führt der Suchweg für
  `5` also zu `children[0]`, für `7` zu `children[1]`.
  `node.child_index(key)` liefert den passenden Kindindex.

## Eure Methode

Für einen neuen Schlüssel fügt ihr die übergebene `ValueReference` ein und
gebt `None` zurück. Ist der Schlüssel schon vorhanden, ersetzt ihr seine
Referenz und gebt die bisherige zurück.

Nach jedem Einfügen dürfen die Knoten höchstens `n` Schlüssel haben. Teilt
übervolle Knoten und passt die Trennschlüssel und Verweise an. Ein Blatt
außerhalb der Wurzel enthält mindestens ⌈n/2⌉ Schlüssel, ein innerer Knoten
außerhalb der Wurzel mindestens ⌈(n+1)/2⌉ Kinder. Solange der Baum höchstens
`n` verschiedene Schlüssel enthält, ist die Wurzel ein Blatt. Enthält der Baum
mehr als `n` verschiedene Schlüssel, hat die Wurzel mindestens zwei Kinder.
Alle Blätter liegen auf derselben Höhe.

Ihr könnt Hilfsmethoden in `bplus_tree.py` ergänzen. Mit `print(tree)` seht
ihr die Schlüssel jedes Knotens. `tree.get(key)` sucht eine einzelne Referenz.
`tree.get_range(lower, upper)` liest die Referenzen über die Blattverkettung
in Schlüsselreihenfolge und schließt beide Grenzen ein.

## Tests ausführen

Öffnet ein Terminal im Projektordner. Ihr braucht Python 3.11 oder neuer.
Die Tests verwenden die Python-Standardbibliothek.

```bash
python3 -m unittest -v test_tree
python3 -m unittest -v test_insert
```

Unter Windows könnt ihr `python3` durch `py -3` ersetzen. Die erste Testsuite
prüft die vorgegebene Suche an einem Beispielbaum. Die zweite prüft eure
Einfügemethode und meldet anfangs `NotImplementedError`.
