#!/usr/bin/env python3
"""Erzeugt agb.html und avv.html (AGB für Unternehmer, AV-Vertrag mit digitaler Annahme)
im gemeinsamen Design. Aufruf im Repo-Root:  python3 _build/build-legal.py
ENTWURF: vor Veröffentlichung rechtlich prüfen lassen (siehe Hinweis in der Übergabe)."""
import importlib.util, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("bp", ROOT / "_build" / "build-pages.py")
bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)

STAND = "16.12.2026"
AGB_V = "agb-v1-2026-12-16"
AVV_V = "avv-v2-2027-01-02"
AVV_STAND = "02.01.2027"

def head(title, desc, slug):
    h = bp.HEAD.format(title=title, desc=desc, slug=slug, image="og-image.jpg", schema="")
    h = re.sub(r'<script type="application/ld\+json">\s*</script>\s*', "", h)
    return h.replace('<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">',
                     '<meta name="robots" content="noindex, follow">')

FOOT = "</main>" + bp.FOOT[bp.FOOT.index("</main>"):].replace("{today_de}", bp.TODAY_DE).split("</main>", 1)[1]
FOOT = FOOT.replace("{{", "{").replace("}}", "}")

def page(slug, title, desc, h1, intro, body):
    return (head(title, desc, slug) + f'''
<section class="sub-hero"><div class="wrap">
  <p class="crumbs"><a href="/">Start</a> › {h1}</p>
  <h1>{h1}</h1>
  {intro}
</div></section>
<section class="tight" style="padding-top:0"><div class="wrap"><div class="prose legal">
{body}
</div></div></section>
''' + FOOT)

