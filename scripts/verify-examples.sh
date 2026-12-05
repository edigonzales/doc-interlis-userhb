#!/bin/sh
set -eu

: "${STANDARD_MODELS24:?Verzeichnis mit Units.ili und CoordSys.ili für INTERLIS 2.4 angeben}"
if [ -z "${INTERLIS_COMPILER:-}" ] && [ -z "${ILI2C_JAR:-}" ]; then
    echo "INTERLIS_COMPILER (Launcher) oder ILI2C_JAR angeben." >&2
    exit 1
fi
for command in java python3; do
    command -v "$command" > /dev/null || { echo "Werkzeug fehlt: $command" >&2; exit 1; }
done

# Eingabepfade gelten relativ zum Aufrufverzeichnis.
standard="$(cd "$STANDARD_MODELS24" && pwd)"
test -r "$standard/Units.ili" && test -r "$standard/CoordSys.ili"
compiler=""
ili2c=""
validator=""
if [ -n "${INTERLIS_COMPILER:-}" ]; then
    test -x "$INTERLIS_COMPILER"
    compiler="$(cd "$(dirname "$INTERLIS_COMPILER")" && pwd)/$(basename "$INTERLIS_COMPILER")"
else
    test -r "$ILI2C_JAR"
    ili2c="$(cd "$(dirname "$ILI2C_JAR")" && pwd)/$(basename "$ILI2C_JAR")"
fi
if [ -n "${ILIVALIDATOR_JAR:-}" ]; then
    test -r "$ILIVALIDATOR_JAR"
    validator="$(cd "$(dirname "$ILIVALIDATOR_JAR")" && pwd)/$(basename "$ILIVALIDATOR_JAR")"
fi
cd "$(dirname "$0")/.."
modeldir="$PWD/examples/models24;$standard"

temp="$(mktemp -d)"
trap 'rm -rf "$temp"' EXIT HUP INT TERM
failed=0
java -version

compile() {
    if [ -n "$compiler" ]; then
        "$compiler" check --offline --diagnostic-language en \
            "$standard/Units.ili" "$standard/CoordSys.ili" "$@"
    else
        java -jar "$ili2c" --modeldir "$modeldir" "$@"
    fi
}

if [ -n "$compiler" ]; then
    "$compiler" version

    # Eigenständiger Kontext für Dimensions- und Attributverfeinerung sowie
    # die Existenzbedingung eines ganzen Trassees in einer Klassenhierarchie.
    "$compiler" check --offline examples/checks24/KoordinatenUndConstraints.ili
    sed 's/COORD 0.00 .. 100.00, 0.00 .. 100.00, 0.00 .. 100.00;/COORD -1.00 .. 100.00, 0.00 .. 100.00, 0.00 .. 100.00;/' \
        examples/checks24/KoordinatenUndConstraints.ili > "$temp/ungueltige-erweiterung.ili"
    if "$compiler" check --offline --diagnostic-language en "$temp/ungueltige-erweiterung.ili" > "$temp/erweiterung.log" 2>&1; then
        echo "Negativtest fehlgeschlagen: Erweiterter Koordinatenbereich akzeptiert." >&2
        exit 1
    fi
    cat "$temp/erweiterung.log"
    grep -F 'coordinate-axis-numeric-range-widens' "$temp/erweiterung.log" > /dev/null
    echo "Lehrbeispiele und gezielter negativer Erweiterungstest erfolgreich."
else
    java -jar "$ili2c" --version
fi

for model in Ahland Adressen NatTour IlisTour; do
    echo "Prüfe $model"
    case "$model" in
        Ahland) set -- examples/models24/Ahland.ili ;;
        Adressen) set -- examples/models24/Adressen.ili ;;
        NatTour) set -- examples/models24/Ahland.ili examples/models24/NatTour.ili ;;
        IlisTour) set -- examples/models24/Ahland.ili examples/models24/Adressen.ili examples/models24/NatTour.ili examples/models24/IlisTour.ili ;;
    esac
    if ! compile "$@"; then
        failed=1
    fi
