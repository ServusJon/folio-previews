# Folio preview catalog

Reviewed interface screenshots for Folio, distributed through [Releases](https://github.com/ServusJon/folio-previews/releases/latest). The Folio application source is maintained separately.

Folio matches exact Audio Unit identifiers, verifies SHA-256 checksums, and caches matching images locally. Downloads require no GitHub login. Folio does not upload plugin lists, projects, usage history or local pictures. GitHub receives normal download requests.

Reviewed image bytes live in `images/`; `catalog.json` records exact identities, sizes and checksums. These files are versioned in Git and shipped as immutable Release assets. Folio also bundles a verified starter copy, so new installations can show matching previews immediately, offline. The December 2026 catalog contains 199 entries. It remains incomplete; previews may differ from installed versions. Experimental/custom plugins and images showing sign-in, license, onboarding or error dialogs were excluded. Third-party names and interface artwork remain the property of their owners; this repository grants no license to their artwork and implies no affiliation. Use an issue for corrections or removal.

## Contribute

1. In Folio, open Photos and capture or choose a plugin image. Capture may display plugin windows; photos stay local.
2. Review the full image. Exclude passwords, serial numbers, account names, project content, dialogs and unpublished interfaces. Confirm you may share the image.
3. Export the photo for review and attach it with its component identity to a GitHub issue. Submission requires your account. Folio contains no upload credential and never posts automatically.
4. A maintainer reviews it before adding it to a release. Issue attachments may already be public; check before submitting.

## Publish

`prepare_catalog.py` exports only entries marked approved in a local review list. It does not upload or scan the cache. Keep real review files private because they contain local paths. The example is not publishable.

```sh
python3 prepare_catalog.py review.local.json release-files --release previews-YYYY-MM-DD
```

Requires Python3 and Pillow. Publish `catalog.json` and PNG/JPEGs as release assets. Filenames are content hashes; entries use exact AU identifiers. The script caps releases at999 images, reserving the1,000th asset for the manifest. Larger collections must be partitioned first. Images are limited to12MiB and1600px. The first cohort uses optimized JPEGs with metadata removed, preserving full1600px previews while reducing download size. [GitHub release limits](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases).

No library databases, mappings, plugin binaries, audio projects, credentials or license-dialog captures belong here.

An optional onboarding contribution flow is planned: automatically generated plugin previews would enter private review before publication, without a contributor account. It is not deployed; the existing app does not silently upload images. Manually chosen photos remain excluded from automatic contributions.
