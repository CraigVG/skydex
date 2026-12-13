#!/bin/bash
# Spot VM only. Same public TAP selection used for pilot and main sample.
set -euo pipefail
curl -fsSG --max-time 180 https://gea.esac.esa.int/tap-server/tap/sync \
  -d REQUEST=doQuery -d LANG=ADQL -d FORMAT=csv -d MAXREC=1500000 \
  --data-urlencode "QUERY=SELECT source_id FROM gaiadr4.gaia_source WHERE grvs_mag<7.25" -o bright.csv
