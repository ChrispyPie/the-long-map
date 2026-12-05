#!/usr/bin/env bash
# Iberia and Italy up close (js/app.js WEST): data/world/west.topo.json = Natural Earth 10m land in the box
# -12,34,16,46 (the base layer has only 50m there), loaded lazily by the site. Also writes the relief coast mask
# $WORK/mask_near_w.topo.json (base land with the box replaced by the 10m land, dissolved so no seam shows), which
# build/terrain/rings.js uses when it exists. After a change: node build/terrain/rings.js, then re-render the relief
# tiles that touch the box (delete them and run ONLY_NEW=1 python3 build/terrain/render_tiles.py).
# Needs mapshaper and ne_10m_land.geojson in $NE10 (https://www.naturalearthdata.com, public domain).
set -euo pipefail
NE10=${NE10:-/workspace/thelongmap/ne}; WORK=${TLM_TERRAIN_WORK:-/workspace/tlm-terrain/work}; M=${MAPSHAPER:-mapshaper}
ROOT=$(cd "$(dirname "$0")/../.." && pwd); T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
BOX=-12,34,16,46
$M -i $NE10/ne_10m_land.geojson -clip bbox=$BOX -simplify 60% keep-shapes -filter-fields -rename-layers land \
  -o format=topojson quantization=60000 $ROOT/data/world/west.topo.json
$M -i $ROOT/data/world/west.topo.json -o format=geojson $T/west.json
$M -i $ROOT/data/base.topo.json -drop target=lakes,rivers -erase bbox=$BOX -o format=geojson $T/base_erased.json
mkdir -p $WORK
$M -i $T/base_erased.json $T/west.json combine-files -merge-layers force -dissolve -rename-layers land \
  -o format=topojson quantization=200000 $WORK/mask_near_w.topo.json
