#!/usr/bin/env bash
# Increment 1.0 "no keys or secrets in the repo". Run before every commit; CI runs it too.
# Exit 1 if anything that looks like a credential, an AWS account ID or a full account number is found.
set -u
cd "$(dirname "$0")/.."
PATTERNS=(
  'AKIA[0-9A-Z]{16}'                          # AWS access key ID
  'ASIA[0-9A-Z]{16}'                          # AWS temporary key ID
  'aws_secret_access_key'                     # credentials file content
  '-----BEGIN [A-Z ]*PRIVATE KEY-----'        # private keys
  'arn:aws:[a-z0-9-]+:[a-z0-9-]*:[0-9]{12}:'  # ARNs with an account ID
  'xox[baprs]-[0-9A-Za-z-]+'                  # Slack tokens
)
found=0
for p in "${PATTERNS[@]}"; do
  if grep -rInE --exclude-dir=.git --exclude=check_secrets.sh -e "$p" . ; then found=1; fi
done
if [ "$found" -ne 0 ]; then echo "FAIL: possible secret found (see above)"; exit 1; fi
echo "OK: no secrets found"
