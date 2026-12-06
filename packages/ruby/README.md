# Plainrouter Ruby SDK

Official Ruby SDK for [Plainrouter](https://plainrouter.com), generated from Plainrouter's signed OpenAPI contract. Plainrouter provides Meta Conversions API (CAPI) and Meta Ads MCP tooling with first-party conversion diagnostics and governed ad actions (`Ask`, `Custom`, or `Full` modes). The gem is currently in `0.x` development.

Official project: [plainrouter.com](https://plainrouter.com) · [documentation](https://plainrouter.com/docs) · [Ruby SDK guide](https://plainrouter.com/docs/sdk/ruby) · [MCP overview](https://plainrouter.com/docs/mcp/overview) · [source](https://github.com/plainrouter/sdk/tree/main/packages/ruby)

Report Ruby SDK issues in the [Plainrouter SDK issue tracker](https://github.com/plainrouter/sdk/issues).

## Install

Add the gem to your bundle:

```ruby
gem "plainrouter-sdk"
```

Then run `bundle install`. Ruby 3.2 or newer is required.

## Use

Create one client with a Signal Tracker secret and call an API group:

```ruby
require "plainrouter"

client = PlainRouter::Client.new(
  token: ENV.fetch("PLAINROUTER_TOKEN")
)

events = client.operations.list_events(per_page: 25)
event = client.events.get_event("event-id")
```

The default base URL is `https://plainrouter.com/api/v1` and the default timeout is 30 seconds. Credentials are supplied by the caller and are never embedded in the SDK.

To copy a failed plan to a fresh draft, configure a client with a plan-writer bearer token:

```ruby
client = PlainRouter::Client.new(token: ENV.fetch("PLAINROUTER_TOKEN"))
draft = client.plans.launch_plans_copy(1, "failed-plan-id")
```

To import a creative from a URL, start the import (HTTP 202) and read it back by ID until `status` is `"done"` or `"failed"`:

```ruby
started = client.creatives.store_creative_from_url(
  1,
  PlainRouter::OpenAPI::StoreCreativeFromUrlRequest.new(url: "https://cdn.example.com/ad.jpg")
)
current = client.creatives.show_creative_url_import(1, started.import.id)
```

For response metadata, append `_with_http_info` to a generated operation. Models, API errors, configuration, and every generated operation are available in the deliberately separate `PlainRouter::OpenAPI` namespace.

`PlainRouter::Client` defaults to `Accept: application/json`; override with `accept: "..."`. API redirects raise `OpenAPI::ApiError` with `code` and `response_headers`, without following. Every generated operation is available through the curated groups: `actions`, `action_dry_run`, `action_reads`, `action_rules`, `agent_context`, `attribution_records`, `audit_events`, `cookie_declarations`, `creatives`, `events`, `inventory`, `launch_policies`, `operations`, `plans`, `signals_exports`, and `workspaces`. The generated namespace remains available for direct access without this policy.

## Development

From `packages/ruby`:

```sh
bundle install
bundle exec rake test
bundle exec rake build verify_package
```

Generated files live in `lib/plainrouter/openapi/` and `lib/plainrouter/openapi.rb`; do not edit them by hand. From the repository root, verify deterministic generation with:

```sh
scripts/check-ruby-generated.sh
```

Releases use `ruby-v<version>` tags so they remain separate from the npm and Python package tags in this repository. RubyGems publication is performed only by the trusted `publish-ruby.yml` workflow.

Licensed under Apache-2.0.

Per-call `header_params`, including `Accept`, remain supported and merge names
case-insensitively, e.g. `client.operations.list_events(header_params: { "accept" => "text/html" })`.
They override `accept:`. A caller Faraday connection's configured Accept is kept
when `accept:` is omitted; an exact `*/*` counts as unset at that boundary.
