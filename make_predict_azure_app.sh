#!/usr/bin/env bash
set -eu
app_url="${1:-https://iris-mlops-joseeuwa-a9e3a4ejbsdrh3hc.swedencentral-01.azurewebsites.net}"
if [[ "$app_url" == *REPLACE_WITH_DEFAULT_DOMAIN* ]]; then
  printf '%s\n' 'Pass your complete App Service HTTPS URL as the first argument.' >&2
  exit 2
fi
endpoint="${app_url%/}/predict"
printf 'POST %s\n' "$endpoint"
curl --fail-with-body --silent --show-error --max-time 60 \
  -H 'Content-Type: application/json' \
  --data '{"features":[5.1,3.5,1.4,0.2]}' "$endpoint"
printf '\n'
