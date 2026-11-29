# Internationalization maintenance

## Source and release boundary

- The international edition is based on stable `v8.5.4` in the single upstream repository. Do not create language forks or rewrite upstream commits.
- Work in the isolated `international-edition` branch. Keep generated data, caches, builds, and test outputs on `F:`.
- Do not replace the original release artifacts or overwrite a tag. A push to the configured GitHub repository also triggers the existing GitFlic mirror workflow.

## Application catalogs

Catalogs live in `localization/<locale>/<category>.json`. Supported locales are `ru`, `en`, `es`, `zh-CN`, `pt-BR`, `de`, `fr`, `ja`, `ko`, and `it`; categories are `menu`, `settings`, `launcher`, `interface`, `ai`, and `game`.

Use stable English IDs. Keep action names, resource IDs, protocol fields, and save keys unchanged. Add each key to all ten catalogs. Use the same `{placeholder}` names in every translation. For plural messages, use the locale's plural forms rather than concatenating a translated label with a number.

`python tools/check_localization.py` checks JSON shape, encoding, duplicate keys, placeholders, and key parity. **Parity only checks the keys already present; it does not prove full UI coverage.** Track UI coverage separately by the audited display call sites. Do not report full localization until every user-facing string has a stable key and review in all ten locales.

`python -m unittest discover -s tests -q` runs the full regression suite. `tests/test_localization.py` protects language selection, fallback, formatting, and the boundary between display text and game data.

## Portal and history

- `python tools/build_site.py` builds the ten localized overview pages and SEO files.
- `python tools/build_history.py` requires the complete Git history and writes the original commit metadata to `site/history.json` plus localized history-view pages.
- `python tools/check_site.py` validates routes, metadata, local assets, sitemap entries, and record-to-Git parity.
- Commit SHA, author, date, and original subject are immutable source data. The current portal displays original subjects; it does not claim translated commit descriptions.
- Release notes and the technical game documentation still need separately reviewed translations before the edition can be called complete.

GitHub Pages uses `.github/workflows/pages.yml` with the official Pages Actions. It runs on `main` pushes or manual dispatch. Repository Pages settings were switched to GitHub Actions on 2026-11-29. This checkout is still on `international-edition`; the workflow has not been merged to `main`, so the public site is not deployed.

## Release acceptance

Before publishing, record per-language UI key coverage, translated docs/releases/history counts, save compatibility results, font checks on representative platforms, actual-game performance measurements, and Windows package build results. Do not substitute structural checks for these product checks. Keep stable `v8.5.4` release assets intact.

## Verification snapshot (2026-11-29)

This is an in-progress snapshot, not release acceptance:

- Source base: `v8.5.4` (`3ec2c56`), branch `international-edition`; the original 67 Git commits remain unchanged.
- Catalog structure: 10 locales × 6 categories, 312 matching message IDs per locale. This is key parity, not full interface coverage.
- Automated checks: 535 unit tests passed; localization, release allowlist, offline manual generation, history export, and local portal checks passed. A 40-day synthetic campaign was previously run for normal, archipelago, and modern-economy scenarios; it makes no live model calls.
- Windows: a PyInstaller portable build was created and launched from `dist`. Its 114,893,875-byte ZIP contains 397 entries, three CJK fonts, and no GGUF models, personal config, or saves. The Inno Setup source passes static checks, but no compiler is installed, so no new installer EXE was built.
- Offline help: the Russian page and nine locale routes are generated, with language switching. Localized routes include the translated overview and setup guide; remaining technical chapters are explicitly identified as Russian-only.
- Portal: 20 localized overview/history pages and 67 original commit records are generated locally. Commit messages are not translated. Pages is set to GitHub Actions, but the workflow has not reached `main` and the public site is not deployed.
- Documentation: README and setup guides are available in all ten languages (18 translated files plus the Russian source documents). The remaining technical documentation and all release descriptions still need translation.
- Not measured or completed: 100% static UI coverage, full history translations, live-model output quality, real-player save-library migration, performance comparison (including RAM/VRAM/token rates), full UI overflow/accessibility review, and public Pages deployment.
