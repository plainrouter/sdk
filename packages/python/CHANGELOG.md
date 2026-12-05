# Changelog

## Unreleased

### Breaking changes

- `store_creative_from_url` (`POST /workspaces/{workspace}/admin/creatives/from-url`) now returns HTTP 202 with `CreativeUrlImportRead` (`import_.id`, `status`, `outcome`, `creative`, `error`, `created_at`, `updated_at`) instead of HTTP 201 with a creative. Call `show_creative_url_import` (`GET /workspaces/{workspace}/admin/creatives/imports/{import}`) with the returned `import_.id` until `status` is `done` or `failed`.
- Synchronized the vendored OpenAPI description with the live API, adding `show_creative_url_import`, workspace/audit/reporting endpoints, and removing retired sandbox, ad-test, and `/mcp/launcher/import` routes and retired `ActionProposalInput` action types.

## 0.10.1 (2026-10-17)

- Fix launcher import so it reaches the route core serves; it previously returned 404 for every caller using the default base.
- `GET /workspaces/{workspace}/admin/ad-accounts/{account_id}/inventory` and `GET /workspaces/{workspace}/admin/ad-accounts/{account_id}/inventory/metrics` now document the workspace 404, which decodes as `ApiRouteNotFound`; account-not-found 404s retain their message. Compatibility: `GetAccountInventoryResponse404` becomes `ApiRouteNotFound | GetAccountInventoryResponse404Type1`; metrics `ErrorMessage` becomes `ApiRouteNotFound | ErrorMessage`.
- Reflect core #1196's stricter server behavior for the existing workspace contract: live credentials targeting foreign, inaccessible same-team, or missing workspaces, and resources inside them, now receive 404 `api_route_not_found`.
- Non-canonical workspace path IDs (including leading zeros, signs, spaces, decimals, and `true`/`false` in any case) receive the same 404, even for the caller's own workspace. Unauthenticated requests receive the same response for existing and missing workspaces.
- `workspace_id` is checked only by routes that read it; on those routes, missing, foreign, and non-canonical selectors receive the canonical-missing response, while it has no effect elsewhere. Foreign or non-canonical entries in `workspace_ids` receive the same 422 as nonexistent entries.
- Callers that branched on 401, 403, 400, or 302 for a foreign or missing workspace now receive 404 `api_route_not_found`.
- Regenerate the documented contract: `GET /agent/context` and `POST /mcp/launcher/import` now document 404 `ApiRouteNotFound`; `GET /agent/context` 403 now reads “The accessible workspace scope or operation is unauthorized, or an ambiguous workspace selection was omitted.” and 422 now reads “Invalid account ID, mismatched account binding, or ambiguous active accounts.”

## 0.10.0 (2026-10-15)

- Tighten page validation. On the actions, action-rules, tests, creatives, plans and policies lists, page is an integer from 1 to 10^16. Unset and language-null page values are omitted from requests, preserving the server default page 1. Integer strings such as "2" are accepted at runtime. Values outside the bounds and other invalid values are refused by the server with 422 on page; the curated SDK refuses booleans before sending.

- Refuse unknown keys, including case variants, on closed request objects before sending; errors name the key and object. Closed objects and their allowed keys are derived from the vendored contract, including model construction, mapping conversion, and raw request bodies. Union converters keep trying applicable branches, including documented budget-rule definitions.
- Tighten validation of the existing contract: integer inputs refuse JSON booleans instead of treating them as 1 or 0. The curated client rejects booleans before sending with an error naming the integer field; integer selectors are generated from the contract, and integers and numeric strings remain accepted.
- Tighten existing Action params validation: all 14 variants accept only their documented keys; extra keys, including case variants, fail with `action_params_invalid`.
- Document `launch_video_upload_unavailable` for Launch plans that require a new Meta video upload, at validation and execution.
- Include newly documented integer-boolean 422 responses, the plan validate 422 code, creative-list 404 and 403 responses, and corrected descriptions.

- Correct `actions.api.index`, `actions.api.policy`, `actions.api.show`, `actions.api.batch`, and `actions.api.decision-receipt` errors: 401 is `AgentCredentialError` or `ErrorMessage`, and 403 is `AgentCredentialError`; list, policy, show, and batch 404 is `ApiRouteNotFound`, while decision-receipt 404 is `ActionReceiptUnavailable` or `ApiRouteNotFound`. Remove `enabled` from action-rule create requests and `platform_ad_account_id` from update requests; both fields are prohibited by the contract.
- Add `GET /agent/context` and action-rule `POST` collection, item `GET`, and item `PATCH` operations.
- Correct Destination `config`, `attention_reason`, `held_count` and `notices` types; expose plans-list `last_page`, `next_cursor`, `truncated`, `next_page_arguments` and `continuation`; clarify that `account_id` is the internal platform-account ID; correct action-rule list authentication and account/workspace selectors; fix the empty-array branches of action-rule write unions so Python generation succeeds with `--fail-on-warning`.

