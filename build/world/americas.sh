#!/usr/bin/env bash
# The Americas map world (data/world/americas.topo.json): Natural Earth 50m land, lakes and rivers for the second
# map "world" (data/world.json "worlds.americas", its own projection; README "World map"). Loaded only when that
# world is shown (index.html?world=americas for now). Also the coast mask for its relief tiles
# (TLM_WORLD=americas node build/terrain/rings.js).
# Needs: mapshaper (npm i mapshaper), Natural Earth 50m geojson in $NE (public domain, naturalearthdata.com).
set -euo pipefail
NE=${NE:-/workspace/tlm-world/ne}; M=${MAPSHAPER:-mapshaper}
ROOT=$(cd "$(dirname "$0")/../.." && pwd); T=$(mktemp -d)
LAND=-150,-56,-12,84; WATER=-130,-44,-30,62
cleanup(){ rm -rf "$T"; }; trap cleanup EXIT
$M -i $NE/ne_50m_land.json -clip bbox=$LAND -simplify 45% keep-shapes -filter-fields -rename-layers land -o format=geojson $T/land.json
$M -i $NE/ne_50m_lakes.json -clip bbox=$WATER -filter-fields name -rename-layers lakes -o format=geojson $T/lakes.json
$M -i $NE/ne_50m_rivers_lake_centerlines.json -clip bbox=$WATER \
  -filter 'name === null || !/canal/i.test(name)' -filter-fields name -rename-layers rivers -o format=geojson $T/rivers.json
mkdir -p $ROOT/data/world
$M -i $T/land.json $T/lakes.json $T/rivers.json combine-files -rename-layers land,lakes,rivers \
  -o format=topojson quantization=40000 $ROOT/data/world/americas.topo.json
