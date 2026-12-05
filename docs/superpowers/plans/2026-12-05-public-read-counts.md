# Public reading counters

Approved design: remove reading duration; small gray text at the bottom of article content and resource introductions, 阅读 N 次 on articles and 浏览 N 次 on resource and other pages. No like controls. Preserve comic visual system and existing GA4.

1. Add isolated first-party JS/CSS adapter for public Vercount POST counter. Normalize canonical article URLs, consolidate inline/standalone guide routes, identify validated resources by stable URL hash. Send no raw queries, names or form data; omit credentials and UV tracking. Disable requests on previews and owner opt-out. Hide on failure, never fabricate numbers.
2. Remove visible reading duration from static HTML, active article/guide reader scripts. Inject hashed counter assets on all public HTML; maintain immutable asset headers. Explain separate public count processing in privacy section.
3. Test shared IDs, inline switching/races, resource validation, failure/opt-out, all HTML injection, and desktop/mobile rendering. Publish conflict-checked changes to existing GitHub/Pages deployment; verify live asset injection.

Review focus: reading duration reinserted by dynamic scripts; resource query strings leaking; stale responses after article switches; counter mutation loops; API outages blocking content. Pin these with targeted behavior checks before release.
