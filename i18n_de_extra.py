"""German copy for pages that so far existed only in English (templates) plus small shared strings."""

TEMPLATES_PAGE = {
    "title": "Kostenlose n8n-Vorlagen — Desire Agency",
    "description": "Drei kostenlose n8n-Workflow-Vorlagen: eine tägliche RSS-Digest-E-Mail, ein Formular, das in Google Sheets schreibt, und ein Erreichbarkeits-Alarm für Websites. Zugangsdaten in den Dateien sind nur Platzhalter.",
}

TEMPLATES = {
    "rss-daily-digest-email": {
        "title": "RSS zu täglicher Digest-E-Mail",
        "summary": "Einmal täglich (standardmäßig 07:00 in der Zeitzone der n8n-Instanz, hier auf Europe/Lisbon gesetzt) liest der Workflow einen RSS-Feed, baut eine HTML-Liste mit bis zu 20 Einträgen und verschickt den Digest per E-Mail.",
        "steps": [
            "In n8n: … → Import from File (oder Add workflow → Import) und die workflow.json auswählen.",
            "Read RSS feed öffnen und https://example.com/feed.xml durch die URL deines Feeds ersetzen. Dieselbe URL im Code-Node eintragen, wenn sie in der E-Mail erscheinen soll (feedUrl).",
            "In n8n eine SMTP-Zugangsdaten-Konfiguration (Credential) deines Mail-Anbieters anlegen. Send digest email öffnen, das Platzhalter-Credential entfernen und deines zuweisen.",
            "From und To setzen. Bei Bedarf den Zeitplan unter Every day at 07:00 ändern (die Uhrzeit folgt der Workflow-Zeitzone unter Settings).",
            "Auf Test workflow klicken, die E-Mail prüfen, dann Activate. Solange der Test nicht funktioniert, den Workflow inaktiv lassen.",
        ],
        "notes": [
            "Der Code-Node maskiert Titel und Links, bevor das HTML gebaut wird.",
            "Auch bei leerem Feed geht eine kurze „keine Einträge“-E-Mail raus, damit ein stiller Ausfall leichter auffällt.",
            "Die benötigten n8n-Nodes sind eingebaut: Schedule Trigger, RSS Read, Code, Send Email.",
        ],
        "credentials": "SMTP-Konto (Platzhalter)",
    },
    "form-to-google-sheet-notification": {
        "title": "Formular zu Google Sheet und Benachrichtigung",
        "summary": "Ein n8n-Formular erfasst Name, E-Mail und Nachricht. Jede Einsendung wird an ein Google Sheet angehängt, danach geht eine Benachrichtigungs-E-Mail raus.",
        "steps": [
            "In Google Sheets eine Tabelle mit einem Tabellenblatt namens Submissions anlegen.",
            "In Zeile 1 genau diese Überschriften eintragen: submitted_at, name, email, message.",
            "Die Tabellen-ID aus der URL kopieren (https://docs.google.com/spreadsheets/d/<ID>/edit).",
            "In n8n: … → Import from File und die workflow.json auswählen.",
            "Append to Google Sheet öffnen, PLACEHOLDER_SPREADSHEET_ID durch deine ID ersetzen und ein in n8n angelegtes Google-Sheets-OAuth2-Credential zuweisen (das Google-Konto muss Zugriff auf die Tabelle haben).",
            "Ein SMTP-Credential anlegen, es Send notification email zuweisen und From und To setzen.",
            "Contact form öffnen, den Workflow speichern und die von n8n angezeigte Formular-URL kopieren. Einen Testeintrag senden. Tabelle und Posteingang prüfen, dann Activate.",
        ],
        "notes": [
            "Die Feldbezeichnungen des Formulars (Name, Email, Message) müssen zu den Ausdrücken in den Sheet- und E-Mail-Nodes passen. Wenn du sie im Formular änderst, ändere sie an beiden Stellen.",
            "Der Pfad-Slug des Formulars ist contact-form (in den Optionen des Form Trigger). Ändere ihn, falls du diesen Pfad schon verwendest.",
            "Die benötigten n8n-Nodes sind eingebaut: Form Trigger, Google Sheets, Send Email.",
        ],
        "credentials": "Google-Sheets-Konto (Platzhalter) und SMTP-Konto (Platzhalter)",
    },
    "website-uptime-check-alert": {
        "title": "Erreichbarkeitsprüfung einer Website mit Alarm",
        "summary": "Alle 5 Minuten ruft der Workflow eine URL ab. Ist der HTTP-Status nicht 200 oder kommt gar kein Status zurück (Timeout oder Netzwerkfehler), wartet er 60 Sekunden und ruft die URL erneut ab. Eine Alarm-E-Mail geht nur raus, wenn auch die zweite Prüfung fehlschlägt. Ein 200 bei einer der beiden Prüfungen löst keine E-Mail aus.",
        "steps": [
            "In n8n: … → Import from File und die workflow.json auswählen.",
            "Request website und Retry request website öffnen und https://example.com/ in beiden Nodes durch die zu prüfende URL ersetzen. Dieselbe URL auch in Betreff und Text von Send down alert ersetzen.",
            "In n8n ein SMTP-Credential anlegen, es Send down alert zuweisen (das Platzhalter-Credential entfernen) und From und To setzen.",
            "Die Standard-Wartezeit vor dem zweiten Versuch beträgt 60 Sekunden. Zum Ändern den Node Wait 60 seconds öffnen und Amount und Unit anpassen.",
            "Optional das Intervall in Every 5 minutes, das Timeout von 10 Sekunden oder die If-Bedingungen anpassen, falls du auch andere 2xx-Codes akzeptieren willst.",
            "Einen Test gegen eine URL laufen lassen, die du kontrollierst (oder vorübergehend auf einen Pfad zeigen, der 404 liefert), um Wartezeit und Alarm zu sehen. Danach auf die echte URL umstellen und Activate.",
        ],
        "notes": [
            "Nach der ersten fehlgeschlagenen Prüfung wartet der Workflow 60 Sekunden und ruft die URL erneut ab. Der Alarm geht nur raus, wenn auch diese zweite Prüfung fehlschlägt (Status ungleich 200 oder fehlender Status).",
            "Die HTTP-Nodes nutzen „full response“, „never error“ und onError: continueRegularOutput, damit ein 4xx/5xx oder eine fehlgeschlagene Anfrage ausgewertet werden kann, statt den Workflow zu stoppen.",
            "Das ist eine einfache lokale Prüfung, kein gehosteter Überwachungsdienst. Sie läuft nicht, solange n8n gestoppt ist, und misst keine Verfügbarkeitsprozente.",
            "Die benötigten n8n-Nodes sind eingebaut: Schedule Trigger, HTTP Request, If, Wait, Send Email.",
        ],
        "credentials": "SMTP-Konto (Platzhalter)",
    },
}

# Stack items: (name, description per language)
STACK_DESC = {
    "en": ["build.py, desks, reports", "Hosting, HTTPS", "Workflows, templates", "Weekly analysis", "Products", "Newsletter"],
    "de": ["build.py, Desks, Berichte", "Hosting, HTTPS", "Workflows, Vorlagen", "Wöchentliche Analyse", "Produkte", "Newsletter"],
}
