---
id: ADR-0001
title: Promote one verified release artifact set
revision: 1
state: Current
decision_date: 2026-12-13
revision_date: 2026-12-13
approved_by: Project maintainer (current session)
approved_revision: 1
approval_ref: 2026-12-13 explicit ADR edition approval in project conversation
---

# Promote one verified release artifact set — edition 1

## Scope and context

GitHub Releases and PyPI will distribute one wheel and source distribution for
an accepted gz-mcp-lsp release. The package has no published baseline. The
existing three-platform CI validates a commit, and the distribution verifier
checks a clean outside-checkout install. A release additionally needs to tie
those checks to the same bytes the user will download.
[Approved release-readiness design](../superpowers/specs/2026-12-13-pre-1.0-release-readiness-design.md)

## Alternatives

- **Build once and promote.** Keep a successful candidate run and its manifest,
  then verify and publish those exact bytes after maintainer authorization.
  This requires retaining the run and its artifacts until the release completes.
- **Build independently for each channel.** Each upload can operate on its own
  schedule, but would need to demonstrate identical reproducibility or requalify
  a separate artifact set. That adds uncertainty when tooling or inputs move.
- **Upload a maintainer's local dist files.** This has less workflow setup, but
  requires a separate way to prove what produced each file and to enforce the
  same identity checks at each publishing boundary.

## Decision

1. `.github/workflows/release-candidate.yml` is manually dispatched for a
   reviewed checkout. It builds the sdist and wheel once, runs the project
   distribution verifier, and retains exactly those two files and a versioned
   manifest as one run artifact. The manifest records the full commit, release
   version, intended `v<version>` tag, filenames and SHA-256 digests. The build
   job has read access and uses no publishing credentials.
2. `.github/workflows/release.yml` is a separate manual promotion from the
   protected default branch. Inputs identify the successful candidate run, full
   accepted commit, tag, and reviewed manifest digest. Before public writes,
   check that the run belongs to this repository and the candidate workflow,
   that its commit and conclusion match, and that an annotated remote tag peels
   to that commit. Verify the manifest and rehash both exact files. Reject extra
   or missing artifacts, mismatched metadata, and failed or unavailable proof.
3. Give each publishing job only the permission it needs. The GitHub Releases
   job may write release assets. The PyPI job uses Trusted Publishing bound to
   this repository, `release.yml`, and the `pypi` environment, with OIDC available
   only to that job. Jobs download and check the approved artifacts before
   transfer. Treat candidate payloads as data in privileged jobs. Require
   maintainer authorization and the configured release environment review.
   Docs deployment stays under its own release authorization.
4. Make recovery channel-specific. Compare already published assets with the
   exact declared names and digests before resuming. Reject a mismatch and keep
   published files immutable. If the candidate artifact expires or needs to be
   rebuilt, qualify the replacement before publication. A published artifact
   that needs changed bytes requires the applicable new release version.

[PyPA publishing guide](https://packaging.python.org/en/latest/guides/publishing-package-distribution-releases-using-github-actions-ci-cd-workflows/) ·
[PyPI Trusted Publishing security model](https://docs.pypi.org/trusted-publishers/security-model/)

## Consequences and confirmation

Consumers receive the reviewed bytes from either package channel. The maintainer
must retain the identified candidate run and evidence until both transfers and
consumer checks finish. Publisher ownership, environment availability, and
release protections still need verification. ADR approval covers this design.
External configuration, workflow dispatch with public effects, tags and
publication follow their own authorization.

Rehearse without publication. Require rejection for a commit or tag mismatch,
manifest substitution, an extra file and a one-byte artifact change. For an
authorized release, independently download each artifact from both channels,
compare the digests, and verify the actual registry-installed product behavior.

## Approval evidence

The project maintainer replied “Approve ADR-0001 edition 001” on December 13,
2026, to the explicit approval request naming edition 001 and the SHA-256
`96ef369b6c24ae4b3121dccc8b679501f9b7f45d0c5a611b49e6d492ec8ad3e3`.
The response above is a transcription of the approval in the project session.
Administrative changes after review set the Current state, approval fields,
heading and relative link. [Exact reviewed proposal](../superpowers/specs/ADR-0001-001-release-artifact-provenance.md)

## Amendment history

Edition 001 — December 13, 2026, initial decision and approval metadata.