# ------------------------------------------------------------------ AGB
AGB = '''
<h2>1. Geltungsbereich</h2>
<p>1.1 Diese Allgemeinen Geschäftsbedingungen gelten für alle Verträge zwischen Marc Nothelfer, AIclicks, Pirolweg 8, 88048 Friedrichshafen („AIclicks“) und seinen Kunden über die Erstellung von Werbevideos, die Betreuung von Werbekonten (Meta, Google, Amazon, TikTok), Websites und Automatisierungen.</p>
<p>1.2 Das Angebot richtet sich ausschließlich an Unternehmer im Sinne von § 14 BGB, also an Personen und Unternehmen, die in Ausübung ihrer gewerblichen oder selbständigen Tätigkeit handeln. Verbraucher sind vom Vertragsschluss ausgeschlossen.</p>
<p>1.3 Abweichende oder ergänzende Geschäftsbedingungen des Kunden gelten nur, wenn AIclicks ihnen ausdrücklich in Textform zugestimmt hat.</p>

<h2>2. Vertragsschluss, Einstiegsangebot</h2>
<p>2.1 Ein Vertrag kommt zustande, wenn der Kunde ein Angebot von AIclicks in Textform (z. B. E-Mail, Nachricht) annimmt oder AIclicks die Bestellung des Kunden in Textform bestätigt. Die Darstellung der Leistungen und Preise auf der Website ist kein bindendes Angebot.</p>
<p>2.2 Das Einstiegsangebot „Erstes Werbevideo“ (149 € netto, bis 20 Sekunden, eine Korrekturrunde) wird einmal pro Unternehmen erstellt und begründet keine Pflicht zum Abschluss eines weiteren Vertrages; es gilt die Geld-zurück-Garantie nach Ziffer 6. Der Kunde darf das Video für sein eigenes Marketing nutzen. Ein Anspruch auf Erstellung besteht nicht; AIclicks kann Anfragen ablehnen, insbesondere bei fehlenden Rechten am Material oder bei unzulässigen Inhalten.</p>

<h2>3. Leistungen</h2>
<p>3.1 Art und Umfang der Leistung ergeben sich aus dem jeweiligen Angebot bzw. der Leistungsbeschreibung auf der Website zum Zeitpunkt der Bestellung (z. B. Einzelvideo, Starter- oder Kampagnen-Paket, Growth- oder Scale-Abo, Objekt-Vermarktung, Betreuung von Werbekonten).</p>
<p>3.2 Die Videos werden mit Hilfe von KI-Werkzeugen erstellt. AIclicks schuldet ein fertiges Video im vereinbarten Format und Umfang, nicht ein bestimmtes werbliches oder wirtschaftliches Ergebnis.</p>
<p>3.3 Inklusive sind die im Angebot genannten Korrekturrunden (Standard: zwei, gezählt ab Skript-Freigabe; Einstiegsangebote und Premium-Objektvideo: eine). Jede weitere Korrekturrunde kostet 99 € netto. Eine Korrekturrunde umfasst Änderungen an Text, Schnitt, Sprecher, Musik und Untertiteln; eine vollständig neue Konzeption ist ein neuer Auftrag.</p>
<p>3.4 Lieferzeiten (z. B. 48 Stunden, 3 bis 5 Werktage) sind Richtwerte. Sie beginnen, sobald das vollständige Material des Kunden vorliegt und, bei Vorkasse, die Zahlung eingegangen ist.</p>

<h2>4. Mitwirkung und Material des Kunden</h2>
<p>4.1 Der Kunde stellt Produktfotos, Exposés, Texte, Logos und weitere Unterlagen rechtzeitig, vollständig und in nutzbarer Qualität bereit.</p>
<p>4.2 Der Kunde versichert, dass er an dem gelieferten Material alle erforderlichen Rechte besitzt (Urheberrechte, Markenrechte, Rechte abgebildeter Personen und Grundstücke) und dass die Verwendung nicht gegen Rechte Dritter oder gegen Gesetze verstößt. Der Kunde stellt AIclicks von Ansprüchen Dritter frei, die auf einer Verletzung dieser Zusicherung beruhen, einschließlich angemessener Rechtsverteidigungskosten.</p>
<p>4.3 Der Kunde prüft jedes gelieferte Video vor der Veröffentlichung auf sachliche Richtigkeit und Zulässigkeit der Werbeaussagen (z. B. Produkteigenschaften, Preisangaben, Wettbewerbs- und Heilmittelwerberecht, bei Immobilien Angaben nach GEG). Die Verantwortung für die Veröffentlichung liegt beim Kunden.</p>

<h2>5. Preise und Zahlung</h2>
<p>5.1 Alle Preise verstehen sich netto zuzüglich der gesetzlichen Umsatzsteuer. Werbebudget (Mediabudget) zahlt der Kunde direkt an die Werbeplattform; es ist nicht Teil der Vergütung von AIclicks.</p>
<p>5.2 Einmalige Leistungen werden vorab per Rechnung bezahlt (Vorkasse). AIclicks beginnt mit der Arbeit nach Zahlungseingang. Rechnungen sind innerhalb von 7 Tagen ohne Abzug fällig, sofern nichts anderes vereinbart ist.</p>
<p>5.3 Abonnements (z. B. Growth, Scale, Objekt-Vermarktung) werden monatlich im Voraus berechnet.</p>
<p>5.4 Bei Zahlungsverzug ist AIclicks berechtigt, weitere Leistungen bis zum Zahlungseingang zurückzuhalten. Es gelten die gesetzlichen Verzugszinsen.</p>
<p>5.5 Der Kunde ist mit der Zustellung von Rechnungen per E-Mail im PDF-Format einverstanden.</p>

<h2>6. Geld-zurück-Garantie (Einstiegsangebot)</h2>
<p>6.1 Beim Einstiegsangebot „Erstes Projektvideo“ bzw. „Erstes Werbevideo“ (149 € netto, einmal pro Unternehmen) kann der Kunde innerhalb von 7 Tagen nach Lieferung per E-Mail ohne Begründung die Erstattung verlangen. AIclicks erstattet den Betrag innerhalb von 14 Tagen.</p>
<p>6.2 Mit der Erstattung entfallen die Nutzungsrechte an dem Video; der Kunde veröffentlicht es nicht und löscht vorhandene Kopien. Eine bereits erfolgte Veröffentlichung schließt die Garantie aus.</p>
<p>6.3 Bucht der Kunde innerhalb von 30 Tagen nach Lieferung das Paket „Objekt-Vermarktung“, rechnet AIclicks die 149 € voll auf den ersten Monat an. Eine Erstattung und eine Anrechnung schließen sich aus.</p>

<h2>7. Nutzungsrechte</h2>
<p>7.1 Nach vollständiger Zahlung erhält der Kunde an den gelieferten Videos ein zeitlich und räumlich unbeschränktes, übertragbares Nutzungsrecht für eigene Werbe- und Vertriebszwecke in allen Medien und auf allen Plattformen, einschließlich des Rechts zur Bearbeitung und Kürzung. Die Videos bleiben im Verhältnis der Parteien Eigentum des Kunden.</p>
<p>7.2 Rechte an Zwischenständen, Prompts, Vorlagen, Konzepten, Arbeitsabläufen und verwendeten Werkzeugen verbleiben bei AIclicks. Stimmen, Musik und KI-Figuren sind von AIclicks lizenziert; der Kunde darf sie nur innerhalb der gelieferten Videos verwenden, nicht isoliert.</p>
<p>7.3 Der urheberrechtliche Schutz rein KI-erzeugter Inhalte ist rechtlich nicht abschließend geklärt. AIclicks gewährleistet deshalb nicht, dass an den Videos Urheberrechte entstehen oder gegenüber Dritten durchsetzbar sind.</p>
<p>7.4 AIclicks darf die Videos und Ergebnisse nur mit ausdrücklicher Zustimmung des Kunden in Textform als Referenz zeigen (z. B. auf der Website oder in sozialen Medien). Für die Zustimmung kann ein Referenzrabatt vereinbart werden.</p>

<h2>8. Kennzeichnung von KI-Inhalten</h2>
<p>AIclicks kennzeichnet die Videos als KI-erstellt, soweit gesetzlich oder von Plattformen gefordert (derzeit durch einen kurzen Hinweis am Ende des Videos). Der Kunde darf diese Kennzeichnung nicht entfernen, soweit sie gesetzlich oder von der Werbeplattform vorgeschrieben ist, und beachtet bei der Veröffentlichung die Richtlinien der jeweiligen Plattform.</p>

<h2>9. Werbekonten und Plattformen</h2>
<p>9.1 Werbekonten, Pixel, Kataloge und Zugangsdaten gehören dem Kunden. AIclicks erhält nur die zur Betreuung nötigen Zugriffsrechte, nutzt sie ausschließlich für den Auftrag und gibt sie nach Vertragsende zurück bzw. der Kunde entzieht sie.</p>
<p>9.2 AIclicks schuldet keine bestimmte Reichweite, Anzahl an Anfragen, Verkäufe oder Rendite. Die Entscheidungen der Plattformen (z. B. Ablehnung von Anzeigen, Sperrung von Konten) liegen außerhalb des Einflussbereichs von AIclicks.</p>

<h2>10. Laufzeit und Kündigung</h2>
<p>10.1 Abonnements sind, soweit nicht anders vereinbart, jeweils zum Ende des laufenden Monats in Textform kündbar. Das Paket „Objekt-Vermarktung“ hat eine Mindestlaufzeit von 3 Monaten und verlängert sich danach monatlich.</p>
<p>10.2 Das Recht zur außerordentlichen Kündigung aus wichtigem Grund bleibt unberührt.</p>

<h2>11. Abnahme und Mängel</h2>
<p>11.1 Der Kunde prüft die Lieferung unverzüglich. Rügt er nicht innerhalb von 7 Tagen nach Lieferung in Textform, gilt das Video als abgenommen, sofern kein verdeckter Mangel vorliegt.</p>
<p>11.2 Bei Mängeln besserte AIclicks nach (im Rahmen der inklusiven Korrekturrunden). Gelingt die Nachbesserung nicht, gelten die gesetzlichen Rechte; subjektive Gestaltungswünsche sind kein Mangel.</p>

<h2>12. Haftung</h2>
<p>12.1 AIclicks haftet unbeschränkt bei Vorsatz und grober Fahrlässigkeit, bei Verletzung von Leben, Körper und Gesundheit und nach dem Produkthaftungsgesetz.</p>
<p>12.2 Bei leichter Fahrlässigkeit haftet AIclicks nur bei Verletzung wesentlicher Vertragspflichten (Pflichten, auf deren Erfüllung der Kunde regelmäßig vertraut), begrenzt auf den vorhersehbaren, vertragstypischen Schaden und höchstens auf die Höhe der in den letzten 12 Monaten gezahlten Vergütung. Im Übrigen ist die Haftung bei leichter Fahrlässigkeit ausgeschlossen.</p>
<p>12.3 Für Datenverlust haftet AIclicks nur in dem Umfang, der bei regelmäßiger und gefahrentsprechender Sicherung durch den Kunden nicht vermeidbar gewesen wäre.</p>

<h2>13. Datenschutz</h2>
<p>Soweit AIclicks im Auftrag des Kunden personenbezogene Daten verarbeitet (z. B. Kundenfotos mit erkennbaren Personen, Kontaktdaten, Leads aus Werbekonten), schließen die Parteien vor Beginn der Verarbeitung den <a href="/avv.html">Vertrag zur Auftragsverarbeitung</a>. Im Übrigen gilt die <a href="/datenschutz.html">Datenschutzerklärung</a>.</p>

<h2>14. Vertraulichkeit</h2>
<p>Die Parteien behandeln alle nicht öffentlichen Informationen der anderen Partei vertraulich und nutzen sie nur für den Vertragszweck. Die Pflicht gilt auch nach Vertragsende.</p>

<h2>15. Schlussbestimmungen</h2>
<p>15.1 Es gilt deutsches Recht unter Ausschluss des UN-Kaufrechts.</p>
<p>15.2 Ausschließlicher Gerichtsstand ist, soweit zulässig, der Sitz von AIclicks (Friedrichshafen).</p>
<p>15.3 Änderungen und Ergänzungen bedürfen der Textform. Das gilt auch für die Aufhebung dieser Klausel.</p>
<p>15.4 Sollte eine Bestimmung unwirksam sein, bleibt die Wirksamkeit der übrigen unberührt. Anstelle der unwirksamen Bestimmung gilt die gesetzlich zulässige Regelung, die ihrem wirtschaftlichen Zweck am nächsten kommt.</p>
<p>15.5 AIclicks darf diese AGB mit Wirkung für künftige Verträge ändern. Für laufende Verträge gilt die bei Vertragsschluss gültige Fassung.</p>
'''

