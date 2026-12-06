# OpenAPI spec-sync checklist

Use this checklist for every signed contract sync. The pull request must remain
unmerged until Robin countersigns it.

- [ ] Fetch `https://plainrouter.com/openapi.json` without transforming its bytes.
- [ ] Verify the fetched SHA-256 exactly matches the canonical value supplied by Robin.
- [ ] Replace `spec/openapi.json` with the verified live bytes.
- [ ] Update `spec/CHECKSUM` with the SHA-256, `info.version`, sync date, and source URL.
- [ ] Move the SDK and CLI package versions together through the `0.x` series.
- [ ] Regenerate `packages/sdk/src/generated` from `spec/openapi.json`.
- [ ] Run strict TypeScript typechecking.
- [ ] Run the SDK tests without live network calls.
- [ ] Regenerate again and confirm the committed generated output has no drift.
- [ ] Open the informational spec-drift job log and confirm it says
      `Live contract matches vendored sha256 <Robin-provided hash>.`; a green job
      alone is insufficient because mismatch and fetch-failure annotations do not
      fail this check.
- [ ] Confirm all required CI checks are green.

Robin countersign: ____________________

## Regenerating SDK packages on GitHub

After updating `spec/openapi.json` and `spec/CHECKSUM` on a branch, you can regenerate the SDK packages on GitHub instead of running every language toolchain locally:

1. Open **Actions → Regenerate SDK packages → Run workflow** (or run `gh workflow run regenerate.yml --ref main -f branch=<branch> -f expected_spec_sha256=<sha256>`).
2. Set `branch` to the branch whose packages should be regenerated (defaults to `main`) and optionally set `expected_spec_sha256` to verify `spec/openapi.json` against the expected digest before generation starts.
3. The workflow runs with read-only repository permissions and uploads a single `regenerate-<branch>` artifact (slashes in the branch name become `-`; retained for 7 days) containing `regenerate.patch` and `regenerate.stat`, along with a job summary showing the commit and the diff stat. An empty `regenerate.patch` means there is no drift.
4. Download the artifact, review `regenerate.stat` and `regenerate.patch`, apply the patch on the commit shown in the job summary (for example, `git apply --index regenerate.patch`), and commit and push the changes yourself so the normal CI checks run on the pull request.
