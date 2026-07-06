#!/bin/bash
# Full ClearPeak deck finalize pipeline: build -> clean -> app.xml fix -> pack -> validate
set -e
OUT="AI in IT Services_Investment Thesis_claude_v2.2.pptx"
python3 build_deck.py
RAW="AI in IT Services_Investment Thesis_claude_v2.pptx"
rm -rf u_final && python /mnt/skills/public/pptx/scripts/office/unpack.py "$RAW" u_final/ > /dev/null
python /mnt/skills/public/pptx/scripts/clean.py u_final/ | tail -1
python3 fix_appxml.py u_final/
python /mnt/skills/public/pptx/scripts/office/pack.py u_final/ "$OUT" --original "$RAW" | tail -1
echo "=== Microsoft OpenXmlValidator ==="
export DOTNET_CLI_TELEMETRY_OPTOUT=1
(cd ../ooxval && dotnet run --project . -- "$PWD/../deckbuild/$OUT" 2>&1 | tail -8)