AGB_PAGE = page("agb.html", "Allgemeine Geschäftsbedingungen – AIclicks",
    "Allgemeine Geschäftsbedingungen von AIclicks (Marc Nothelfer) für Unternehmer: Leistungen, Preise, Nutzungsrechte, Geld-zurück-Garantie, Haftung.",
    "Allgemeine Geschäftsbedingungen",
    f'<p class="lead">Für Unternehmer · Stand: {STAND}</p>', AGB)

# ------------------------------------------------------------------ AVV
AVV_TEXT = '''
<p class="lead">Vertrag zur Auftragsverarbeitung nach Art. 28 DSGVO · Fassung {STAND}</p>
<p><b>Zwischen</b> dem Kunden, der unten seine Angaben macht und diesen Vertrag annimmt („Verantwortlicher“ oder „Auftraggeber“), <b>und</b> Marc Nothelfer, AIclicks, Pirolweg 8, 88048 Friedrichshafen, E-Mail marc@aiclicks.de („Auftragsverarbeiter“ oder „Auftragnehmer“).</p>

<h2>1. Gegenstand und Dauer</h2>
<p>1.1 Der Auftragnehmer verarbeitet personenbezogene Daten im Auftrag des Auftraggebers, soweit dies zur Erbringung der vereinbarten Leistungen erforderlich ist (Erstellung von Werbevideos, Betreuung von Werbekonten, Websites, Automatisierungen; im Folgenden „Hauptvertrag“).</p>
<p>1.2 Die Laufzeit dieses Vertrags entspricht der Laufzeit des Hauptvertrags. Er endet automatisch mit dessen Ende, die Pflichten zu Löschung und Vertraulichkeit bestehen fort.</p>

<h2>2. Art, Zweck, Daten und Betroffene</h2>
<p>2.1 <b>Art und Zweck:</b> Erheben, Speichern, Auslesen, Verwenden, Übermitteln und Löschen von Daten zur Erstellung und Auslieferung der Werbematerialien und zur Betreuung der Werbekonten des Auftraggebers.</p>
<p>2.2 <b>Datenarten:</b> Namen, Kontaktdaten (E-Mail, Telefon) und Angaben zu Anfragen aus Lead-Formularen der Werbekonten; Bild-, Video- und Tonmaterial, soweit darauf Personen erkennbar sind; Inhalte aus Exposés (z. B. Objektadressen, Ansprechpartner); Zugangs- und Kontodaten für Werbekonten.</p>
<p>2.3 <b>Betroffene:</b> Kunden, Interessenten und Leads des Auftraggebers; Mitarbeiter und Ansprechpartner des Auftraggebers; auf Material abgebildete Personen.</p>
<p>2.4 Besondere Kategorien personenbezogener Daten (Art. 9 DSGVO) und Daten über strafrechtliche Verurteilungen sind nicht Gegenstand dieses Vertrags. Der Auftraggeber liefert solche Daten nicht.</p>
<p>2.5 <b>Datensparsamkeit:</b> Der Auftragnehmer setzt KI-Werkzeuge in erster Linie mit Produktbildern, Visualisierungen und Texten ohne Personenbezug ein. Er gibt Namen, Kontaktdaten und Lead-Listen des Auftraggebers nicht in KI-Bild- oder Videogeneratoren ein. Fotos erkennbarer Personen werden nur nach ausdrücklicher Freigabe des Auftraggebers in KI-Werkzeugen verarbeitet. In den Videogenerator Higgsfield gibt der Auftragnehmer kein Material mit Personenbezug ein, auch keine Fotos oder Videos erkennbarer Personen (Ziffer 4.1).</p>

<h2>3. Weisungen</h2>
<p>3.1 Der Auftragnehmer verarbeitet die Daten ausschließlich nach dokumentierten Weisungen des Auftraggebers, es sei denn, er ist durch Unionsrecht oder das Recht eines Mitgliedstaats zu einer anderen Verarbeitung verpflichtet. In diesem Fall teilt er dies dem Auftraggeber vorher mit, soweit das Recht dies nicht verbietet.</p>
<p>3.2 Weisungen erteilt der Auftraggeber in Textform (E-Mail genügt). Mündliche Weisungen bestätigt er unverzüglich in Textform.</p>
<p>3.3 Hält der Auftragnehmer eine Weisung für rechtswidrig, informiert er den Auftraggeber unverzüglich und darf die Ausführung aussetzen, bis die Weisung bestätigt oder geändert wird.</p>

<h2>4. Pflichten des Auftragnehmers</h2>
<p>4.1 Der Auftragnehmer verarbeitet die Daten nicht für eigene Zwecke und trainiert selbst keine KI-Modelle damit. Bei den Unterauftragsverarbeitern aus Anlage 2 wählt er, soweit der Dienst das anbietet, die Einstellung ohne Nutzung der Daten zum Training von KI-Modellen. Higgsfield behält sich nach seinen Nutzungsbedingungen vor, Eingaben und Ergebnisse zum Training seiner KI-Modelle zu nutzen; dort gibt der Auftragnehmer deshalb kein Material mit Personenbezug ein (Ziffer 2.5). Er gibt Daten nur an die in Anlage 2 genannten Unterauftragsverarbeiter weiter.</p>
<p>4.2 Er stellt sicher, dass alle zur Verarbeitung befugten Personen zur Vertraulichkeit verpflichtet sind.</p>
<p>4.3 Er trifft die in Anlage 1 beschriebenen technischen und organisatorischen Maßnahmen (Art. 32 DSGVO) und passt sie dem Stand der Technik an.</p>
<p>4.4 Er unterstützt den Auftraggeber angemessen bei der Beantwortung von Betroffenenanfragen, bei der Meldung von Datenschutzverletzungen, bei Datenschutz-Folgenabschätzungen und bei Anfragen von Aufsichtsbehörden. Anfragen Betroffener leitet er unverzüglich weiter.</p>
<p>4.5 Er meldet dem Auftraggeber Verletzungen des Schutzes personenbezogener Daten unverzüglich, in der Regel innerhalb von 48 Stunden nach Bekanntwerden.</p>
<p>4.6 Er führt ein Verzeichnis der Verarbeitungstätigkeiten nach Art. 30 Abs. 2 DSGVO.</p>

<h2>5. Unterauftragsverarbeiter</h2>
<p>5.1 Der Auftraggeber erteilt eine allgemeine Genehmigung zum Einsatz der in Anlage 2 genannten Unterauftragsverarbeiter.</p>
<p>5.2 Der Auftragnehmer informiert den Auftraggeber in Textform mindestens 14 Tage vor Einsatz eines neuen oder Austausch eines Unterauftragsverarbeiters. Der Auftraggeber kann aus wichtigem datenschutzrechtlichem Grund innerhalb dieser Frist widersprechen. Erfolgt kein Widerspruch, gilt die Änderung als genehmigt. Bei Widerspruch kann jede Partei den Hauptvertrag außerordentlich kündigen, wenn keine einvernehmliche Lösung gefunden wird.</p>
<p>5.3 Der Auftragnehmer verpflichtet jeden Unterauftragsverarbeiter vertraglich auf Datenschutzpflichten, die mit diesem Vertrag vergleichbar sind, und haftet für dessen Pflichtverletzungen nach Art. 28 Abs. 4 DSGVO.</p>

<h2>6. Übermittlung in Drittländer</h2>
<p>Eine Verarbeitung außerhalb der EU/des EWR (insbesondere in den USA) erfolgt nur, wenn die Voraussetzungen der Art. 44 ff. DSGVO erfüllt sind, also auf Grundlage eines Angemessenheitsbeschlusses (EU-US Data Privacy Framework bei zertifizierten Empfängern) oder von EU-Standardvertragsklauseln mit ergänzenden Maßnahmen. Die jeweilige Grundlage ist in Anlage 2 genannt.</p>

<h2>7. Rechte des Auftraggebers, Kontrolle</h2>
<p>7.1 Der Auftraggeber kann sich vor Beginn und danach in angemessenen Abständen von der Einhaltung dieses Vertrags überzeugen. Der Auftragnehmer stellt dafür die erforderlichen Informationen bereit und ermöglicht auf Anfrage Überprüfungen, die mit angemessener Frist (mindestens 14 Tage) und ohne Störung des Betriebs durchgeführt werden.</p>
<p>7.2 Der Auftraggeber bleibt für die Rechtmäßigkeit der Datenverarbeitung verantwortlich, insbesondere für die Rechtsgrundlage (z. B. Einwilligungen oder Berechtigungen für abgebildete Personen) und für die Information der Betroffenen.</p>

<h2>8. Löschung und Rückgabe</h2>
<p>Nach Abschluss der Leistungen oder auf Verlangen des Auftraggebers löscht der Auftragnehmer die Daten innerhalb von 90 Tagen oder gibt sie zurück, soweit keine gesetzliche Aufbewahrungspflicht besteht. Fertige Videos, die der Auftraggeber erhalten hat, sind Leistungsergebnis und bleiben davon unberührt; Rohmaterial mit Personenbezug wird gelöscht. Auf Wunsch bestätigt der Auftragnehmer die Löschung in Textform.</p>

<h2>9. Haftung</h2>
<p>Für die Haftung gilt Art. 82 DSGVO. Im Verhältnis der Parteien gelten die Haftungsregelungen des Hauptvertrags und der <a href="/agb.html">AGB</a>, soweit zwingendes Recht nicht entgegensteht.</p>

<h2>10. Schlussbestimmungen</h2>
<p>10.1 Bei Widersprüchen zwischen diesem Vertrag und dem Hauptvertrag geht dieser Vertrag in Fragen des Datenschutzes vor.</p>
<p>10.2 Änderungen bedürfen der Textform. Die Annahme dieses Vertrags erfolgt elektronisch durch Ausfüllen und Absenden des Formulars unten; die Annahme gilt als Abschluss in Textform. Der Auftragnehmer speichert Zeitpunkt, Fassung des Vertrags, Name, Firma, E-Mail-Adresse und IP-Adresse als Nachweis.</p>
<p>10.3 Es gilt deutsches Recht. Gerichtsstand ist, soweit zulässig, Friedrichshafen.</p>

<h2>Anlage 1 – Technische und organisatorische Maßnahmen</h2>
<p><b>Zutrittskontrolle:</b> Verarbeitung in privat genutzten, verschlossenen Räumlichkeiten; keine Kundendaten auf öffentlich zugänglichen Geräten.</p>
<p><b>Zugangskontrolle:</b> Geräte mit Festplattenverschlüsselung und Bildschirmsperre; Zugang zu Diensten per individuellem Konto mit starkem Passwort und, wo angeboten, Zwei-Faktor-Authentifizierung.</p>
<p><b>Zugriffskontrolle:</b> Zugriff nur durch den Auftragnehmer; Kundendaten in Google Drive in projektbezogenen Ordnern, Freigabe nur an den jeweiligen Kunden; Werbekonten-Zugriff über Partnerzugang des Kunden (Business Manager), nicht über Passwortweitergabe.</p>
<p><b>Weitergabekontrolle:</b> Übertragung ausschließlich verschlüsselt (TLS); Weitergabe von Dateien an Kunden über freigegebene Links.</p>
<p><b>Eingabekontrolle/Nachweis:</b> Nachvollziehbare Versionierung in Drive und Repositories; Protokoll der Einwilligungen und Annahmen mit Zeitstempel.</p>
<p><b>Auftragskontrolle:</b> Verarbeitung nur nach Weisung; Unterauftragsverarbeiter nach Anlage 2.</p>
<p><b>Verfügbarkeit und Belastbarkeit:</b> Cloud-Speicherung mit Versionshistorie; regelmäßige Aktualisierung von Betriebssystem und Software.</p>
<p><b>Trennungskontrolle:</b> Getrennte Projektordner je Kunde; keine Vermischung von Kundendaten.</p>
<p><b>Datenminimierung:</b> Siehe Ziffer 2.5; Löschung nach Ziffer 8.</p>

<h2>Anlage 2 – Unterauftragsverarbeiter</h2>
<table class="legal-table"><thead><tr><th>Anbieter</th><th>Zweck</th><th>Sitz / Übermittlung</th></tr></thead><tbody>
<tr><td>Google Ireland Limited (Google Workspace, Drive)</td><td>Ablage und Austausch von Dateien, E-Mail, Tabellen</td><td>Irland (EWR); Mutterkonzern in den USA, DPF/SCC</td></tr>
<tr><td>OpenAI (API; OpenAI Ireland Limited für Daten aus dem EWR)</td><td>Erzeugung von Bildern aus Produkt- und Objektmaterial</td><td>EWR/USA; Auftragsverarbeitung nach OpenAI-DPA</td></tr>
<tr><td>Higgsfield Inc., San Francisco</td><td>Erzeugung von Videoclips aus Bildern</td><td>USA; ausschließlich Material ohne Personenbezug, weil der Anbieter Eingaben zum Training seiner KI-Modelle nutzen darf (Ziffern 2.5 und 4.1)</td></tr>
<tr><td>Eleven Labs Inc. / Eleven Labs Ltd.</td><td>Sprachausgabe (Voiceover); bei KI-Telefonassistent auch Sprachverarbeitung</td><td>USA/EWR; EU-US Data Privacy Framework, ElevenLabs-DPA</td></tr>
<tr><td>Anthropic PBC</td><td>KI-Assistent für Konzeption, Texte, Programmierung und Dateiverarbeitung</td><td>USA; Anthropic-DPA mit Standardvertragsklauseln</td></tr>
<tr><td>GitHub, Inc.</td><td>Hosting kundenspezifischer Video-Seiten (nur öffentliche Inhalte)</td><td>USA; EU-US Data Privacy Framework</td></tr>
</tbody></table>
<p>Meta, Google (Ads), TikTok und Amazon sind keine Unterauftragsverarbeiter von AIclicks: Der Auftraggeber schließt mit diesen Plattformen seine eigenen Verträge; AIclicks handelt dort mit Zugriff auf die Konten des Auftraggebers.</p>
'''.replace("{STAND}", AVV_STAND)

