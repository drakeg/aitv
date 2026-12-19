# Sprint ledger

This ledger is the durable project record for sprint-sized development. Git history and pull requests remain the detailed source of truth.

## Current era

| Sprint | PR | Goal / outcome |
| --- | --- | --- |
| 40 | #64 | Provider-aware title ranking. |
| 41 | #65 | Visible preferred-provider match feedback. |
| 42 | #66 | Quality/docs/tests audit and Agile definition of done. |
| 43 | #67 | Notification inbox pagination. |
| 44 | #68 | Page-preserving individual notification read action. |
| 45 | #69 | Page-preserving mark-all-read and shared safe redirects. |
| 46 | #70 | Elided notification page navigation. |
| 47 | #71 | Preferred-provider watch action labels. |
| 48 | #72 | Separate direct-watch destinations from provider discovery/listing links. |
| 49 | #73 | Validate TVmaze direct-watch destinations. |
| 50 | #74 | Expand trusted direct-watch provider coverage. |
| 51 | #75 | Fix current-page-aware notification pagination. |
| 52 | #76 | Prefer source-supplied episode-specific direct-watch links. |
| 53 | #77 | Path-scope ABC/CBS/NBC/FOX direct-watch recognition. |
| 54 | #78 | Complete network path scoping for PBS and The CW. |
| 55 | #79 | Normalize provider-preference aliases against canonical upstream names. |
| 56 | #80 | Establish repository-wide coding/sprint standards and Live TV/EPG architecture boundaries. |
| 57 | #81 | Add the normalized Channel / Program / Airing persistence foundation and schedule invariants. |
| 58 | #82 | Normalize trustworthy TVmaze schedule data into idempotent EPG persistence. |
| 59 | #83 | Add the first region-aware Live TV now/next guide backed by normalized EPG data. |
| 60 | #84 | Add per-user Live TV channel Favorites and Favorites-only guide filtering. |
| 61 | #85 | Introduce a shared EPG schedule-source adapter contract and move TVmaze ingestion behind it. |
| 62 | #86 | Persist trusted channel destinations separately from schedule data and render only explicit playable destinations. |
| 63 | #87 | Add Live TV channel/program search and preferred-provider destination ranking. |
| 64 | #88 | Add supported manual and opt-in recurring EPG refresh operations. |
| 65 | #89 | Add protected Django-admin inspection for normalized EPG data and operator management of trusted channel destinations. |
| 66 | #90 | Persist trusted episode/show playback at the airing level and prefer it over broader channel destinations for the current airing. |
| 67 | #91 | Preserve authoritative TVmaze airstamp date/timezone in EPG normalization and reject ambiguous schedule timestamps. |
| 68 | #92 | Add durable per-region EPG refresh state and stale-data visibility in the Live TV guide. |
| 69 | #93 | Record EPG refresh failures per region while preserving prior successful guide state and exposing safe operator/user warnings. |
| 70 | #94 | Distinguish failed TVmaze requests from legitimate empty schedules during EPG refresh without breaking fail-soft home discovery. |
| 71 | #95 | Add database liveness and EPG-aware readiness endpoints plus a Docker liveness healthcheck. |
| 72 | #96 | Centralize EPG region/staleness health policy for consistent guide and readiness behavior. |
| 73 | #97 | Surface missing EPG refresh state in the Live TV guide so user-facing warnings match readiness semantics. |
| 74 | #98 | Add normalized channel-category filtering to the Live TV guide while preserving search and Favorites state. |
| 75 | #100 | Prioritize signed-in viewers' Favorite channels in the normal Live TV guide while preserving alphabetical order within groups. |
| 76 | #101 | Rank multiple current-airing destinations by scope first and viewer preferred provider within scope. |
| 77 | #102 | Show episode-vs-show scope for selected airing destinations without mislabeling channel-wide playback. |
| 78 | #103 | Preserve every distinct TVmaze scheduled episode for EPG refresh while keeping home discovery deduplicated by show. |
| 79 | #104 | Reconcile complete EPG snapshots so cancelled/removed current or future airings do not linger, while preserving retention history. |
| 80 | #105 | Fetch complete-snapshot EPG sources without an artificial row cap before reconciliation. |
| 81 | #106 | Fail closed when a non-empty complete snapshot yields zero valid normalized airings, preserving the prior guide. |
| 82 | #107 | Reject partially malformed complete TVmaze snapshots before persistence or reconciliation. |
| 83 | #108 | Require stable airing/channel/program identities for every complete TVmaze snapshot row before reconciliation. |
| 84 | #109 | Reject conflicting duplicate airing identities/timing in complete TVmaze snapshots and collapse exact duplicates. |
| 85 | #110 | Add a trusted playable-now-only Live TV guide filter that composes with search/category/Favorites state. |
| 86 | #111 | Extend the Live TV guide from Now/Next to Now/Next/Later using the next two normalized future airings. |
| 87 | #112 | Scope Live TV search to channel names and visible Now/Next/Later program slots so every match is visible. |
| 88 | #113 | Require a current airing as well as a trusted destination for the playable-now Live TV filter. |
| 89 | #116 | Add explicit Starts soon / Upcoming states for Live TV channels with future guide data but no current airing. |
| 90 | #117 | Add a Starts soon-only Live TV filter for future-only channels beginning within one hour. |
| 91 | #118 | Order the Starts soon-only Live TV view by Favorites first, then soonest start time. |
| 92 | #119 | Show a minute countdown for future-only Live TV channels beginning within one hour. |
| 93 | #122 | Auto-refresh the Live TV guide every minute while visible and idle so countdowns and schedule state stay current. |
| 94 | #125 | Add a Live now-only guide filter for channels with a current airing, independent of playback availability. |
| 95 | #128 | Add an Ending soon-only Live TV filter for current programs with 30 minutes or less remaining. |
| 96 | #129 | Add a region-scoped per-channel schedule detail page for the current program and next 12 hours. |
| 97 | #130 | Scope TVmaze complete-snapshot reconciliation to the explicitly requested source schedule date. |
| 98 | #132 | Refresh TVmaze EPG data across an atomic configurable multi-day horizon, defaulting to today + tomorrow. |
| 99 | #134 | Add source-date day navigation to per-channel schedules across the configured EPG horizon. |
| 100 | #135 | Preserve filtered Live TV guide state across channel schedule navigation with a safe local return target. |
| 101 | #136 | Add account-scoped Favorite toggling on channel schedules while preserving the selected day and enforcing viewer region. |
| 102 | #137 | Share visibility-aware Live TV auto-refresh with channel schedules so timing state stays current. |
| 103 | #138 | Expose trusted current-airing playback actions on channel schedules without implying future playback. |
| 104 | #139 | Add a live Ends in X min countdown to the current channel-schedule airing. |
| 105 | #140 | Add Starts in X min timing for the next channel-schedule airing when it begins within one hour. |
| 106 | #141 | Surface shared EPG refresh health and freshness warnings on channel schedule pages. |
| 107 | #142 | Centralize trusted Live TV destination ranking/selection across the guide and channel schedules. |
| 108 | #143 | Share EPG refresh metadata and health warning presentation across Live TV pages. |
| 109 | #144 | Avoid misleading refresh-age metadata when the first tracked EPG refresh fails. |
| 110 | #145 | Centralize regional EPG health context mapping for all Live TV views. |
| 111 | #146 | Distinguish the next channel-schedule airing from later upcoming programs. |
| 112 | #147 | Align the over-one-hour channel-schedule regression with the Sprint 111 Next label. |
| 113 | #148 | Show per-day normalized airing counts in channel-schedule navigation. |
| 114 | #149 | Show the selected channel-schedule date's airing count in the page summary. |
| 115 | #150 | Mark the selected channel-schedule day with accessible aria-current date state. |
| 116 | #151 | Add full-date and airing-count accessible labels to schedule-day navigation. |
| 117 | #152 | Add semantic machine-readable start/end times to channel-schedule airings. |
| 118 | #153 | Remove Compose interpolation warnings, add Docker deployment/operations documentation, and bring planning/documentation hygiene up to date. |
| 119 | #154 | Add truthful empty schedule-day navigation to the nearest populated dates in the configured EPG horizon. |
| 120 | #157 | Audit and improve the Live TV keyboard/screen-reader flow, including landmarks, semantic times, new-tab announcements, and user-controlled auto-refresh. |
| 121 | #158 | Bound Live TV request queries as channel count grows and aggregate schedule-day counts in the database. |
| 122 | #159 | Add shared-policy EPG health/age diagnostics and sanitized degraded-region warnings to Django admin. |
| 123 | #160 | Evaluate additional EPG sources and defer integration because no candidate currently satisfies live-data, commercial-rights, trust, and no-unapproved-cost constraints. |
| 124 | #161 | Add a hardened single-host/pilot production Docker path with Gunicorn, WhiteNoise, Caddy-managed HTTPS, deployment security checks, and runtime smoke tests. |
| 125 | #164 | Add operator-configurable guest-facing site name and welcome messaging for pilot/demo usability. |
| 126 | #165 | Add operator-configurable default guest region for anonymous discovery and Live TV while preserving signed-in viewer overrides. |
| 127 | #166 | Add operator-controlled guest-first navigation that can hide anonymous Login/Register prompts while preserving account functionality. |
| 128 | #167 | Add a staff-only operator dashboard with guest configuration summary, sanitized EPG health, and preview/configuration links. |
| 129 | #168 | Warn staff when the operator guest region is not included in recurring EPG refresh configuration. |
| 130 | #169 | Add staff-only absolute guest home and Live TV launch URLs for pilot distribution channels. |
| 131 | #170 | Make operator dashboard Admin actions permission-aware while preserving a useful read-only staff view. |
| 132 | #171 | Add a permission-gated inline guest-settings form to the staff operator dashboard. |
| 133 | #172 | Add an operator pilot-readiness checklist for guest configuration, EPG-region coverage, and healthy guide data. |
| 134 | #173 | Prepare a hospitality pilot demo guide and structured interview/evidence template for commercial validation. |
| 135 | #175 | Add accessible one-click Copy controls for guest Home and Live TV launch URLs. |
| 136 | #177 | Preserve authoritative per-airing episode title/season/number metadata and surface it in Live TV guide/search/schedules. |
| 137 | #178 | Add accessible current-program progress indicators derived from normalized airing start/end times. |
| 138 | #179 | Make staff operator Preview actions render the true anonymous guest experience while preserving the staff session for exit. |
| 139 | #180 | Restore reliable debug/test static rendering while retaining WhiteNoise manifest storage in production. |
| 140 | #181 | Remove debug/test WhiteNoise missing-STATIC_ROOT warnings while preserving production middleware/static behavior. |
| 141 | #182 | Add tested SQLite backup/verification and guarded restore tooling for single-host pilot operations. |
| 142 | #184 | Add an opt-in scheduled verified-backup profile with bounded retention for single-host pilot deployments. |
| 143 | #185 | Surface scheduled-backup integrity and freshness through Docker health. |
| 144 | #186 | Smoke-test the actual production backup profile end-to-end in CI. |
| 145 | #187 | Rehearse the guarded production restore path end-to-end in CI. |
| 146 | #188 | Add printable operator guest-launch materials with self-contained same-site QR codes. |
| 147 | #189 | Add a branded ready-to-copy guest handoff message for digital welcome channels. |
| 148 | #190 | Add a guest-first branded home welcome panel with prominent Live TV and discovery actions. |
| 150 | #200 | Responsive guest navigation and mobile layout; browser verification pending. |
| 151 | #205 | Isolate operator panel styles from discovery tiles; browser verification pending. |
| 93 | #121 | Show an Ends in X min countdown for the current Live TV airing. |
| 89 | #115 | Fix Live TV Favorite-toggle redirect encoding so preserved search/category filters cannot crash the request. |

