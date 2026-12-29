#!/bin/sh
set -eu
jar=${PLANTUML_JAR:-"$HOME/.cache/plantuml/plantuml-1.2025.4.jar"}
if [ ! -r "$jar" ]; then
    echo "PlantUML 1.2025.4 fehlt. PLANTUML_JAR setzen (siehe README.md)." >&2
    exit 1
fi
case "$jar" in
    /*) ;;
    *) jar=$PWD/$jar ;;
esac
cd "$(dirname "$0")/../figures"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
java -Djava.awt.headless=true -jar "$jar" -charset UTF-8 -failfast2 -tsvg -nometadata -o "$tmp" [0-9]*.puml
python3 ../scripts/format-uml.py "$tmp"/*.svg
for source in [0-9]*.puml; do
    svg=${source%.puml}.svg
    target=../docs/images/userhb_fig$svg
    cmp -s "$tmp/$svg" "$target" || cp "$tmp/$svg" "$target"
done