AVV_FORM = '''
<h2 id="annahme">Vertrag annehmen</h2>
<form id="avvform" class="lead-form" onsubmit="return sendAvv(event)" action="https://formsubmit.co/marc@aiclicks.de" method="POST" novalidate>
  <input type="hidden" name="_subject" value="AV-Vertrag angenommen (aiclicks.de)">
  <input type="hidden" name="_template" value="table">
  <input type="hidden" name="_captcha" value="false">
  <input type="hidden" name="vertragsfassung" value="__AVV_V__">
  <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
  <div class="field"><label for="av-firma">Firma (vollständig, mit Rechtsform) *</label><input id="av-firma" required name="firma" autocomplete="organization"></div>
  <div class="field"><label for="av-anschrift">Anschrift *</label><input id="av-anschrift" required name="anschrift" autocomplete="street-address" placeholder="Straße, PLZ, Ort"></div>
  <div class="field"><label for="av-name">Vor- und Nachname der unterzeichnenden Person *</label><input id="av-name" required name="name" autocomplete="name"></div>
  <div class="field"><label for="av-rolle">Position</label><input id="av-rolle" name="position" placeholder="z. B. Geschäftsführer"></div>
  <div class="field"><label for="av-email">E-Mail * (Sie erhalten eine Kopie)</label><input id="av-email" required type="email" name="email" autocomplete="email"></div>
  <label class="consent"><input type="checkbox" required id="av-ok"><span>Ich habe den Vertrag zur Auftragsverarbeitung (Fassung __STAND__) gelesen und nehme ihn für die genannte Firma verbindlich an. Ich bin zur Vertretung der Firma berechtigt.</span></label>
  <p class="fine" id="av-err" hidden role="alert">Bitte füllen Sie alle Pflichtfelder aus und bestätigen Sie den Vertrag.</p>
  <button class="btn lg" type="submit" id="av-submit">AV-Vertrag verbindlich annehmen</button>
  <div id="av-ok-box" class="ff-ok" hidden><b>Vielen Dank – der Vertrag ist angenommen.</b><span>Sie erhalten eine Bestätigung per E-Mail. Der Vertrag liegt zusätzlich hier als PDF: <a href="#" onclick="window.print();return false">Seite als PDF speichern / drucken</a>.</span></div>
  <p class="fine">Mit dem Absenden speichern wir Zeitpunkt, Vertragsfassung, Ihre Angaben und Ihre IP-Adresse als Nachweis (Art. 6 Abs. 1 lit. b und f DSGVO). Näheres in der <a href="/datenschutz.html">Datenschutzerklärung</a>.</p>
</form>
<script>
const LEADLOG_URL='https://script.google.com/macros/s/AKfycbyjwxxc-5QUw3I2XSeqTucq-YoJf-bJA5WQXAg9uPfnJ2xvHlV6KfVSTXJ0beXYksWxXQ/exec', LEADLOG_TOKEN='ak_4217b273a7fc78856f82ff09', AVV_V='__AVV_V__';
function getIP(){return Promise.race([fetch('https://api.ipify.org?format=json').then(r=>r.json()).then(j=>j.ip||''),new Promise(r=>setTimeout(()=>r(''),1500))]).catch(()=>'');}
function logAvv(d){return getIP().then(ip=>{d.ip=ip;d.token=LEADLOG_TOKEN;d.version=AVV_V;const body=JSON.stringify(d);
  if(navigator.sendBeacon&&navigator.sendBeacon(LEADLOG_URL,new Blob([body],{type:'text/plain;charset=utf-8'})))return;
  return fetch(LEADLOG_URL,{method:'POST',mode:'no-cors',headers:{'Content-Type':'text/plain;charset=utf-8'},body:body,keepalive:true}).catch(()=>{});});}
function sendAvv(e){
  e.preventDefault();
  const f=e.target, g=n=>(f.querySelector('[name='+n+']')||{}).value||'', err=document.getElementById('av-err'), btn=document.getElementById('av-submit');
  if(!f.checkValidity()){err.hidden=false;const bad=f.querySelector(':invalid');if(bad)bad.focus();return false;}
  err.hidden=true; btn.disabled=true; btn.textContent='Wird gesendet …';
  const fd=new FormData(f); fd.append('_cc',g('email')); fd.append('angenommen_am',new Date().toISOString());
  logAvv({quelle:'AV-Vertrag Annahme (aiclicks.de/avv.html)',firma:g('firma'),name:g('name'),telefon:'',email:g('email'),einwilligung:true,hinweis:'AV-Vertrag angenommen; Anschrift: '+g('anschrift')+'; Position: '+g('position')});
  fetch('https://formsubmit.co/ajax/marc@aiclicks.de',{method:'POST',headers:{'Accept':'application/json'},body:fd})
    .then(r=>r.json()).then(j=>{
      if(j&&(j.success==='true'||j.success===true)){f.querySelectorAll('.field,.consent,#av-submit,.fine').forEach(el=>el.hidden=true);document.getElementById('av-ok-box').hidden=false;}
      else throw new Error('send failed');
    }).catch(()=>{btn.disabled=false;btn.textContent='AV-Vertrag verbindlich annehmen';
      window.location.href='mailto:marc@aiclicks.de?subject='+encodeURIComponent('AV-Vertrag angenommen – '+g('firma'))+'&body='+encodeURIComponent('Wir nehmen den AV-Vertrag (Fassung '+AVV_V+') an.\\nFirma: '+g('firma')+'\\nAnschrift: '+g('anschrift')+'\\nName: '+g('name')+'\\nE-Mail: '+g('email'));});
  return false;
}
</script>
'''.replace("__AVV_V__", AVV_V).replace("__STAND__", AVV_STAND)

AVV_PAGE = page("avv.html", "Auftragsverarbeitungsvertrag (AV-Vertrag) – AIclicks",
    "Vertrag zur Auftragsverarbeitung nach Art. 28 DSGVO zwischen AIclicks und dem Kunden, mit digitaler Annahme.",
    "Vertrag zur Auftragsverarbeitung", "", AVV_TEXT + AVV_FORM)

(ROOT / "agb.html").write_text(AGB_PAGE, encoding="utf-8")
(ROOT / "avv.html").write_text(AVV_PAGE, encoding="utf-8")
print("wrote agb.html, avv.html", AGB_V, AVV_V)
