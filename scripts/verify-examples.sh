#!/bin/sh
set -eu

: "${ILI2C_JAR:?Pfad zu ili2c.jar angeben}"
: "${ILIVALIDATOR_JAR:?Pfad zu ilivalidator.jar angeben}"
: "${STANDARD_MODELS24:?Verzeichnis mit Units.ili und CoordSys.ili für INTERLIS 2.4 angeben}"

for command in java python3; do
    command -v "$command" > /dev/null || { echo "Werkzeug fehlt: $command" >&2; exit 1; }
done

# Eingabepfade gelten relativ zum Aufrufverzeichnis.
for file in "$ILI2C_JAR" "$ILIVALIDATOR_JAR" "$STANDARD_MODELS24/Units.ili" "$STANDARD_MODELS24/CoordSys.ili"; do
    test -r "$file" || { echo "Datei fehlt: $file" >&2; exit 1; }
done
ili2c="$(cd "$(dirname "$ILI2C_JAR")" && pwd)/$(basename "$ILI2C_JAR")"
validator="$(cd "$(dirname "$ILIVALIDATOR_JAR")" && pwd)/$(basename "$ILIVALIDATOR_JAR")"
standard="$(cd "$STANDARD_MODELS24" && pwd)"
cd "$(dirname "$0")/.."
modeldir="$PWD/examples/models24;$standard"

temp="$(mktemp -d)"
trap 'rm -rf "$temp"' EXIT
java -version
java -jar "$ili2c" --version
java -jar "$validator" --version

for model in Ahland Adressen NatTour IlisTour; do
    java -jar "$ili2c" --modeldir "$modeldir" "examples/models24/$model.ili"
done
java -jar "$ili2c" --no-auto "$standard/Units.ili" "$standard/CoordSys.ili" \
    examples/models24/Ahland.ili examples/models24/Adressen.ili \
    examples/models24/NatTour.ili examples/models24/IlisTour.ili

for transfer in examples/xtf24/*.xtf; do
    java -jar "$validator" --allObjectsAccessible --modeldir "$modeldir" "$transfer"
done

ponylift=examples/xtf24/ilistal-ponylift.xtf
sed 's|<nat:Art>Skilift</nat:Art>|<nat:Art>UngültigeBahnart</nat:Art>|' "$ponylift" > "$temp/ungueltig.xtf"
if java -jar "$validator" --allObjectsAccessible --modeldir "$modeldir" "$temp/ungueltig.xtf" > "$temp/negativ.log" 2>&1; then
    echo "Negativtest fehlgeschlagen: Ungültige Bahnart akzeptiert" >&2
    exit 1
fi
cat "$temp/negativ.log"
grep -E 'Error:.*UngültigeBahnart' "$temp/negativ.log" > /dev/null
grep -F 'validation failed' "$temp/negativ.log" > /dev/null

# ilivalidator 1.15.0 wertet die Bedingung in der Inspektionssicht nicht aus.
python3 scripts/check-ponylift-trassee.py "$ponylift"
sed '1,/<\/nat:LageTalstation>/s|<geom:c1>7931.11</geom:c1>|<geom:c1>7932.11</geom:c1>|' \
    "$ponylift" > "$temp/falscher-endpunkt.xtf"
if python3 scripts/check-ponylift-trassee.py "$temp/falscher-endpunkt.xtf" > "$temp/endpunkt.log" 2>&1; then
    echo "Negativtest fehlgeschlagen: Falscher Trassee-Endpunkt akzeptiert" >&2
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
echo 'Vier Modelle, XTF-Transfers, Negativtest und Dokumentationsbeispiele erfolgreich geprüft.'