- The exported `plainrouter.AuthenticatedClient` is a subclass of the generated client, and `plainrouter.Client` is a new zero-auth policy-applying export. `create_client` returns the subclass.
- Header merges are case-insensitive, including repeated `with_headers` calls and derivation after first use, and in-place updates to live clients. A dict with multiple spellings of Accept or Authorization sends exactly one line; the last spelling in caller order wins. On a token client, the client `with_headers` returns always sends the SDK's own token as Authorization; the live client and an injected client send the caller's last spelling.
- Injected sync/async HTTPX clients get JSON Accept when absent or exactly `*/*`; other configured values are kept. `set_httpx_client` and `set_async_httpx_client` set Accept on the HTTPX client object passed in, so other code sharing that object sees the change. HTTPX cannot distinguish its automatic wildcard from an explicit one. Use SDK `with_headers({"Accept": "*/*"})` after injection for an explicit wildcard. The live smoke script now constructs the policy-applying exports for all calls.
- Retry classification returns `False` for unread streamed responses (previously `ResponseNotRead`); read/aread the body before classification.

- Default hand-written clients to `Accept: application/json` (caller headers can override it). Reject 3xx responses with `httpx.HTTPStatusError`, retaining status and Location, before parsing or following. Retry classification returns `False` for deeply nested JSON, including `RecursionError`.

- On propose/execute, the 503 ProposalUnavailable model includes proposal_not_recorded and workspace_lock_timeout. `is_retryable_proposal_error(response.status_code, response)` classifies the detailed or raw HTTPX response on every endpoint, including when no model was parsed; `response.headers` retains `Retry-After`.
- Regenerate from core main `40a2c3f1563aaa489d5658ef6058ffb6a613709c` with the existing pinned generator and settings.
- Include core contract changes: bounded Actions and Launch projections/continuations, rule summaries, workspace creative and account inventory reads, frozen target evidence, and delivery incident attention/held states. The unused DeploymentPlan schema is removed upstream; creative MCP metadata schemas reflect the template-only connector contract.

### Breaking changes

- `models.DeploymentPlan` is removed. Migration: import and use `models.DeploymentPlanRead`.
- Propose/execute 503 lock timeouts now have `response.parsed` of type `ProposalUnavailable` and code enum `ProposalUnavailableErrorCode`, instead of `WorkspaceLockTimeout` (core #1063). Migration: classify either known retryable code with `is_retryable_proposal_error(response.status_code, response)`, passing the detailed or raw HTTPX response for sync and async calls, including endpoints with no documented 503. To distinguish lock timeout, decode `response.content` only after that check succeeds (see the README example); copy’s documented lock timeout retains `WorkspaceLockTimeout`.
- Constructors now require `attention_reason`, `held_count`, and `notices` on `Destination`, `SetDestinationTestModeResponse200Destination`, and `GetReconciliationReportResponse200ReportsItemDestination`; they require nullable `upload_deadline_at` and `freshness_basis` on `GetEventResponse200DeliveriesItem`, `GetEventResponse200EventDeliveriesItem`, `ListEventsResponse200EventsDataItemDeliveriesItem`, and `ListEventsByCursorResponse200EventsDataItemDeliveriesItem`. Migration: supply these arguments with the generated model’s declared types, passing `None` explicitly for nullable fields rather than omitting them.
- Plan `creatives` is capped at 5 by default (≤30 KB) on `plans.show` and every plan body (index, store, copy, update, validate), with `creative_count`, `next_cursor`, `truncated`, and `continuation`. Migration: request further creatives through the plan read endpoint using each returned `next_cursor` until complete; do not treat an embedded plan body as the full creative list.
- Actions batch `data.actions`, propose `proposal.actions`, and dry-run `dry_run.actions` are capped at 25 by default (≤65 KB). Migration: follow `next_cursor` with the same inputs/filters; for saved proposals continue through the batch read endpoint rather than resubmitting a write.
- Actions index and plans index pages are byte-bounded and may contain fewer than `limit`/`per_page` rows. Migration: follow the server’s `next_cursor` (raw response metadata or additional properties where omitted from generated types), not `page=n+1` after a truncated page, which can skip rows.
- Inventory metrics `metrics`, `object_metrics`, and `changes` are each capped at 25 (≤22 KB), with per-section `pagination` and a base64 `next_cursor`. Migration: follow the returned `next_cursor` as `cursor` with unchanged scope/filters until every required section is complete.

### Retry classification

- Both `workspace_lock_timeout` and `proposal_not_recorded` are retryable on propose, execute, and copy; preserve `Retry-After` when present (delta seconds or an HTTP date) when scheduling a retry. No automatic retry is added.
- Use the public `plainrouter.launch_plans_copy` facade for copy: it retains `WorkspaceLockTimeout` for lock timeout and decodes `proposal_not_recorded` as `ProposalUnavailable`. Direct generated copy parsing remains unchanged.
- Pass the detailed response to `is_retryable_proposal_error(response.status_code, response)` (or pass the raw HTTPX response or raw JSON bytes) even when no model was parsed. If generated parsing raises before returning a detailed response, capture the raw response in an HTTPX response hook, read its body, and classify it instead; async hooks must await `response.aread()`. The helper returns a boolean without parsing malformed bodies into models; read `Retry-After` from the response headers.
- `plainrouter.launch_plans_copy.PlanCopyResponse` is the public type alias for the copy facade’s parsed result union, including `ProposalUnavailable` and `WorkspaceLockTimeout`; the detailed entry points return `Response[PlanCopyResponse]`, and `sync`/`asyncio` return `PlanCopyResponse | None`.
