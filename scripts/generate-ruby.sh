#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "usage: scripts/generate-ruby.sh OUTPUT_DIRECTORY" >&2
  exit 2
fi

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUTPUT="$1"
JAVA_BIN="${JAVA_BIN:-java}"

mkdir -p "$OUTPUT"

GENERATOR_JAR="$("$ROOT/scripts/ensure-openapi-generator.sh")"

node "$ROOT/scripts/verify-spec.mjs"

GENERATOR_INPUT="$(mktemp "${TMPDIR:-/tmp}/plainrouter-ruby-input.XXXXXX.json")"
GENERATOR_TEMPLATES="$(mktemp -d "${TMPDIR:-/tmp}/plainrouter-ruby-templates.XXXXXX")"
trap 'rm -f "$GENERATOR_INPUT"; rm -rf "$GENERATOR_TEMPLATES"' EXIT
node "$ROOT/scripts/prepare-generator-input.mjs" "$ROOT/spec/openapi.json" "$GENERATOR_INPUT"
node "$ROOT/scripts/prepare-ruby-templates.mjs" "$GENERATOR_JAR" "$GENERATOR_TEMPLATES"

"$JAVA_BIN" -jar "$GENERATOR_JAR" generate \
  -g ruby \
  -i "$GENERATOR_INPUT" \
  -o "$OUTPUT" \
  --template-dir "$GENERATOR_TEMPLATES" \
  --inline-schema-name-mappings="get_monthly_statements_200_response_statements_inner_counted_journeys_kinds_inner_channels_inner_earned_value_inner=MonthlyStatementChannelEarnedValue" \
  --global-property=models,apis,supportingFiles,modelDocs=false,apiDocs=false,modelTests=false,apiTests=false \
  --additional-properties="gemName=plainrouter/openapi,moduleName=PlainRouter::OpenAPI,gemVersion=0.6.1,gemRequiredRubyVersion=>= 3.2,library=faraday,gemAuthor=PlainRouter,gemLicense=Apache-2.0,gemHomepage=https://plainrouter.com,gemSummary=Official PlainRouter Ruby SDK,gemDescription=Ruby SDK generated from the signed PlainRouter OpenAPI contract,hideGenerationTimestamp=true,disallowAdditionalPropertiesIfNotPresent=false"

find "$OUTPUT/lib/plainrouter" -type f -name '*.rb' -print0 \
  | xargs -0 perl -pi -e 's/[ \t]+$//'

node "$ROOT/scripts/generate-integer-fields.mjs" "$OUTPUT/lib/plainrouter/integer_input_fields.json"
node "$ROOT/scripts/generate-closed-objects.mjs" "$OUTPUT/lib/plainrouter/closed_input_objects.json"
node "$ROOT/scripts/generate-ruby-closed-inputs.mjs" \
  "$OUTPUT/lib/plainrouter/closed_input_objects.json" \
  "$ROOT/spec/openapi.json" \
  "$OUTPUT/lib/plainrouter"
node "$ROOT/scripts/patch-ruby-closed-inputs.mjs" "$OUTPUT/lib/plainrouter"
