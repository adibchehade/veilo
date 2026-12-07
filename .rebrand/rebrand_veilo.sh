#!/usr/bin/env bash
# Step 3: rename Alreef -> Veilo (run after rebrand.sh and rebrand_full.sh).
# Keeps the GitHub repo path adibchehade/alreef-ui and the alreef.es domain.
set -euo pipefail
cd "${1:?checkout}"

mapfile -t FILES < <(grep -rIl --exclude-dir=.git --exclude-dir=node_modules --exclude-dir=.rebrand \
  --exclude=package-lock.json --exclude=pnpm-lock.yaml --exclude=go.sum -i -e 'alreef' . || true)

perl -pi -e '
  s#adibchehade/alreef-ui#\x01R#g;
  s#alreef\.es#\x01D#g;
  s#alreef-ui#veilo#g;
  s#ALREEF#VEILO#g;
  s#Alreef#Veilo#g;
  s#alreef#veilo#g;
  s#\x01R#adibchehade/alreef-ui#g;
  s#\x01D#alreef.es#g;
' "${FILES[@]}"

for f in $(find . -path ./.git -prune -o -path ./node_modules -prune -o -path ./.rebrand -prune -o -name '*alreef*' -print); do
  n="$(dirname "$f")/$(basename "$f" | sed 's/alreef-ui/veilo/; s/alreef/veilo/')"
  git mv -f "$f" "$n" 2>/dev/null || mv "$f" "$n"
done
echo veilo > internal/config/name
sed -i "s/'AR'/'V'/g" frontend/src/layouts/AppSidebar.tsx
echo "Veilo rename done."

# Final repo: adibchehade/veilo
grep -rlI --exclude-dir=.git --exclude-dir=node_modules --exclude-dir=.rebrand "adibchehade/alreef-ui" . | xargs -r perl -pi -e 's#adibchehade/alreef-ui#adibchehade/veilo#g'
grep -rlI --exclude-dir=.git --exclude-dir=node_modules --exclude-dir=.rebrand "adibchehade/veilo" . | xargs -r perl -pi -e 's#adibchehade/veilo#veilonow/veilonow#g'
