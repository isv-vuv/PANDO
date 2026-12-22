"""English versions of German messages that are not in the locale files.

Log lines, progress texts, errors and map legends are written in German at
their source. Visum progress detection and log filters rely on these texts, so
they stay unchanged there and are translated only when they are displayed.

``{}`` stands for a variable part such as a path or a number.
"""

MESSAGES_EN = {
    'PTV Visum COM-Verbindung wurde getrennt und Ressourcen freigegeben.':
        'PTV Visum COM connection closed and resources released.',
    'Umgebungsvariable APPDATA ist nicht vorhanden.':
        'The APPDATA environment variable is not set.',
    'OSM-Importer erfolgreich nach AppData kopiert: {}':
        'OSM importer copied to AppData: {}',
    'Warnung: Quell-Importer-Ordner nicht gefunden unter: {}':
        'Warning: Source importer folder not found: {}',
    "{} Grafikparameter-Dateien ({}: .gpa/.gpax) bereinigt nach '{}' kopiert.":
        "{} graphic parameter files ({}: .gpa/.gpax) cleaned up and copied to '{}'.",
    "{} Filter-Dateien (.fil) nach '{}' kopiert.":
        "{} filter files (.fil) copied to '{}'.",
    'Starte Visum-Verarbeitungskette für: {} (Start ab Schritt {})':
        'Starting Visum processing chain for: {} (from step {})',
    'Prüfe registrierte Visum-Version und kopiere Importer-Dateien...':
        'Checking registered Visum version and copying importer files...',
    'Entferne deplazierte Datei aus Hauptverzeichnis: {}':
        'Removing misplaced file from main directory: {}',
    'Überspringe Schritte 1 bis {}. Lade vorhandene Version: {}':
        'Skipping steps 1 to {}. Loading existing version: {}',
    'Hinweis: Benötigte Version für Start bei Schritt {} nicht gefunden. Starte regulär bei Schritt 1.':
        'Note: The version required to start at step {} was not found. Starting at step 1 instead.',
    'Angepasste Streckentyp-Stufen auf modifiziertes OSM-Netz übertragen.':
        'Adjusted link type levels applied to the modified OSM network.',
    'Hinweis: Konnte modifiziertes OSM-Netz nicht neu klassifizieren: {}':
        'Note: Could not reclassify the modified OSM network: {}',
    'Schritt 1/7: Strecken und Verkehrszellen werden importiert':
        'Step 1/7: Importing links and traffic zones',
    'Schritt 1 abgeschlossen: 01_Links_Imported.ver und 02_Zones_Imported.ver wurden gespeichert.':
        'Step 1 completed: 01_Links_Imported.ver and 02_Zones_Imported.ver were saved.',
    'Schritt 2 abgeschlossen: 03_AccessNodes_Derived.ver wurde gespeichert.':
        'Step 2 completed: 03_AccessNodes_Derived.ver was saved.',
    'Schritt 3 abgeschlossen: 04_LinkTypes_Restructured.ver wurde gespeichert.':
        'Step 3 completed: 04_LinkTypes_Restructured.ver was saved.',
    'Schritt 4 abgeschlossen: 05_Connectors_Generated.ver wurde gespeichert.':
        'Step 4 completed: 05_Connectors_Generated.ver was saved.',
    'Schritt 5 abgeschlossen: 06_DirectLineMatrices_Added.ver wurde gespeichert.':
        'Step 5 completed: 06_DirectLineMatrices_Added.ver was saved.',
    'Schritt 6 abgeschlossen: Verfahrensablauf wurde ausgeführt.':
        'Step 6 completed: The procedure sequence was executed.',
    'Schritt 7 abgeschlossen: Grafikparameter wurden angewendet.':
        'Step 7 completed: The graphic parameters were applied.',
    'Visum-Verarbeitungskette wurde erfolgreich ausgeführt.':
        'Visum processing chain completed successfully.',
    'Fehler während der Visum-Verarbeitungskette: {}':
        'Error in the Visum processing chain: {}',
    'Fehlerzustand-Version wurde erfolgreich gespeichert unter: {}':
        'Error state saved as version: {}',
    'Hinweis: Fehlerzustand konnte nicht als .ver gespeichert werden: {}':
        'Note: The error state could not be saved as .ver: {}',
    'Visum bleibt geöffnet, damit der Zustand im Programm überprüft werden kann.':
        'Visum stays open so that you can inspect the current state.',
    'Keine Visum-Instanz verfügbar; Visum konnte nicht gestartet werden oder wurde nicht zurückgegeben.':
        'No Visum instance available; Visum could not be started or was not returned.',
    "OSM-Importer '{}' wurde nicht in AppData gefunden!":
        "OSM importer '{}' was not found in AppData!",
    'Das GeoPackage besitzt kein gültiges Koordinatensystem (CRS)!':
        'The GeoPackage has no valid coordinate reference system (CRS)!',
    'Erkanntes Koordinatensystem (Bezirke): {}':
        'Detected coordinate system (zones): {}',
    'Erkannte UTM-Zone für Dateisuche: {}':
        'Detected UTM zone for file search: {}',
    'Passende Visum-Projektion gefunden: {}':
        'Matching Visum projection found: {}',
    'Keine exakte .prj-Datei für die Zone im Visum-Ordner gefunden. Nutze WKT-Fallback.':
        'No exact .prj file for the zone found in the Visum folder. Using WKT fallback.',
    'Lese Bezirke: {}':
        'Reading zones: {}',
    'Lese Hauptbezirke: {}':
        'Reading main zones: {}',
    'Netzdatei der Bezirke erzeugt: {}':
        'Zone network file created: {}',
    'Keine Bezirke in Visum für Zoom-Einstellung gefunden.':
        'No zones found in Visum for the zoom setting.',
    'Setze fokussierten Zoom: [{}, {}] bis [{}, {}]':
        'Setting focused zoom: [{}, {}] to [{}, {}]',
    '[Diagnose] OSM-Eingangsdatei: {} | Größe {} MiB':
        '[Diagnostics] OSM input file: {} | Size {} MiB',
    '[Diagnose] Bezirke: {}; Hauptbezirke: {}':
        '[Diagnostics] Zones: {}; main zones: {}',
    '[Diagnose] OSM-Importer: {} | Parameterdateien: {}':
        '[Diagnostics] OSM importer: {} | Parameter files: {}',
    'Importiere OSM-Streckennetz in Visum via PTV OSM-Importer (Vorgang dauert ca. 5–15 Minuten, bitte warten)...':
        'Importing OSM link network into Visum via PTV OSM importer (takes about 5–15 minutes, please wait)...',
    'nach OSM-Import':
        'after OSM import',
    'OSM-Streckennetz erfolgreich in Visum importiert.':
        'OSM link network imported into Visum.',
    'Schritt 2: Schalte auf UTM-Zielprojektion um & transformiere Streckenkoordinaten':
        'Step 2: Switching to UTM target projection and transforming link coordinates',
    'Qualifiziere Fährknoten und binde isolierte Fähranleger an das Straßennetz an...':
        'Classifying ferry nodes and connecting isolated ferry terminals to the road network...',
    'Speichere Schritt 1 unter: {}':
        'Saving step 1 to: {}',
    'Lade Bezirke additiv ins UTM-Netz...':
        'Adding zones to the UTM network...',
    "Weise Polygon-Geometrien ('WKTSURFACE') direkt den Visum-Bezirken zu...":
        "Assigning polygon geometries ('WKTSURFACE') directly to the Visum zones...",
    '{} Polygon-Flächengeometrien erfolgreich den Bezirken zugewiesen.':
        '{} polygon geometries assigned to the zones.',
    'Konnte WKTSURFACE für Bezirke nicht zuweisen: {}':
        'Could not assign WKTSURFACE to zones: {}',
    '{} Polygon-Flächengeometrien erfolgreich den Hauptbezirken zugewiesen.':
        '{} polygon geometries assigned to the main zones.',
    'Konnte WKTSURFACE für Hauptbezirke nicht zuweisen: {}':
        'Could not assign WKTSURFACE to main zones: {}',
    'Speichere Schritt 2 unter: {}':
        'Saving step 2 to: {}',
    'Eingabedatei fehlt: {}':
        'Input file missing: {}',
    'OSM-Datei fehlt: {}':
        'OSM file missing: {}',
    'SUCCESS: Schritt 1 & 2 abgeschlossen!':
        'SUCCESS: Steps 1 & 2 completed!',
    "Die benötigte Hilfsdatei '{}' wurde nicht gefunden!":
        "The required auxiliary file '{}' was not found!",
    '--- Visum Schritt 2: Ableitung von Zugangsknoten & Anbindungen gestartet ---':
        '--- Visum step 2: Deriving access nodes & connectors started ---',
    'vor Zugangsknotenableitung':
        'before deriving access nodes',
    '1/6 Preprocessing: Einbahnstraßen & Fährverbindungen...':
        '1/6 Preprocessing: one-way roads & ferry connections...',
    '2/6 Netz-Analyse: Rampen, U-Turns & Knotentypen (kann 5–10 Minuten dauern)...':
        '2/6 Network analysis: ramps, U-turns & node types (may take 5–10 minutes)...',
    '3/6 Knotentypen der Kreuzungen bestimmen...':
        '3/6 Determining node types of junctions...',
    '4/6 Berechne Erreichbarkeit via Isochronen...':
        '4/6 Calculating accessibility via isochrones...',
    '5/6 Clustere Zugangsknoten nach Hierarchie-Stufen...':
        '5/6 Clustering access nodes by hierarchy level...',
    '6/6 Erzeuge Hilfsnetz und führe Ausdünnung aus...':
        '6/6 Creating auxiliary network and thinning it out...',
    'Schritt 2 komplett abgeschlossen: Zugangsknoten und Anbindungen erfolgreich erzeugt.':
        'Step 2 fully completed: Access nodes and connectors created.',
    "UDA '{}' existiert bereits.":
        "UDA '{}' already exists.",
    '[Diagnose] Angeforderte Attribute: {}':
        '[Diagnostics] Requested attributes: {}',
    'Attributabruf: df_netobj (COM und DataFrame)':
        'Attribute retrieval: df_netobj (COM and DataFrame)',
    'Attributabruf: df_netobj_index (COM und DataFrame)':
        'Attribute retrieval: df_netobj_index (COM and DataFrame)',
    'Attributabruf: df_links (COM und DataFrame)':
        'Attribute retrieval: df_links (COM and DataFrame)',
    'Attributabruf: df_links_index (COM und DataFrame)':
        'Attribute retrieval: df_links_index (COM and DataFrame)',
    '[Diagnose] Streckenabruf: {} aktive Zeilen; {} globale Kennungen für Indexzuordnung':
        '[Diagnostics] Link retrieval: {} active rows; {} global identifiers for index assignment',
    'Attributabruf: globale Kennungen mit aktiven Strecken verknüpfen':
        'Attribute retrieval: joining global identifiers with active links',
    '[Diagnose] Attributabruf {}: {} aktive Datensätze, {} Spalten':
        '[Diagnostics] Attribute retrieval {}: {} active records, {} columns',
    "Weise gesperrten Einbahnstraßen-Rückrichtungen den Typ '0' (Blocked Oneway) zu...":
        "Assigning type '0' (Blocked Oneway) to blocked reverse directions of one-way roads...",
    "{} Einbahnstraßen-Rückrichtungen exakt als 'Blocked Oneway' (Typ 0) markiert.":
        "{} reverse directions of one-way roads marked as 'Blocked Oneway' (type 0).",
    'Verarbeite Fährverbindungen und Fähr-Anbindungen...':
        'Processing ferry connections and ferry access links...',
    'Setze globale Strecken-Obertypen (GTYPE) basierend auf OSM-Straßenklassen...':
        'Setting global link types (GTYPE) based on OSM road classes...',
    'Analysiere Rampen- und Knotenverbindungen...':
        'Analysing ramp and node connections...',
    '[Diagnose] Rampengraph: {} Streckenrichtungen; {} Knoten; {} Kanten; Aufbau {} s (parallele Kanten ggf. zusammengefasst)':
        '[Diagnostics] Ramp graph: {} link directions; {} nodes; {} edges; built in {} s (parallel edges merged where applicable)',
    '[Diagnose] Rampenkomponenten: {}; größte Komponente: {} Streckenrichtungen; Analyse {} s':
        '[Diagnostics] Ramp components: {}; largest component: {} link directions; analysis {} s',
    'Identifiziere U-Turns...':
        'Identifying U-turns...',
    'Bestimme Knotentypen der Kreuzungen...':
        'Determining node types of junctions...',
    'Setze Knotentypen für offene Enden...':
        'Setting node types for open ends...',
    "Berechne 'Reachable_Node' Attribut via Isochronen für bis zu {} Startknoten...":
        "Calculating 'Reachable_Node' attribute via isochrones for up to {} start nodes...",
    'Planungsraum-Startknoten-Suche: {}':
        'Start node search in planning area: {}',
    'Hauptnetz-Startknoten-Suche: {}':
        'Start node search in main network: {}',
    'Ausgewählte Isochronen-Startknoten ({}): {}':
        'Selected isochrone start nodes ({}): {}',
    'Startknoten {} erreicht nur {} Knoten ({}) und liegt isoliert – überspringe.':
        'Start node {} reaches only {} nodes ({}) and is isolated – skipping.',
    'Isochronen-Berechnung für Startknoten {} fehlgeschlagen: {}':
        'Isochrone calculation for start node {} failed: {}',
    'Kein übergeordneter Hauptnetz-Startknoten gefunden. Setze Accessible auf True.':
        'No start node found in the higher-level main network. Setting Accessible to True.',
    'Erreichbarkeitsprüfung abgeschlossen.':
        'Accessibility check completed.',
    "Clustere Knotentyp '{}' mit {}m Puffer...":
        "Clustering node type '{}' with a {} m buffer...",
    '[Diagnose] Clustering: {} Kandidaten; {} Cluster':
        '[Diagnostics] Clustering: {} candidates; {} clusters',
    'Erzeuge Zugangsknoten und Hilfsstrecken (Typ 777)...':
        'Creating access nodes and auxiliary links (type 777)...',
    "Erreichbarkeits-Attribut ('{} = True') für {} von {} neuen Cluster-Zugangsknoten übernommen.":
        "Accessibility attribute ('{} = True') applied to {} of {} new cluster access nodes.",
    '[Diagnose] Hilfsnetz: {} Einzelknotencluster; {} neue Knoten/Hilfsbezirke; {} Hilfsstreckenrichtungen':
        '[Diagnostics] Auxiliary network: {} single-node clusters; {} new nodes/auxiliary zones; {} auxiliary link directions',
    '[Diagnose] Geplante Hilfsnachfrage: {} x {} = {} positive Matrixeinträge inkl. Diagonale':
        '[Diagnostics] Planned auxiliary demand: {} x {} = {} positive matrix entries incl. diagonal',
    'Führe Testumlegung zur Ausdünnung überflüssiger Hilfsstrecken durch...':
        'Running test assignment to thin out superfluous auxiliary links...',
    '[Diagnose] Verfahrensdatei Hilfsnetzumlegung: {}':
        '[Diagnostics] Procedure file for auxiliary network assignment: {}',
    'vor Hilfsnetzumlegung':
        'before auxiliary network assignment',
    'Starte Visum-Verfahrensablauf zur Netz-Umlegung und Hilfsstrecken-Ausdünnung (kann ca. 10–15 Minuten dauern, bitte warten...)...':
        'Starting Visum procedure sequence for network assignment and thinning of auxiliary links (may take about 10–15 minutes, please wait...)...',
    'Visum-Verfahrensablauf erfolgreich ausgeführt.':
        'Visum procedure sequence executed.',
    '[Diagnose] Unbelastete Hilfsstreckenrichtungen (Typ 777, Belastung 0): {}':
        '[Diagnostics] Auxiliary link directions without volume (type 777, volume 0): {}',
    'Räume temporäre Objekte auf...':
        'Cleaning up temporary objects...',
    'Speichere abgeleitete Zugangsknoten unter: {}':
        'Saving derived access nodes to: {}',
    'Eingabeversion fehlt: {}':
        'Input version missing: {}',
    'Starte Visum und lade: {}':
        'Starting Visum and loading: {}',
    'Erfolg: Zugangsknoten erfolgreich abgeleitet!':
        'Success: Access nodes derived!',
    'Gespeicherte Datei: 03_AccessNodes_Derived.ver':
        'Saved file: 03_AccessNodes_Derived.ver',
    '[Hinweis] Visum bleibt geöffnet. Drücke ENTER im Terminal zum Beenden...':
        '[Note] Visum stays open. Press ENTER in the terminal to exit...',
    '--- Visum Schritt 3: Umstrukturierung der Streckentypen gestartet ---':
        '--- Visum step 3: Restructuring link types started ---',
    "Keine Linktypes-Datei im Format '*_export_excel_linktypes.net' oder 'master_linktypes.net' gefunden!":
        "No link type file named '*_export_excel_linktypes.net' or 'master_linktypes.net' found!",
    'Verwende Master-Linktypes-Datei: {}':
        'Using master link type file: {}',
    'Starte Visum und lade Version: {}':
        'Starting Visum and loading version: {}',
    'Starte Streckentypen-Neustrukturierung...':
        'Starting link type restructuring...',
    "Phase 0: Lösche überflüssige Hilfsstrecken ('ZK_Hilfsstrecken_Überflüssig')...":
        "Phase 0: Deleting superfluous auxiliary links ('ZK_Hilfsstrecken_Überflüssig')...",
    '-> {} überflüssige Hilfsstrecken gelöscht.':
        '-> {} superfluous auxiliary links deleted.',
    '-> Keine überflüssigen Hilfsstrecken gefunden.':
        '-> No superfluous auxiliary links found.',
    'Hinweis beim Bereinigen von Hilfsstrecken: {}':
        'Note while cleaning up auxiliary links: {}',
    'Phase 1: Lade Ziel-Streckentypen aus Master-Netzdatei...':
        'Phase 1: Loading target link types from master network file...',
    '-> Regelwerk mit {} Ziel-Streckentypen (TypNo >= 100) geladen.':
        '-> Rule set with {} target link types (TypNo >= 100) loaded.',
    "Phase 2: Führe Zuweisung über native Visum-Attribute ('NUMLANES' & 'V0PRT') aus...":
        "Phase 2: Assigning via native Visum attributes ('NUMLANES' & 'V0PRT')...",
    "-> Kategorie '{}': {} Strecken zugewiesen.":
        "-> Category '{}': {} links assigned.",
    'Phase 3: Führe 1:1 Zuweisung für einfache Streckentypen aus...':
        'Phase 3: Assigning simple link types one to one...',
    "-> Kategorie '{}': {} Strecken -> Typ {}":
        "-> Category '{}': {} links -> type {}",
    'Phase 4: Finale Bereinigung & Qualitätsprüfung...':
        'Phase 4: Final clean-up & quality check...',
    "-> {} gesperrte Gegenrichtungen (NUMLANES=0) auf 'Blocked Oneway' (Typ {}) gesetzt.":
        "-> {} blocked opposite directions (NUMLANES=0) set to 'Blocked Oneway' (type {}).",
    '-> ACHTUNG: {} Strecken besitzen noch unberücksichtigte alte Streckentypen!':
        '-> WARNING: {} links still have old link types that were not considered!',
    '-> Alle Strecken im Netz wurden erfolgreich neu klassifiziert.':
        '-> All links in the network were reclassified.',
    'Speichere neu strukturierte Version unter: {}':
        'Saving restructured version to: {}',
    'Erfolg: Streckentypen erfolgreich neu strukturiert!':
        'Success: Link types restructured!',
    'Gespeicherte Datei: 04_LinkTypes_Restructured.ver':
        'Saved file: 04_LinkTypes_Restructured.ver',
    "Fehler beim Erstellen von UDA '{}': {}":
        "Error creating UDA '{}': {}",
    'Starte Distanz- und Insel-Match-Berechnung für Bezirke...':
        'Starting distance and island match calculation for zones...',
    'Starte Distanzberechnung für Bezirke zu Zugangsknoten (Typen 1 bis 4)...':
        'Starting distance calculation from zones to access nodes (types 1 to 4)...',
    'Keine Bezirksdaten für Distanzberechnung gefunden.':
        'No zone data found for the distance calculation.',
    'Distanzberechnung abgeschlossen und Ergebnisse nach Visum geschrieben.':
        'Distance calculation completed and results written to Visum.',
    '--- Visum Schritt 4: Anbindungserzeugung gestartet ---':
        '--- Visum step 4: Connector generation started ---',
    "Keine passende 1er-Umlegungs-XML im Ordner '{}' gefunden!":
        "No matching assignment XML found in folder '{}'!",
    'Lade Version: {}':
        'Loading version: {}',
    "Aktualisiere 'Reachable_Node' nach finaler Streckentyp-/TSysSet-Konfiguration...":
        "Updating 'Reachable_Node' after the final link type/TSysSet configuration...",
    "Klassifiziere Bezirke in 'Near' und 'Far' basierend auf der Distanz.":
        "Classifying zones as 'Near' and 'Far' based on distance.",
    'Alte Anbindungsdatei vor Neuberechnung entfernt: {}':
        'Old connector file removed before recalculation: {}',
    "Konnte alte Anbindungsdatei '{}' nicht entfernen: {}":
        "Could not remove old connector file '{}': {}",
    '{} Bezirk(e) ohne Anbindung an ZK-Typ {} ({} m) – erweitere auf Stufe {}...':
        '{} zone(s) without a connector to access node type {} ({} m) – extending to level {}...',
    'Erweiterte Anbindungssuche für {} verbleibende(n) Bezirk(e) (Radius unbegrenzt, ZK-Typ ≤ 5)...':
        'Extended connector search for {} remaining zone(s) (unlimited radius, access node type ≤ 5)...',
    'Fallback-Anbindungssuche für {} verbleibende(n) Bezirk(e) an alle verfügbaren Netzknoten (Radius unbegrenzt)...':
        'Fallback connector search for {} remaining zone(s) to all available network nodes (unlimited radius)...',
    'Notfall-Anbindungssuche für {} verbleibende(n) Bezirk(e) an beliebige Netzknoten...':
        'Emergency connector search for {} remaining zone(s) to any network node...',
    'Es verbleiben {} Bezirke, die absolut nicht angebunden werden konnten!':
        '{} zones remain that could not be connected at all!',
    'Hinweis bei Anbindungstest-Umlegung (Typ {}): {}':
        'Note on connector test assignment (type {}): {}',
    'Testumlegung für Typ {} unvollständig. Behalte alle generierten Anbindungen ({}) für diese Bezirke bei.':
        'Test assignment for type {} incomplete. Keeping all generated connectors ({}) for these zones.',
    "Führe Anbindungen aus '{}' vor dem Speichern hinzu.":
        "Adding connectors from '{}' before saving.",
    'Speichere {} Anbindungen in Datei {}...':
        'Saving {} connectors to file {}...',
    "Erzeuge Anbindungen für nahe Bezirke ('Near')...":
        "Creating connectors for nearby zones ('Near')...",
    "Erzeuge Anbindungen für entfernte Bezirke ('Far')...":
        "Creating connectors for distant zones ('Far')...",
    'Lade alle generierten Anbildungsdateien ins Modell...':
        'Loading all generated connector files into the model...',
    'Finale Prüfung: Full 1-to-1 Assignment...':
        'Final check: Full 1-to-1 Assignment...',
    'Finale Zuordnung erfolgreich. Alle Bezirke sind vollständig angebunden.':
        'Final assignment successful. All zones are fully connected.',
    'Test-Umlegung durchgeführt (Hinweis: {})':
        'Test assignment performed (note: {})',
    'Bereinige temporäre Nachfrage- und Analyseobjekte...':
        'Cleaning up temporary demand and analysis objects...',
    'Init.xml erfolgreich ausgeführt.':
        'Init.xml executed.',
    'Init.xml Hinweis: {}':
        'Init.xml note: {}',
    'Speichere finale Version unter: {}':
        'Saving final version to: {}',
    'Erfolg: Anbindungen erfolgreich erzeugt!':
        'Success: Connectors created!',
    'Gespeicherte Datei: 05_Connectors_Generated.ver':
        'Saved file: 05_Connectors_Generated.ver',
    '--- Visum Schritt 5: Luftlinienmatrizen & Grafikparameter gestartet ---':
        '--- Visum step 5: Direct line matrices & graphic parameters started ---',
    'Konnte benötigte Module nicht importieren: {}':
        'Could not import required modules: {}',
    'Bitte stelle sicher, dass die Dateien im Skript-Ordner liegen.':
        'Please make sure that the files are in the script folder.',
    'Berechne Luftliniennetz (Sprache: {}, Durchlauf 1: n = 1)...':
        'Calculating direct line network (language: {}, pass 1: n = 1)...',
    'Berechne Luftliniennetz (Durchlauf 2: n = 2 und n = 5)...':
        'Calculating direct line network (pass 2: n = 2 and n = 5)...',
    'Folgende RIN-Luftlinienmatrizen wurden im Modell angelegt:':
        'The following RIN direct line matrices were created in the model:',
    'Matrix-Code: {} | Name: {}':
        'Matrix code: {} | Name: {}',
    'Speichere Modellversion unter: {}':
        'Saving model version to: {}',
    'Erfolg: Luftlinien-Matrizen erfolgreich erzeugt und importiert!':
        'Success: Direct line matrices created and imported!',
    'Gespeicherte Datei: 06_DirectLineMatrices_Added.ver':
        'Saved file: 06_DirectLineMatrices_Added.ver',
    'Entferne Datei aus Hauptverzeichnis: {}':
        'Removing file from main directory: {}',
    'Fehler: Version {} nicht gefunden.':
        'Error: Version {} not found.',
    'Fährwartezeit: {} min, {} Einstiegsabbieger':
        'Ferry waiting time: {} min, {} boarding turns',
    "Warnung: Verfahrensablauf-Datei '{}' nicht gefunden in pro/":
        "Warning: Procedure sequence file '{}' not found in pro/",
    'Führe {} aus...':
        'Executing {}...',
    'Warnung: {} nicht gefunden.':
        'Warning: {} not found.',
    'Speichere vorbereitete Version vor Verfahrensausführung: {}':
        'Saving prepared version before running the procedures: {}',
    'Hinweis beim Speichern von {}: {}':
        'Note while saving {}: {}',
    'Speichere finale Modellversion: {}':
        'Saving final model version: {}',
    'Fehler bei Verfahrensablauf-Ausführung: {}':
        'Error while executing the procedure sequence: {}',
    'Speichere Fehlerzustand-Version für Debugging unter: {}':
        'Saving error state version for debugging to: {}',
    'Warnung: Zoom über Bezirke fehlgeschlagen: {}':
        'Warning: Zoom to zones failed: {}',
    'Warnung: Zoom über Knoten fehlgeschlagen: {}':
        'Warning: Zoom to nodes failed: {}',
    'Hinweis: Autozoom auf Gebiet 10 nicht möglich: {}':
        'Note: Autozoom to territory 10 not possible: {}',
    'Wende Filter-Datei an: {}':
        'Applying filter file: {}',
    "Filter '{}' geladen und Knotens-Filter im Netz aktiviert.":
        "Filter '{}' loaded and node filter activated in the network.",
    'Warnung: Filter-Datei {} konnte nicht aktiviert werden: {}':
        'Warning: Filter file {} could not be activated: {}',
    'Konnte .gpax Bereinigung für {} nicht ausführen: {}':
        'Could not clean up .gpax for {}: {}',
    "Visum-Sprachprüfung: Aktuell '{}' | Ziel-Sprache '{}'":
        "Visum language check: current '{}' | target language '{}'",
    'Warnung: Visum-Sprachwechsel fehlgeschlagen: {}':
        'Warning: Visum language switch failed: {}',
    'Visum-Sprache erfolgreich umgestellt auf: {}':
        'Visum language switched to: {}',
    'Hinweis beim Visum-Sprachwechsel: {}':
        'Note on Visum language switch: {}',
    'Fehler: Keine geeignete Modellversion (.ver) gefunden.':
        'Error: No suitable model version (.ver) found.',
    'Ausschnitts-Grafikparameter (.gpa Land) gespeichert: {}':
        'Map extent graphic parameters (.gpa country) saved: {}',
    'Warnung: Ausschnitts-Grafikparameter ({}) konnte nicht gespeichert werden: {}':
        'Warning: Map extent graphic parameters ({}) could not be saved: {}',
    'Ausschnitts-Grafikparameter (.gpa Untersuchungsraum) gespeichert: {}':
        'Map extent graphic parameters (.gpa study area) saved: {}',
    '{} GPA-Dateien ({}: .gpa/.gpax) im Hilfsordner identifiziert.':
        '{} GPA files ({}: .gpa/.gpax) identified in the helper folder.',
    'Grafikparameter gespeichert: {}':
        'Graphic parameters saved: {}',
    'Warnung: Grafikparameter {} konnte nicht angewendet werden: {}':
        'Warning: Graphic parameters {} could not be applied: {}',
    'Warnung: Hilfsdatei-Ordner nicht gefunden: {}':
        'Warning: Helper file folder not found: {}',
    "Grafikparameter '{}' für finale Version geladen.":
        "Graphic parameters '{}' loaded for the final version.",
    'Hinweis beim Laden der Links-Grafikparameter: {}':
        'Note while loading the link graphic parameters: {}',
    'Finale Modellversion mit Links-Grafikparametern und aktivem Filter gespeichert: {}':
        'Final model version with link graphic parameters and active filter saved: {}',
    'Warnung: Finale Modellversion {} konnte nicht gespeichert werden: {}':
        'Warning: Final model version {} could not be saved: {}',
    '250 m Duplikatfilter (analog Modell 5): {} redundante Punkt/Polygon-Doppelungen entfernt.':
        '250 m duplicate filter (as in Model 5): {} redundant point/polygon duplicates removed.',
    'Lade vorverarbeitete landesweite POIs aus {} ...':
        'Loading preprocessed nationwide POIs from {} ...',
    'Lade POIs aus vorhandenen Feature-Layern ({}, {}) ...':
        'Loading POIs from existing feature layers ({}, {}) ...',
    'Filtere relevante OSM-POIs schnell mit Osmium vor ({}) ...':
        'Pre-filtering relevant OSM POIs with Osmium ({}) ...',
    'Osmium-Vorfilterung abgeschlossen ({} MB). Lese POI-Layer ...':
        'Osmium pre-filtering completed ({} MB). Reading POI layers ...',
    'Hinweis: Osmium-Vorfilterung übersprungen ({}), lese PBF direkt ...':
        'Note: Osmium pre-filtering skipped ({}), reading PBF directly ...',
    'Lese landesweite POIs direkt aus OSM-PBF ({}) ...':
        'Reading nationwide POIs directly from OSM PBF ({}) ...',
    'Hinweis bei Layer {}: {}':
        'Note on layer {}: {}',
    'Keine relevanten POIs in den Eingabedaten gefunden.':
        'No relevant POIs found in the input data.',
    'Extrahierte POIs vor Duplikatsbereinigung: {} (Punkte: {}, Polygone: {})':
        'POIs extracted before duplicate removal: {} (points: {}, polygons: {})',
    'Debug-Layer vor Duplikatsbereinigung gespeichert: {} (inkl. Konkurrenten-Referenz)':
        'Debug layer before duplicate removal saved: {} (incl. competitor reference)',
    'Debug-Layer nach Duplikatsbereinigung gespeichert: {}':
        'Debug layer after duplicate removal saved: {}',
    'Starte landesweite POI-Extraktion und -Klassifizierung (Max-Weight) ...':
        'Starting nationwide POI extraction and classification (max weight) ...',
    'Speichere landesweite POIs (gesamt vor Bereinigung): {} ({} POIs) ...':
        'Saving nationwide POIs (total before clean-up): {} ({} POIs) ...',
    'Speichere landesweite POIs (bereinigt): {} ({} POIs) ...':
        'Saving nationwide POIs (cleaned): {} ({} POIs) ...',
    'Schneide POIs auf Untersuchungsraum zu ({}) ...':
        'Clipping POIs to study area ({}) ...',
    'Untersuchungsraum-POIs: {} (aus {} bereinigten landesweiten POIs)':
        'Study area POIs: {} (from {} cleaned nationwide POIs)',
    'Warnung: .poly-Datei konnte nicht als Polygon interpretiert werden; übernehme alle bereinigten POIs.':
        'Warning: .poly file could not be interpreted as a polygon; using all cleaned POIs.',
    'Hinweis: Keine Study-Area .poly übergeben; übernehme alle bereinigten POIs.':
        'Note: No study area .poly provided; using all cleaned POIs.',
    'POI-Datensätze erfolgreich in {} bereitgestellt:':
        'POI datasets provided in {}:',
    '[{}/5] Werte KDE-Intensitäten für Sektor {} an {} Kandidatenorten aus ...':
        '[{}/5] Evaluating KDE intensities for sector {} at {} candidate locations ...',
    'Hinweis: GDAL nicht verfügbar, Rastererzeugung wird übersprungen.':
        'Note: GDAL not available, raster generation is skipped.',
    'Erzeuge landesweite Intensitätsraster ({} × {} Pixel, Zellengröße: {} m, deckungsgleiches Gitter) ...':
        'Creating nationwide intensity rasters ({} × {} pixels, cell size: {} m, matching grid) ...',
    '[{}/5] Berechne Heatmap-Raster für Sektor {} ({} POIs) ...':
        '[{}/5] Calculating heatmap raster for sector {} ({} POIs) ...',
    'Sektor {} GeoTIFF gespeichert: {}':
        'Sector {} GeoTIFF saved: {}',
    '[6/6] Speichere überlagerte Gesamt-Heatmap: sector_all_intensity.tif ...':
        '[6/6] Saving overlaid total heatmap: sector_all_intensity.tif ...',
    'Landesweite Intensitätsraster (GeoTIFF, 25 m Pixel) erfolgreich generiert.':
        'Nationwide intensity rasters (GeoTIFF, 25 m pixels) created.',
    'Lade zentrale Orte (Seeds) aus Modell 2: {} ...':
        'Loading central places (seeds) from Model 2: {} ...',
    'Seed-Datei aus Modell 2 nicht gefunden: {}':
        'Seed file from Model 2 not found: {}',
    '{} Seed-Punkte geladen.':
        '{} seed points loaded.',
    'Zentrale Orte aus Modell 2 nach {} kopiert.':
        'Central places from Model 2 copied to {}.',
    '{} bereinigte POIs im lokalen KBS ({}) bereitgestellt (mit Weight & Radius).':
        '{} cleaned POIs provided in the local CRS ({}) (with weight & radius).',
    'Speichere einzelne Sektor-POI-Punktlayer mit Weight und Radius ...':
        'Saving individual sector POI point layers with weight and radius ...',
    'Berechne Intensitätswerte für Kandidatenorte ...':
        'Calculating intensity values for candidate locations ...',
    '{} POI-Kandidatenorte werden analysiert ...':
        '{} candidate POI locations are being analysed ...',
    'Wende cKDTree-Greedy-Auswahl mit Sperrradius {} m auf die {} Seeds an ...':
        'Applying cKDTree greedy selection with exclusion radius {} m to the {} seeds ...',
    '{} neue innergemeindliche Zentralitäten identifiziert (Mindest-Intensität >= {}).':
        '{} new intra-municipal centralities identified (minimum intensity >= {}).',
    'Verknüpfe OSM-Namen der beitragenden POIs für {} Zentralitätspunkte ...':
        'Linking OSM names of the contributing POIs for {} centrality points ...',
    'Ergebnis erfolgreich gespeichert: {} ({} Punkte).':
        'Result saved: {} ({} points).',
    'Exporte und Projektaufbereitung':
        'Exports and project preparation',
    'Fehler beim Erstellen des Mittelpunkts: {}':
        'Error creating the centre point: {}',
    'OSM-Städte gespeichert: {}':
        'OSM cities saved: {}',
    'Analysiere Master-Netzdatei für Klassen-Bracketing: {}':
        'Analysing master network file for class bracketing: {}',
    'Analysiere Netzwerktopologie und berechne regionale Kennwerte...':
        'Analysing network topology and calculating regional averages...',
    'Bearbeitete Netzdatei erfolgreich aktualisiert: {}':
        'Modified network file updated: {}',
    'D2) Fähr-Routing: {} Endpunkte geprüft ({} bereits angebunden, {} geroutet, {} via Ferry_Access) -> 0 zusätzliche Zubringer-Ways.':
        'D2) Ferry routing: {} endpoints checked ({} already connected, {} routed, {} via Ferry_Access) -> 0 additional access ways.',
    'D2) Fähr-Routing: {} Endpunkte geprüft ({} bereits angebunden, {} über OSM-Netz geroutet, {} via Ferry_Access) -> {} von {} Puffer-Ways übernommen.':
        'D2) Ferry routing: {} endpoints checked ({} already connected, {} routed via OSM network, {} via Ferry_Access) -> {} of {} buffer ways included.',
    'Fehler: .poly-Dateien fehlen.':
        'Error: .poly files are missing.',
    'Hinweis: Kernzone (PA+IA1) .poly enthält keine Ringe; verwende Study-Area-Polygon für den Zuschnitt.':
        'Note: Core zone (PA+IA1) .poly contains no rings; using the study area polygon for clipping.',
    'Fehler: Die .poly-Dateien enthalten keine gültigen Polygon-Koordinaten.':
        'Error: The .poly files contain no valid polygon coordinates.',
    'Master-Netz-Analyse fehlgeschlagen: {}':
        'Master network analysis failed: {}',
    'Osmium Fehler: {}':
        'Osmium error: {}',
    'A) Verarbeite Kernzone (PA + IA1): Straßentypen filtern ...':
        'A) Processing core zone (PA + IA1): filtering road types ...',
    'B) Verarbeite Einflusszone (IA2): Gebiet ausschneiden ...':
        'B) Processing impact zone (IA2): clipping area ...',
    'B) Verarbeite Einflusszone (IA2): Straßentypen filtern ...':
        'B) Processing impact zone (IA2): filtering road types ...',
    'C) Verarbeite Außenraum (EA) ...':
        'C) Processing external area (EA) ...',
    'D) Extrahiere Fährverbindungen ...':
        'D) Extracting ferry connections ...',
    'D2) Route isolierte Fähranleger im 5000 m-Suchraum ins hierarchische Straßennetz ...':
        'D2) Routing isolated ferry terminals to the hierarchical road network within a 5000 m search area ...',
    'Hinweis: Fähranleger-Routing konnte nicht durchgeführt werden ({}).':
        'Note: Ferry terminal routing could not be performed ({}).',
    'E) Führe alle Netz-Schichten zusammen ...':
        'E) Merging all network layers ...',
    'Unbearbeitetes Straßennetz gespeichert: {}':
        'Original road network saved: {}',
    'Bearbeitetes Straßennetz gespeichert: {}':
        'Modified road network saved: {}',
    'Fehler in der Pipeline: {}':
        'Error in the pipeline: {}',
    'Fehler: {} fehlt.':
        'Error: {} is missing.',
    'Study Area: Landesweite POIs extrahieren, bereinigen und zuschneiden (Max-Weight) ...':
        'Study area: Extracting, cleaning and clipping nationwide POIs (max weight) ...',
    'Fehler bei POI-Aufbereitung: {}':
        'Error during POI preparation: {}',
    'OSM-Population-0 gespeichert: {}':
        'OSM population 0 saved: {}',
    'Fährknoten klassifiziert: {} Fährknoten, {} OSM_FerryTerminal, {} isolierte Fähranleger (Isolated_Ferry=1).':
        'Ferry nodes classified: {} ferry nodes, {} OSM_FerryTerminal, {} isolated ferry terminals (Isolated_Ferry=1).',
    "{} 'Ferry_Access'-Strecken bereits vorhanden – überspringe erneute Generierung.":
        "{} 'Ferry_Access' links already exist – skipping generation.",
    '{} isolierte Fähranleger ohne landseitiges Straßenziel (z. B. straßenlose Insel) bleiben bewusst mit offenem Ende.':
        '{} isolated ferry terminals without a landside road destination (e.g. an island without roads) intentionally keep an open end.',
    "Fähr-Anbindungen ('Ferry_Access') über ConnectNodes generiert: {} Streckenrichtungen.":
        "Ferry access links ('Ferry_Access') generated via ConnectNodes: {} link directions.",
    "Abbieger für 'Ferry_Access'-Strecken freigegeben: {} Abbieger geöffnet.":
        "Turns opened for 'Ferry_Access' links: {} turns opened.",
    'Fehler: Ungültiger Standort angegeben.':
        'Error: Invalid location specified.',
    'Ungültiger Standort angegeben.':
        'Invalid location specified.',
    'Verwende zwischengespeicherte Geofabrik-Regionen für Radius {} km...':
        'Using cached Geofabrik regions for radius {} km...',
    'Starte Geofabrik-PBF-Suche für Standort (Radius: {} km)...':
        'Starting Geofabrik PBF search for location (radius: {} km)...',
    'Fehler: Geofabrik-Index ist nicht geladen.':
        'Error: Geofabrik index is not loaded.',
    'Geofabrik-Index ist nicht (oder fehlerhaft) geladen.':
        'Geofabrik index is not loaded or is invalid.',
    'Geofabrik-Region gefunden: {} (Standort liegt innerhalb)':
        'Geofabrik region found: {} (contains the location)',
    'Geofabrik-Region gefunden: {} (Entfernung: {} km)':
        'Geofabrik region found: {} (distance: {} km)',
    'PBF-Suche erfolgreich abgeschlossen ({} Geofabrik-Treffer).':
        'PBF search completed ({} Geofabrik matches).',
    'GHS-POP: {} Rasterkachel(n) für die OSM-Auswahl werden verwendet.':
        'GHS-POP: {} raster tile(s) are used for the OSM selection.',
    'Modell 1 – Datenvorbereitung':
        'Model 1 – Data Preparation',
    'Modell 2 – Zonenklassifikation':
        'Model 2 – Traffic Zone Classification',
    'Modell 3 – Grid-Generierung':
        'Model 3 – Grid Generation',
    'Modell 3–4 – Grid-Zuweisung':
        'Model 3–4 – Grid Assignment',
    'Modell 4 – Tier-Zuweisung':
        'Model 4 – Tier Assignment',
    'Modell 5 – Urbane Zentralität':
        'Model 5 – Urban Centrality',
    'Modell 6 – Zonenassemblierung':
        'Model 6 – Zone Assembly',
    'Bedeutung für den Fußverkehr':
        'Importance for pedestrian traffic',
    '{}: {} optionale Style-Schritte deaktiviert (keine portablen QML-Dateien gefunden)':
        '{}: {} optional style steps disabled (no portable QML files found)',
    'Der POLY-Exportordner enthält keine .poly-Datei: {}':
        'The POLY export folder contains no .poly file: {}',
    'OSM-Pipeline wurde abgebrochen.':
        'OSM pipeline was cancelled.',
    'Mindestens eine vorhandene lokale PBF-Datei ist erforderlich.':
        'At least one existing local PBF file is required.',
    'PA-POLY-Datei fehlt; für ihre Erzeugung werden `zone_type_selected` und `build_pa_polygon_fn` benötigt.':
        'PA POLY file missing; `zone_type_selected` and `build_pa_polygon_fn` are required to create it.',
    'Layer mit ausgewählten Zellen fehlt: {}':
        'Layer with selected cells missing: {}',
    'PA-POLY-Erzeugung lieferte keinen Output: {}':
        'PA POLY creation produced no output: {}',
    '[OSM-Vorverarbeitung 1/4] Starte PBF-Dateien zusammenführen ...':
        '[OSM preprocessing 1/4] Merging PBF files ...',
    'Einzelne PBF-Datei wird kopiert (kein Osmium-Cat erforderlich): {}':
        'Copying single PBF file (no Osmium cat required): {}',
    'OSM-Vorverarbeitung: Überlappende OSM-Objekte konsolidieren ...':
        'OSM preprocessing: Consolidating overlapping OSM objects ...',
    '[OSM-Vorverarbeitung 1/4] PBF-Zusammenführung abgeschlossen. Nächster Schritt: Untersuchungsgebiet (PA/IA1) ausschneiden (Schritt 2/4) ...':
        '[OSM preprocessing 1/4] PBF files merged. Next step: Clip study area (PA/IA1) (step 2/4) ...',
    '[OSM-Vorverarbeitung 2/4] Starte Untersuchungsgebiet (PA & IA1) ausschneiden ...':
        '[OSM preprocessing 2/4] Clipping study area (PA & IA1) ...',
    '[OSM-Vorverarbeitung 2/4] Untersuchungsgebiet-Ausschnitt erstellt. Nächster Schritt: Städte und Gemeinden extrahieren (Schritt 3/4) ...':
        '[OSM preprocessing 2/4] Study area extract created. Next step: Extract cities and municipalities (step 3/4) ...',
    '[OSM-Vorverarbeitung 3/4] Starte Städte und Gemeinden extrahieren ...':
        '[OSM preprocessing 3/4] Extracting cities and municipalities ...',
    '[OSM-Vorverarbeitung 3/4] Städte und Gemeinden extrahiert. Nächster Schritt: Unbewohnte Flächen filtern (Schritt 4/4) ...':
        '[OSM preprocessing 3/4] Cities and municipalities extracted. Next step: Filter uninhabited areas (step 4/4) ...',
    '[OSM-Vorverarbeitung 4/4] Starte nachweislich unbewohnte Flächen extrahieren ...':
        '[OSM preprocessing 4/4] Extracting verifiably uninhabited areas ...',
    'OSM-Vorverarbeitung lieferte den erwarteten Output nicht: {}':
        'OSM preprocessing did not produce the expected output: {}',
    '[OSM-Vorverarbeitung] Alle 4 Teilschritte der OSM-Vorverarbeitung erfolgreich abgeschlossen. Nächster Schritt: GADM-Zuschnitt und QGIS Modell 1 (Datenaufbereitung) ...':
        '[OSM preprocessing] All 4 OSM preprocessing steps completed. Next step: GADM clipping and QGIS Model 1 (Data Preparation) ...',
    'OSM-Verkehrsnetz-Input fehlt: {}':
        'OSM road network input missing: {}',
    '[OSM-Verkehrsnetz & POIs 1/2] Starte hierarchisches Straßennetz generieren (export_network) ...':
        '[OSM road network & POIs 1/2] Generating hierarchical road network (export_network) ...',
    'Erzeugung des hierarchischen Straßennetzes fehlgeschlagen.':
        'Generating the hierarchical road network failed.',
    '[OSM-Verkehrsnetz & POIs 1/2] Hierarchisches Straßennetz generiert. Nächster Schritt: POIs und Flächen der Study-Area extrahieren (Schritt 2/2) ...':
        '[OSM road network & POIs 1/2] Hierarchical road network generated. Next step: Extract POIs and areas of the study area (step 2/2) ...',
    '[OSM-Verkehrsnetz & POIs 2/2] Starte POIs und Flächen der Study-Area extrahieren (export_study_area) ...':
        '[OSM road network & POIs 2/2] Extracting POIs and areas of the study area (export_study_area) ...',
    'Erzeugung der Study-Area-POIs fehlgeschlagen.':
        'Generating the study area POIs failed.',
    '[OSM-Verkehrsnetz & POIs] Straßennetz- und POI-Aufbereitung vollständig abgeschlossen. Nächster Schritt: QGIS Modell 5 (Urbane Zentralität) ...':
        '[OSM road network & POIs] Road network and POI preparation completed. Next step: QGIS Model 5 (Urban Centrality) ...',
    'OSM-Verkehrsnetz- und POI-Aufbereitung lieferte den erwarteten Output nicht: {}':
        'OSM road network and POI preparation did not produce the expected output: {}',
    'Nicht unterstütztes Betriebssystem: {}':
        'Unsupported operating system: {}',
    'Nicht unterstützte Prozessorarchitektur: {}':
        'Unsupported processor architecture: {}',
    'Osmium-Version konnte nicht erkannt werden: {}':
        'Osmium version could not be detected: {}',
    'Installieren Sie osmium-tool z. B. über Conda-forge und tragen Sie osmium.exe im PATH ein.':
        'Install osmium-tool, for example via Conda-forge, and add osmium.exe to PATH.',
    'Installieren Sie osmium-tool z. B. mit Homebrew (`brew install osmium-tool`).':
        'Install osmium-tool, for example with Homebrew (`brew install osmium-tool`).',
    'Installieren Sie osmium-tool über den Paketmanager Ihrer Linux-Distribution oder Conda-forge.':
        'Install osmium-tool via the package manager of your Linux distribution or Conda-forge.',
    '{}: Datei fehlt':
        '{}: file missing',
    '{}: nicht ausführbar ({})':
        '{}: not executable ({})',
    '{}: nicht ausführbar':
        '{}: not executable',
    '{}: Version {} außerhalb des freigegebenen Bereichs':
        '{}: version {} outside the approved range',
    '{}: benötigte Unterbefehle fehlen: {}':
        '{}: required subcommands missing: {}',
    'keine Kandidaten':
        'no candidates',
    'Keine kompatible osmium-tool-CLI für {}/{} gefunden ({}). {} `pip install osmium` installiert nur Pyosmium, nicht diese CLI.':
        'No compatible osmium-tool CLI found for {}/{} ({}). {} `pip install osmium` only installs Pyosmium, not this CLI.',
    'Osmium-Ausführung wurde abgebrochen.':
        'Osmium execution was cancelled.',
    "Osmium: Befehl '{}' erfolgreich abgeschlossen.":
        "Osmium: Command '{}' completed.",
    'PBF-Dateien zusammenführen':
        'Merge PBF files',
    'Städte und Gemeinden extrahieren':
        'Extract cities and municipalities',
    'Unbewohnte Flächen extrahieren':
        'Extract uninhabited areas',
    'Straßennetz vorbereiten':
        'Prepare road network',
    'Master-Netzklassen analysieren':
        'Analyse master network classes',
    'Straßen in PA + IA1 filtern':
        'Filter roads in PA + IA1',
    'Einflusszone IA2 ausschneiden':
        'Clip impact zone IA2',
    'Straßen in IA2 filtern':
        'Filter roads in IA2',
    'Straßen im Außenraum filtern':
        'Filter roads in the external area',
    'Fährverbindungen extrahieren':
        'Extract ferry connections',
    'Netz-Schichten zusammenführen':
        'Merge network layers',
    'Originalnetz schreiben':
        'Write original network',
    'Netztopologie analysieren und Attribute ergänzen':
        'Analyse network topology and add attributes',
    'Bearbeitetes Netz schreiben':
        'Write modified network',
    'Punkt-POIs schreiben':
        'Write point POIs',
    'Flächen-POIs schreiben':
        'Write area POIs',
    'Abgeschlossen':
        'Completed',
    'Projektpfad fehlt':
        'Project path missing',
    'Keine PBF-Datei ausgewählt':
        'No PBF file selected',
    'PBF fehlt: {}':
        'PBF missing: {}',
    'Mindestens eine PA-Zelle ist erforderlich':
        'At least one PA cell is required',
    '{} fehlt: {}':
        '{} missing: {}',
    'GHS-POP fehlt: {} von {} Rasterkacheln (Download in Schritt 2)':
        'GHS-POP missing: {} of {} raster tiles (download in step 2)',
    'GeoPandas, Shapely und pycountry werden für die Projekteingaben benötigt':
        'GeoPandas, Shapely and pycountry are required for the project inputs',
    'Der Stadtmittelpunkt enthält keine Koordinaten':
        'The city centre point has no coordinates',
    'Für den Stadtmittelpunkt konnte kein lokales UTM-CRS bestimmt werden':
        'No local UTM CRS could be determined for the city centre point',
    'Die Auswahl muss mindestens eine gültige PA-Zelle enthalten':
        'The selection must contain at least one valid PA cell',
    'PyQGIS Processing wird zum Erzeugen der PA-POLY-Datei benötigt':
        'PyQGIS Processing is required to create the PA POLY file',
    'Der POLY-Algorithmus hat den erwarteten Output nicht erzeugt: {}':
        'The POLY algorithm did not produce the expected output: {}',
    'Hinweis beim Laden des Geofabrik-Index: {}':
        'Note while loading the Geofabrik index: {}',
    'Hinweis: OSM-Region {} fehlt im Geofabrik-Index.':
        'Note: OSM region {} is missing from the Geofabrik index.',
    'OSM-Downloadregion(en) für ADM-Zuschnitt erkannt: {}':
        'OSM download region(s) detected for ADM clipping: {}',
    'Hinweis beim Lesen von Poly-Kandidat {}: {}':
        'Note while reading poly candidate {}: {}',
    'Puffere OSM-Umrissgeometrie um 50 km für ADM-Zuschnitt ...':
        'Buffering OSM outline geometry by 50 km for ADM clipping ...',
    'Hinweis: GADM-Länderpakete fehlen für {}. Es werden die lokal vorhandenen Verwaltungsgrenzen verwendet.':
        'Note: GADM country packages are missing for {}. The locally available administrative boundaries are used.',
    'Hinweis: Für die OSM-Auswahl konnten keine GADM-Länder ermittelt werden.':
        'Note: No GADM countries could be determined for the OSM selection.',
    'Hinweis: GADM ADM{} aus {} konnte nicht gelesen werden ({}).':
        'Note: GADM ADM{} from {} could not be read ({}).',
    'Hinweis: Für das Gebiet sind keine GADM-Objekte der Ebene ADM{} vorhanden.':
        'Note: There are no GADM features at level ADM{} for this area.',
    'OSM-Basisdaten: Regionen, Siedlungsflächen & Orte (wiederverwendet)':
        'OSM base data: regions, built-up areas & places (reused)',
    'Vorhandene OSM-Basisdaten (zusammengeführtes PBF, Siedlungsflächen, Orte) werden wiederverwendet.':
        'Existing OSM base data (merged PBF, built-up areas, places) is reused.',
    'OSM-Basisdaten (Regionen zusammenführen, Siedlungsflächen & Orte)':
        'OSM base data (merge regions, built-up areas & places)',
    "Neuberechnung angefordert ab Schritt '{}': Betroffene Zwischenstände werden zurückgesetzt.":
        "Recalculation requested from step '{}': Affected intermediate results are reset.",
    'Hinweis: Konnte {} in processed/osm nicht löschen: {}':
        'Note: Could not delete {} in processed/osm: {}',
    'Hinweis: Konnte OSM-Netzordner nicht löschen: {}':
        'Note: Could not delete OSM network folder: {}',
    'Hinweis: Konnte {} nicht löschen: {}':
        'Note: Could not delete {}: {}',
    'GADM-Eingaben haben sich geändert. Modell 1 und die Folgeschritte werden neu berechnet.':
        'GADM inputs have changed. Model 1 and the subsequent steps are recalculated.',
    'Für den bisherigen Lauf fehlen GADM-Quellangaben. Modell 1 und die Folgeschritte werden neu berechnet.':
        'GADM source details are missing for the previous run. Model 1 and the subsequent steps are recalculated.',
    'Starte QGIS-Schritt {}/{}: {} ({}) ...':
        'Starting QGIS step {}/{}: {} ({}) ...',
    '{} (wiederverwendet)':
        '{} (reused)',
    '{}: vorhandene, vollständige Outputs werden wiederverwendet.':
        '{}: existing, complete outputs are reused.',
    'OSM-Straßennetz & POIs (hierarchisches Netz, Fähren & Einrichtungen)':
        'OSM road network & POIs (hierarchical network, ferries & facilities)',
    'Modell 5 (Landesweit) – Innergemeindliche Zentralitäten':
        'Model 5 (Nationwide) – Intra-Municipal Centralities',
    'Starte Modell 5 (Landesweit) – Innergemeindliche Zentralitätsschätzung ...':
        'Starting Model 5 (Nationwide) – Intra-municipal centrality estimation ...',
    'Modell 5 (Landesweit) – Innergemeindliche Zentralitätsschätzung erfolgreich abgeschlossen: {}':
        'Model 5 (Nationwide) – Intra-municipal centrality estimation completed: {}',
    'Warnung bei landesweiter Intensitätsschätzung: {}':
        'Warning during nationwide intensity estimation: {}',
    '{} ({}) erfolgreich abgeschlossen. Starte nächsten Schritt: {} ...':
        '{} ({}) completed. Starting next step: {} ...',
    'OSM-Straßennetz & POIs (wiederverwendet)':
        'OSM road network & POIs (reused)',
    'OSM-Straßennetz & POIs (hierarchisches Netz, Fähren & Einrichtungen): vorhandene Outputs werden wiederverwendet.':
        'OSM road network & POIs (hierarchical network, ferries & facilities): existing outputs are reused.',
    'Exporte und Projektaufbereitung (wiederverwendet)':
        'Exports and project preparation (reused)',
    'Exporte, Shapefiles/GeoJSON und Styles bereits aktuell – übersprungen.':
        'Exports, shapefiles/GeoJSON and styles already up to date – skipped.',
    'Zentralitäten-Punkte extrahiert ({} Punkte) in {}: {}':
        'Centrality points extracted ({} points) in {}: {}',
    'Hinweis beim Erstellen von zone_pa_ia1_ia2_points.gpkg: {}':
        'Note while creating zone_pa_ia1_ia2_points.gpkg: {}',
    'Koordinatensystem für {}.gpkg auf {} gesetzt.':
        'Coordinate reference system of {}.gpkg set to {}.',
    'Warnung beim Kopieren von Model 2 Flächen-Style: {}':
        'Warning while copying Model 2 area style: {}',
    'Warnung beim Kopieren von Model 2 Punkt-Style: {}':
        'Warning while copying Model 2 point style: {}',
    'Warnung beim Kopieren von Model 5 Flächen-Style: {}':
        'Warning while copying Model 5 area style: {}',
    'POI-QML-Style kopiert: {}':
        'POI QML style copied: {}',
    'Warnung beim Kopieren von POI-Point-Style: {}':
        'Warning while copying POI point style: {}',
    'Warnung beim Kopieren von Model 5 Zentralitäten-Punkt-Style: {}':
        'Warning while copying Model 5 centrality point style: {}',
    'QML-Style kopiert: {}':
        'QML style copied: {}',
    'Warnung beim Kopieren von Nationwide-Punkt-Style: {}':
        'Warning while copying nationwide point style: {}',
    'Warnung beim Kopieren von Punkt-Style: {}':
        'Warning while copying point style: {}',
    'Warnung beim Kopieren von Flächen-Style: {}':
        'Warning while copying area style: {}',
    'Intensity QML-Style kopiert: {}':
        'Intensity QML style copied: {}',
    'Warnung beim Kopieren von Intensity-Style: {}':
        'Warning while copying intensity style: {}',
    'Population Raster QML-Style kopiert: {}':
        'Population raster QML style copied: {}',
    'Warnung beim Kopieren von Pop-Raster-Style: {}':
        'Warning while copying population raster style: {}',
    'ADM{} QML-Style kopiert: {}':
        'ADM{} QML style copied: {}',
    'Warnung beim Kopieren von ADM{}-Style: {}':
        'Warning while copying ADM{} style: {}',
    'Visum-Shapefile exportiert: {}':
        'Visum shapefile exported: {}',
    'Visum-POI-Shapefile exportiert: {}':
        'Visum POI shapefile exported: {}',
    'Visum-POI-GeoJSON exportiert: {}':
        'Visum POI GeoJSON exported: {}',
    'Master QGIS-Projekt erzeugt (lokales KOS, OpenStreetMap): {}':
        'Master QGIS project created (local CRS, OpenStreetMap): {}',
    'Hinweis beim Erzeugen des Master-QGIS-Projekts: {}':
        'Note while creating the master QGIS project: {}',
    'GeoJSON für Visum-POI-Import aktualisiert: {}':
        'GeoJSON for Visum POI import updated: {}',
    '{}: Ohne Geometrie übersprungen.':
        '{}: Skipped because it has no geometry.',
    'Polygon oder MultiPolygon erwartet.':
        'Polygon or MultiPolygon expected.',
    'Fläche konnte nicht sicher repariert werden.':
        'The area could not be repaired safely.',
    '{}: Ungültige Fläche repariert.':
        '{}: Invalid area repaired.',
    'Punktgeometrie erwartet.':
        'Point geometry expected.',
    '{}: Höhenkoordinate entfernt (2D-Import).':
        '{}: Z coordinate removed (2D import).',
    'Koordinaten sind nicht endlich.':
        'Coordinates are not finite.',
    'Ungültige Geometrie.':
        'Invalid geometry.',
    '{}, Datensatz {} (Index {}), Kategorie {}':
        '{}, record {} (index {}), category {}',
    'Prüfe alle POIs und Verwaltungsflächen vor dem Import...':
        'Checking all POIs and administrative areas before the import...',
    '{}: Lade und prüfe Kategorie {}...':
        '{}: Loading and checking category {}...',
    'Koordinatensystem fehlt; eine sichere automatische Zuordnung ist nicht möglich.':
        'Coordinate reference system missing; it cannot be assigned automatically with certainty.',
    '{}: {} Datensätze geprüft.':
        '{}: {} records checked.',
    '{}, Kategorie {}: {}':
        '{}, category {}: {}',
    '{}: {} von {} Datensätzen geprüft...':
        '{}: {} of {} records checked...',
    'Keine passenden POI- oder Verwaltungsflächen-Shapefiles gefunden.':
        'No matching POI or administrative area shapefiles found.',
    'Keine importierbaren POIs oder Verwaltungsflächen vorhanden.':
        'No importable POIs or administrative areas available.',
    'POI-Vorprüfung: {} importierbar, {} Korrekturen, {} Fehler. Bericht: {}':
        'POI pre-check: {} importable, {} corrections, {} errors. Report: {}',
    'POI-Vorprüfung fehlgeschlagen. Es wurden keine POIs importiert.':
        'POI pre-check failed. No POIs were imported.',
    'Vollständiger Prüfbericht: {}':
        'Full check report: {}',
    'POI-Import: {} Datensätze aus {} in Kategorie {} importiert.':
        'POI import: {} records from {} imported into category {}.',
    'POI-Import: {} von {} Datensätzen importiert ({}).':
        'POI import: {} of {} records imported ({}).',
    'Starte POI-Import und Import der Verwaltungsflächen...':
        'Starting import of POIs and administrative areas...',
    '{}, Kategorie {}: Visum-Geodaten-Import fehlgeschlagen: {}':
        '{}, category {}: Visum geodata import failed: {}',
    'POI-Import abgeschlossen: {} POIs und Verwaltungsflächen importiert.':
        'POI import completed: {} POIs and administrative areas imported.',
    'IV-Umlegung für Nachfragesegmente {} nicht eindeutig gefunden (Kommentar: {}, Treffer: {}).':
        'PrT assignment for demand segments {} not found unambiguously (comment: {}, matches: {}).',
    'IV-Umlegung: Nachfragesegmente {} aus Vorlage zugewiesen.':
        'PrT assignment: Demand segments {} assigned from template.',
    'Einzelne PBF-Datei wird kopiert (kein Merge notwendig): {} -> {}':
        'Copying single PBF file (no merge required): {} -> {}',
    'Einzelne PBF-Datei kopiert':
        'Single PBF file copied',
    'Zusammenführen von {}: {} OSM-Objekte verarbeitet...':
        'Merging {}: {} OSM objects processed...',
    'Starte Zusammenführen von PBF {}/{}: {}':
        'Merging PBF {}/{}: {}',
    "Erzeuge räumlichen Index für Layer '{}'...":
        "Creating spatial index for layer '{}'...",
    'Hinweis beim Erzeugen des räumlichen Index: {}':
        'Note while creating the spatial index: {}',
    "QGIS PROJ-Datenbank konnte das Ziel-CRS '{}' nicht auflösen (PROJ_DATA={}). Bitte PANDO neu starten.":
        "The QGIS PROJ database could not resolve the target CRS '{}' (PROJ_DATA={}). Please restart PANDO.",
    'Hinweis: Temporäre Raster-Datei fehlte ({}). Erzeuge Fallback-Raster und wiederhole Modellschritt...':
        'Note: Temporary raster file was missing ({}). Creating fallback raster and repeating the model step...',
    'Skript kopiert nach QGIS-Profil: {}':
        'Script copied to QGIS profile: {}',
    'Warnung: Skript konnte nicht nach {} kopiert werden: {}':
        'Warning: Script could not be copied to {}: {}',
    'Modell kopiert nach QGIS-Profil: {}':
        'Model copied to QGIS profile: {}',
    'Warnung: Modell konnte nicht nach {} kopiert werden: {}':
        'Warning: Model could not be copied to {}: {}',
    'Projektordner fehlt: {}':
        'Project folder missing: {}',
    'Projektmanifest nicht lesbar: {}':
        'Project manifest not readable: {}',
    '{}: Ergebnisse fehlen oder müssen neu berechnet werden.':
        '{}: Results are missing or must be recalculated.',
    '{}: Berechnungsparameter {} fehlt oder ist ungültig.':
        '{}: Calculation parameter {} is missing or invalid.',
    'Ergebnisdatei fehlt: {}':
        'Result file missing: {}',
    'Zentralitätsänderungen müssen zuerst neu berechnet werden (Schritt 6).':
        'Centrality changes must be recalculated first (step 6).',
    'Keine Geometrien für den angeforderten Berichtsraum vorhanden.':
        'No geometries available for the requested report area.',
    'Berichtsraum konnte nicht vereinigt werden.':
        'The report area could not be merged.',
    'Keine innerörtlichen Zentralitäten mit Intensität im Planungsraum vorhanden.':
        'No intra-municipal centralities with an intensity in the planning area.',
    'Keine Einwohnerdaten im größten Berichtsausschnitt vorhanden.':
        'No population data in the largest report extent.',
    'Die Legende ist breiter als die verfügbare Grafik.':
        'The legend is wider than the available figure.',
    'Ungültiges Projekt-Koordinatensystem.':
        'Invalid project coordinate reference system.',
    'ZoneType fehlt in zone_type_selected.gpkg.':
        'ZoneType is missing in zone_type_selected.gpkg.',
    'Grafikparameter für Erreichbarkeit fehlen.':
        'Graphic parameters for accessibility are missing.',
    'Grafikparameter für Zentrale Orte / Luftlinienverbindungen / VFS fehlen.':
        'Graphic parameters for central places / direct lines / connection function levels are missing.',
    'Die Visum-Grafikparameter enthalten keine Legende.':
        'The Visum graphic parameters contain no legend.',
    'Die Visum-Grafikparameter enthalten keine Darstellung für aktive Bezirke.':
        'The Visum graphic parameters contain no display settings for active zones.',
    'Das Koordinatensystem des fertigen Visum-Modells ist ungültig.':
        'The coordinate reference system of the finished Visum model is invalid.',
    'ZoneType fehlt in den ausgewählten Planungs- und Einflussräumen.':
        'ZoneType is missing in the selected planning and impact areas.',
    'Kein gültiger Visum-Kartenausschnitt: {}':
        'No valid Visum map extent: {}',
    'Die Zielschritte 82 bis 85 fehlen im Visum-Verfahrensablauf des Modells.':
        'Target steps 82 to 85 are missing in the Visum procedure sequence of the model.',
    'QGIS-Python ist nicht verfügbar.':
        'QGIS Python is not available.',
    'Ungültiger Kartenlayer: {}':
        'Invalid map layer: {}',
    'Projektpfade gesetzt (Fallback): {}':
        'Project paths set (fallback): {}',
    "Visum-Sprache auf '{}' umgestellt.":
        "Visum language switched to '{}'.",
    'Strecken-Layer in Visum ausgeblendet (DRAW = 0).':
        'Link layer hidden in Visum (DRAW = 0).',
    'Fehler beim Ausblenden von Links: {}':
        'Error while hiding links: {}',
    'Fehler beim Ausblenden von {}: {}':
        'Error while hiding {}: {}',
    'Strecken- und Wunschlinien-Layer in Visum erfolgreich ausgeblendet.':
        'Link and desire line layers hidden in Visum.',
    'Hinweis beim Ausblenden von Strecken/Wunschlinien in Visum: {}':
        'Note while hiding links/desire lines in Visum: {}',
    'Schritt 1/7: Strecken und Verkehrszellen importieren':
        'Step 1/7: Import links and traffic zones',
    'Verkehrszellen einlesen & Projektion ermitteln':
        'Read traffic zones & determine projection',
    'Visum COM-Instanz initialisieren':
        'Initialise Visum COM instance',
    'Starte frische Visum COM-Instanz...':
        'Starting new Visum COM instance...',
    'Schritt 1: Importiere OSM-Streckennetz':
        'Step 1: Importing OSM link network',
    'OSM-Streckennetz importieren (OSM-Importer)':
        'Import OSM link network (OSM importer)',
    'UTM-Projektion & Flächenzuweisung':
        'UTM projection & area assignment',
    'Koordinaten auf UTM transformieren':
        'Transform coordinates to UTM',
    'Flächengeometrien zuweisen':
        'Assign area geometries',
    'Schritt 1 abgeschlossen':
        'Step 1 completed',
    'Schritt 2/7: Anbindungsknoten werden abgeleitet':
        'Step 2/7: Deriving access nodes',
    'Schritt 2/7: Anbindungsknoten ableiten':
        'Step 2/7: Derive access nodes',
    'Verfahrensdatei laden':
        'Load procedure file',
    'Einbahnstraßen & Fährverbindungen (1/6)':
        'One-way roads & ferry connections (1/6)',
    'Fährverbindungen vorbereiten (1/6)':
        'Prepare ferry connections (1/6)',
    'Netzanalyse: Rampen & Knotentypen (2/6)':
        'Network analysis: ramps & node types (2/6)',
    'Rampenverbindungen analysieren (2/6)':
        'Analyse ramp connections (2/6)',
    'U-Turns identifizieren':
        'Identify U-turns',
    'Knotentypen der Kreuzungen (3/6)':
        'Node types of junctions (3/6)',
    'Testumlegung zur Ausdünnung':
        'Test assignment for thinning',
    'Ausdünnung abgeschlossen':
        'Thinning completed',
    'Temporäre Objekte aufräumen':
        'Clean up temporary objects',
    'Schritt 2 abgeschlossen':
        'Step 2 completed',
    'Schritt 3/7: Streckentypen werden umstrukturiert':
        'Step 3/7: Restructuring link types',
    'Schritt 3/7: Streckentypen umstrukturieren':
        'Step 3/7: Restructure link types',
    'Master-Streckentypen initialisieren':
        'Initialise master link types',
    'Ziel-Streckentypen laden (Phase 1)':
        'Load target link types (phase 1)',
    'Streckenzuweisung Hauptnetz (Phase 2)':
        'Link assignment main network (phase 2)',
    'Qualitätsprüfung & Speichern (Phase 4)':
        'Quality check & saving (phase 4)',
    'Schritt 3 abgeschlossen':
        'Step 3 completed',
    'Schritt 4/7: Anbindungen werden generiert':
        'Step 4/7: Generating connectors',
    'Schritt 4/7: Anbindungen generieren':
        'Step 4/7: Generate connectors',
    'Distanzberechnung der Bezirke':
        'Distance calculation for zones',
    'Distanzberechnung zu Zugangsknoten':
        'Distance calculation to access nodes',
    'Nah- und Fernbereich klassifizieren':
        'Classify near and far range',
    'Anbindungen Nahbereich (Typ 0)':
        'Connectors near range (type 0)',
    'Anbindungen Fernbereich (Typ 9)':
        'Connectors far range (type 9)',
    'Vollständigkeitsprüfung aller Bezirke':
        'Completeness check of all zones',
    'Zuordnung aller Bezirke abgeschlossen':
        'Assignment of all zones completed',
    'Bereinigung temporärer Objekte':
        'Clean-up of temporary objects',
    'Schritt 4 abgeschlossen':
        'Step 4 completed',
    'Schritt 5/7: Luftlinienmatrizen werden berechnet':
        'Step 5/7: Calculating direct line matrices',
    'Schritt 5/7: Luftlinienmatrizen berechnen':
        'Step 5/7: Calculate direct line matrices',
    'Matrizen exportieren (n = 1)':
        'Export matrices (n = 1)',
    'Matrizen in Visum einlesen (n = 1)':
        'Read matrices into Visum (n = 1)',
    'Matrizen exportieren (n = 2 & 5)':
        'Export matrices (n = 2 & 5)',
    'Matrizen-Übersicht prüfen':
        'Check matrix overview',
    'Schritt 5 abgeschlossen':
        'Step 5 completed',
    'Schritt 6/7: Verfahrensablauf wird ausgeführt':
        'Step 6/7: Executing procedure sequence',
    'Schritt 6/7: Verfahrensablauf ausführen':
        'Step 6/7: Execute procedure sequence',
    'PUTCAR auf Streckentypen belegt':
        'PUTCAR assigned to link types',
    'Nachfragematrizen verknüpfen':
        'Link demand matrices',
    'Schritt 6/7: POIs und Verwaltungsflächen importieren':
        'Step 6/7: Import POIs and administrative areas',
    'POI-Daten laden und importieren':
        'Load and import POI data',
    'POI-Import abgeschlossen':
        'POI import completed',
    'Führe Verfahrensablauf aus...':
        'Executing procedure sequence...',
    'Visum-Verfahrensablauf berechnen (Umlegungen)':
        'Calculate Visum procedure sequence (assignments)',
    'Visum-Verfahrensablauf vollständig abgeschlossen.':
        'Visum procedure sequence completed.',
    'Schritt 6/7: Verfahrensablauf abgeschlossen':
        'Step 6/7: Procedure sequence completed',
    'Modellversion speichern':
        'Save model version',
    'Schritt 6 abgeschlossen':
        'Step 6 completed',
    'Schritt 7/7: Grafikparameter werden angewendet':
        'Step 7/7: Applying graphic parameters',
    'Schritt 7/7: Grafikparameter anwenden':
        'Step 7/7: Apply graphic parameters',
    'Ausschnitt Land speichern':
        'Save country extent',
    'Ausschnitt Untersuchungsraum speichern':
        'Save study area extent',
    'Grafikparameter Erreichbarkeit speichern':
        'Save accessibility graphic parameters',
    'Grafikparameter Strecken speichern':
        'Save link graphic parameters',
    'Grafikparameter Luftlinien speichern':
        'Save direct line graphic parameters',
    'Grafikparameter Zugangsknoten speichern':
        'Save access node graphic parameters',
    'Knoten-Filter im Netz aktivieren':
        'Activate node filter in network',
    'Netz-Filter aktiviert':
        'Network filter activated',
    'Schritt 7 abgeschlossen':
        'Step 7 completed',
    'Visum-Verarbeitung vollständig abgeschlossen':
        'Visum processing completed',
    'Hinweis beim Freigeben von COM: {}':
        'Note while releasing COM: {}',
    'Lokal angepasst ({} Commit(s) voraus, {} Datei(en) geändert).':
        'Locally modified ({} commit(s) ahead, {} file(s) changed).',
    'Sie verwenden die aktuellste Version ({} Datei(en) lokal angepasst).':
        'You are using the latest version ({} file(s) modified locally).',
    'Lokale Version ist aktuell ({} Commit(s) voraus).':
        'Local version is up to date ({} commit(s) ahead).',
    'Git ist auf diesem System nicht installiert.':
        'Git is not installed on this system.',
    '{} fehlende Datei(en) wiederhergestellt.':
        '{} missing file(s) restored.',
    'PANDO erfolgreich auf den neuesten Stand aktualisiert.':
        'PANDO was updated to the latest version.',
    'Repository ist aktuell.':
        'Repository is up to date.',
    'Fehler beim Ausführen des Updates.':
        'Error while running the update.',
    'Keine registrierte Visum-COM-Version gefunden. Bitte die Visum-Installation über das PTV-Setup reparieren bzw. die COM-Registrierung prüfen.':
        'No registered Visum COM version found. Please repair the Visum installation via the PTV setup or check the COM registration.',
    'Ungültige registrierte Visum-Version: {}':
        'Invalid registered Visum version: {}',
    'Visum konnte über {} nicht gestartet werden: {}. Bitte Visum-Installation und COM-Registrierung prüfen.':
        'Visum could not be started via {}: {}. Please check the Visum installation and COM registration.',
    '[Messung] Start: {}':
        '[Timing] Start: {}',
    '[Messung] Abgebrochen: {} | Dauer {} s':
        '[Timing] Cancelled: {} | Duration {} s',
    '[Messung] Ende: {} | Dauer {} s':
        '[Timing] End: {} | Duration {} s',
    '[Diagnose] {}: Anzahl {} nicht verfügbar: {}':
        '[Diagnostics] {}: Number of {} not available: {}',
    '[Diagnose] Netzbestand {}: {}':
        '[Diagnostics] Network contents {}: {}',
    'Verkehrszellen & Hauptverkehrszellen einlesen':
        'Read traffic zones & main traffic zones',
    'Verkehrszellennetzdatei erzeugen':
        'Create traffic zone network file',
    'Verkehrszellen additiv einlesen':
        'Add traffic zones',
    'Hauptverkehrszellengeometrien zuweisen':
        'Assign main traffic zone geometries',
    'Erreichbarkeit via Isochronen (4/6)':
        'Accessibility via isochrones (4/6)',
    'Zugangsknoten clustern (5/6)':
        'Cluster access nodes (5/6)',
    'Clustere Knotentyp {} (5/6)':
        'Cluster node type {} (5/6)',
    'Hilfsnetz & Zugangsknoten erzeugen (6/6)':
        'Create auxiliary network & access nodes (6/6)',
    'Hilfsstrecken bereinigen (Phase 0)':
        'Clean up auxiliary links (phase 0)',
    'Streckenzuweisung {}':
        'Link assignment {}',
    'Nebennetz: Residential, Blocked, Ferry (Phase 3)':
        'Secondary network: Residential, Blocked, Ferry (phase 3)',
    'Anbindungen Typ {} gespeichert':
        'Connectors type {} saved',
    'Anbindungsdateien einlesen':
        'Read connector files',
    'Delaunay-Triangulation (Durchlauf 1: n = 1)':
        'Delaunay triangulation (pass 1: n = 1)',
    'Nachbarschaftsgrade (Durchlauf 2: n = 2 & 5)':
        'Neighbourhood degrees (pass 2: n = 2 & 5)',
    'Delaunay-Nachbarschaften {}':
        'Delaunay neighbourhoods {}',
    'Nachfragesegmente & Modi einrichten':
        'Set up demand segments & modes',
    'Nachfragesegmente anlegen':
        'Create demand segments',
    'Verfahrensablauf-Operationen belegen':
        'Configure procedure sequence operations',
    'Modellversion vorbereiten':
        'Prepare model version',
    'Ausschnitts-Grafikparameter anwenden':
        'Apply map extent graphic parameters',
    'Untersuchungsgebiet ausschneiden':
        'Clip study area',
    'Kernzone PA + IA1 ausschneiden':
        'Clip core zone PA + IA1',
    'POI-Extraktion vorbereiten':
        'Prepare POI extraction',
    'Study Area ausschneiden':
        'Clip study area',
    'Vorbereitung':
        'Preparation',
    'Ausschlussradius [m]':
        'Exclusion radius [m]',
    'Mindest-Intensität landesweit':
        'Minimum intensity nationwide',
    'Mindest-Intensität Stufe 3':
        'Minimum intensity level 3',
    'Hauptnetz-Startknoten {} erreicht {} Knoten ({}).':
        'Main network start node {} reaches {} nodes ({}).',
    'Außenraum nicht eindeutig aus den gewählten OSM-Gebieten bestimmbar: {}':
        'The external area cannot be determined unambiguously from the selected OSM areas: {}',
    'Kartenlegende überschreitet die maximale Berichtsgrafikhöhe: {}':
        'The map legend exceeds the maximum figure height of the report: {}',
    'Visum hat keine Grafik erzeugt: {}':
        'Visum did not create a figure: {}',
    'QGIS-Kartenexport fehlgeschlagen: {}':
        'QGIS map export failed: {}',
    'FEHLER: {}':
        'ERROR: {}',
    'Fehler: {}':
        'Error: {}',
    'Warnung: {}':
        'Warning: {}',
    'heute':
        'today',
    'Schritt 0: Start':
        'Step 0: Start',
    'Schritt 1: Ortssuche':
        'Step 1: Place Search',
    'Schritt 2: PBF-Daten':
        'Step 2: PBF Data',
    'Schritt 3: Modellraum':
        'Step 3: Model Area',
    'Schritt 4: QGIS-Modell':
        'Step 4: QGIS Model',
    'Schritt 5: Visum-Import':
        'Step 5: Visum Import',
    'Schritt 6: Ergebnisse':
        'Step 6: Results',
    'Schritt {}':
        'Step {}',
    'Planungsraum':
        'Planning area',
    'Einflussraum {}':
        'Impact area {}',
    'Metropole':
        'Metropolis',
    'Oberzentrum':
        'Higher-order centre',
    'Mittelzentrum':
        'Middle-order centre',
    'Grundzentrum':
        'Basic centre',
    'Gemeinde':
        'Municipality',
    'Behörden & Dienstleistungen':
        'Public authorities & services',
    'Bildung':
        'Education',
    'Einzelhandel & Nahversorgung':
        'Retail & local supply',
    'Freizeit & Kultur':
        'Leisure & culture',
    'Gesundheit & Soziales':
        'Health & social services',
    '0 Einw. (unbewohnt)':
        '0 inh. (uninhabited)',
    '0.1 - 1 Einw./Rasterzelle (sehr gering)':
        '0.1 - 1 inh./raster cell (very low)',
    '{} Einw./Rasterzelle (Median)':
        '{} inh./raster cell (median)',
    '{} Einw./Rasterzelle (dicht)':
        '{} inh./raster cell (dense)',
    '{} Einw./Rasterzelle (sehr dicht)':
        '{} inh./raster cell (very dense)',
    '{} Einw./Rasterzelle (urban)':
        '{} inh./raster cell (urban)',
    '{} Einw./Rasterzelle (Kernstadt)':
        '{} inh./raster cell (city core)',
    '{} Einw./Rasterzelle (Hochverdichtet)':
        '{} inh./raster cell (highly dense)',
    '{} Einw./Rasterzelle':
        '{} inh./raster cell',
    'Running {}':
        'Running {}',
    'Pipeline vollständig abgeschlossen':
        'Pipeline completed',
    '--- Setup vor Verfahrensstart erfolgreich abgeschlossen! ---':
        '--- Setup before the procedure start completed ---',
}