## Maintenance initiatives

- **PR #155 — Mad Mallard standards adoption:** repository governance files, verified badge automation, standards CI, migration-drift enforcement, schema-state cleanup, security/release policy, and commercialization hypotheses. This maintenance work does not renumber the product sprint sequence.
- **PR #156 — Full Django test discovery:** restore package markers for `core` and `watchlist`, repair stale assertions exposed by the previously skipped modules, and protect CI against silently losing those modular tests again. The restored suite exercises 321 tests.

## Planned queue

These are the current near-term sprint targets. They are prioritized guidance rather than promises; discoveries from testing, CI, security, or source behavior can reorder them. Detailed acceptance direction lives in `docs/backlog.md`.

| Sprint | Planned focus |
| --- | --- |
| 149 | Pilot release readiness and guest workflow regression audit; connected regression merged in #198. |
| 152 | Configurable guest accent palettes: classic red, coastal blue, woodland green. |

## Earlier development

Sprints 1-39 established the Django foundation, live-source ingestion, accounts, Watchlist/Favorites, provider-first discovery, regional availability, per-user discovery preferences, release notifications, Docker operation, provider enrichment, strict regional filtering, Favorite-first ranking, and reliability hardening. Earlier PR history remains available in GitHub; future sprints should be entered here as they are opened rather than reconstructed from chat history.

## Maintenance rule

Every merged sprint should leave this ledger accurate. If a sprint is split, superseded, or closed without merge, record that outcome instead of silently renumbering history.
