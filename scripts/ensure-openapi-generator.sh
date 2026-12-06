#!/usr/bin/env bash
set -euo pipefail

GENERATOR_VERSION="7.25.0"
GENERATOR_SHA256="41ce4f6b07f196676439d710759fa1ced7a08066d06ff1bf314681470289efae"
GENERATOR_URL="https://repo1.maven.org/maven2/org/openapitools/openapi-generator-cli/$GENERATOR_VERSION/openapi-generator-cli-$GENERATOR_VERSION.jar"
GENERATOR_CACHE="${GENERATOR_CACHE:-${TMPDIR:-/tmp}/plainrouter-openapi-generator}"
GENERATOR_CACHE="${GENERATOR_CACHE%/}"
GENERATOR_JAR="$GENERATOR_CACHE/openapi-generator-cli-$GENERATOR_VERSION.jar"

case "${1:-}" in
  --print-version)
    printf '%s\n' "$GENERATOR_VERSION"
    exit 0
    ;;
  --print-sha256)
    printf '%s\n' "$GENERATOR_SHA256"
    exit 0
    ;;
  --print-cache-key)
    printf 'openapi-generator-%s-%s\n' "$GENERATOR_VERSION" "$GENERATOR_SHA256"
    exit 0
    ;;
  "")
    ;;
  *)
    echo "usage: scripts/ensure-openapi-generator.sh [--print-version|--print-sha256|--print-cache-key]" >&2
    exit 2
    ;;
esac

sha256_file() {
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum "$1" | awk '{print $1}'
  else
    shasum -a 256 "$1" | awk '{print $1}'
  fi
}

verify_jar() {
  local target="$1"
  local actual_sha256
  actual_sha256="$(sha256_file "$target")"
  if [[ "$actual_sha256" != "$GENERATOR_SHA256" ]]; then
    echo "OpenAPI Generator checksum mismatch for $target: expected $GENERATOR_SHA256, got $actual_sha256" >&2
    return 1
  fi
}

mkdir -p "$GENERATOR_CACHE"

if [[ -f "$GENERATOR_JAR" ]]; then
  verify_jar "$GENERATOR_JAR"
  printf '%s\n' "$GENERATOR_JAR"
  exit 0
fi

TMP_JAR="$(mktemp "$GENERATOR_CACHE/openapi-generator-cli-$GENERATOR_VERSION.jar.XXXXXX")"
trap 'rm -f "$TMP_JAR"' EXIT

curl --fail --location --silent --show-error \
  --retry 5 --retry-delay 10 --retry-all-errors \
  "$GENERATOR_URL" \
  --output "$TMP_JAR"

verify_jar "$TMP_JAR"
mv "$TMP_JAR" "$GENERATOR_JAR"
trap - EXIT

printf '%s\n' "$GENERATOR_JAR"