done
if ! compile examples/models24/Ahland.ili examples/models24/Adressen.ili \
    examples/models24/NatTour.ili examples/models24/IlisTour.ili; then
    failed=1
fi

if [ -n "$validator" ]; then
    java -jar "$validator" --version
    for transfer in examples/xtf24/*.xtf; do
        if ! java -jar "$validator" --allObjectsAccessible --modeldir "$modeldir" "$transfer"; then
            failed=1
        fi
    done
    sed 's|<nat:Art>Skilift</nat:Art>|<nat:Art>UngültigeBahnart</nat:Art>|' \
        examples/xtf24/ilistal-ponylift.xtf > "$temp/ungueltig.xtf"
    if java -jar "$validator" --allObjectsAccessible --modeldir "$modeldir" "$temp/ungueltig.xtf" > "$temp/negativ.log" 2>&1; then
        echo "Negativtest fehlgeschlagen: Ungültige Bahnart akzeptiert." >&2
        failed=1
    elif grep -E 'Error:.*UngültigeBahnart' "$temp/negativ.log" > /dev/null && \
         grep -F 'validation failed' "$temp/negativ.log" > /dev/null; then
        echo "Ungültige Bahnart wurde wie erwartet zurückgewiesen."
    else
        cat "$temp/negativ.log"
        echo "Bahnart-Negativtest nicht bestätigt. Siehe Werkzeugdiagnosen." >&2
        failed=1
    fi
else
    echo "Modellbasierte Transferprüfung ausstehend. ILIVALIDATOR_JAR wurde nicht angegeben."
fi

ponylift=examples/xtf24/ilistal-ponylift.xtf
python3 scripts/check-ponylift-trassee.py "$ponylift"
sed '1,/<\/nat:LageTalstation>/s|<geom:c1>7931.11</geom:c1>|<geom:c1>7932.11</geom:c1>|' \
    "$ponylift" > "$temp/falscher-endpunkt.xtf"
if python3 scripts/check-ponylift-trassee.py "$temp/falscher-endpunkt.xtf" > "$temp/endpunkt.log" 2>&1; then
    echo "Negativtest fehlgeschlagen: Falscher Trassee-Endpunkt akzeptiert." >&2
    exit 1
fi
cat "$temp/endpunkt.log"
grep -F 'CheckTrasseeStartAndEndPoint: LageTalstation' "$temp/endpunkt.log" > /dev/null

for model in Ahland Adressen NatTour IlisTour; do
    awk -v heading="==== $model.ili " '
        index($0, heading) == 1 { section = 1 }
        section && /^----$/ { if (block) exit; block = 1; next }
        block { sub(/ +<[0-9]+>$/, ""); print }
    ' docs/userhb_4_2.adoc > "$temp/model.ili"
    diff -u "examples/models24/$model.ili" "$temp/model.ili"
done
awk '/^----$/ { if (block) exit; block = 1; next }
     block { sub(/ +<[0-9]+>$/, ""); print }' docs/userhb_4_3.adoc > "$temp/transfer.xtf"
diff -u "$ponylift" "$temp/transfer.xtf"
sed -n '/^      <IhBBergbahn /,/^      <\/IhBBergbahn>/p' "$ponylift" |
    sed 's/^      //; /<Trasseeverlauf>/,/<\/Trasseeverlauf>/d' > "$temp/ponylift.xml"
awk '/^----$/ { if (block) exit; block = 1; next }
     block && !/<!-- Trasseeverlauf ausgelassen -->/ { print }' docs/userhb_8_2.adoc > "$temp/ausschnitt.xml"
diff -u "$temp/ponylift.xml" "$temp/ausschnitt.xml"
echo "Trassee-Endpunkte und Übereinstimmung der Dokumentationsbeispiele geprüft."

if [ "$failed" -ne 0 ]; then
    echo "Gesamtprüfung fehlgeschlagen. Die vollständigen Modelle sind mit diesem Werkzeugstand nicht freigegeben." >&2
    exit 1
fi
echo "Alle angeforderten Prüfungen erfolgreich."
