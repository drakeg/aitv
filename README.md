# aitv

<!-- madmallard-badges:start -->
[![Django 6.1.4](https://img.shields.io/badge/Django%206.1.4-092E20?logo=django&logoColor=white)](https://www.djangoproject.com/) [![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)](https://www.docker.com/) [![Docker Compose](https://img.shields.io/badge/Docker%20Compose-2496ED?logo=docker&logoColor=white)](https://docs.docker.com/compose/) [![Python 3.15](https://img.shields.io/badge/Python%203.15-3776AB?logo=python&logoColor=white)](https://www.python.org/) [![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)

[![ci](https://github.com/drakeg/aitv/actions/workflows/ci.yml/badge.svg)](https://github.com/drakeg/aitv/actions/workflows/ci.yml) [![security](https://github.com/drakeg/aitv/actions/workflows/security.yml/badge.svg)](https://github.com/drakeg/aitv/actions/workflows/security.yml) [![standards](https://github.com/drakeg/aitv/actions/workflows/standards.yml/badge.svg)](https://github.com/drakeg/aitv/actions/workflows/standards.yml) [![License](https://img.shields.io/github/license/drakeg/aitv)](https://github.com/drakeg/aitv/blob/HEAD/LICENSE) [![Issues](https://img.shields.io/github/issues/drakeg/aitv)](https://github.com/drakeg/aitv/issues) [![Pull requests](https://img.shields.io/github/issues-pr/drakeg/aitv)](https://github.com/drakeg/aitv/pulls)
<!-- madmallard-badges:end -->

aitv is a Django-based personal streaming dashboard for discovering movies and TV from live upstream sources, seeing where titles are actually available, and keeping account-specific Watchlist and Favorite state.

The goal is fewer clicks to legitimate content. Direct network/service destinations are preferred when a source actually supplies them; TMDB is used for discovery, metadata, canonical identity, and regional provider context rather than treated as the viewing destination. A unified Live TV/EPG experience is now being built across legitimate sources: the normalized region-aware Now / Next / Later guide with explicit Ends in X min for current airings plus Starts in X min / Upcoming states for future-only channels and a Starts soon-only filter for programs beginning within the next hour, ordered by Favorites first for signed-in viewers and then by soonest start time, with the Live TV page refreshing itself every minute when visible and idle so countdowns and schedule state stay current is available at `/live-tv/`, with search intentionally scoped to channel names and those visible program slots so a result always shows the text that matched, signed-in viewers can Favorite channels, see Favorites prioritized at the top of the normal guide, combine Favorites filtering with channel/program search, normalized category filtering, and a live-now-only filter for channels currently airing a program, an ending-soon-only filter for current programs with 30 minutes or less remaining, plus a playable-now-only filter that additionally requires an explicit trusted airing/channel destination, and receive preferred-provider ranking among explicit playable channel destinations. Trusted channel destinations remain stored separately from schedule metadata so search or preference ranking never invents playback availability. Trusted source-supplied episode/show destinations are also persisted separately at the airing level and can override a broader channel destination only for the matching current airing. When multiple legitimate airing destinations exist, episode-specific scope wins first and the signed-in viewer's preferred providers break ties within that scope. The guide visibly labels whether the selected airing destination is episode-specific or show-level; channel-wide destinations are not mislabeled as airing-scoped. Source and playback boundaries are documented in `docs/live-tv-epg.md`.

## Current capabilities

- Live US TV schedule discovery from TVmaze, including network/web-channel and episode context when supplied
- Live free-movie discovery from the Internet Archive
- Live TMDB TV and movie discovery, including daily TV trending plus on-the-air/popular TV pools
- Provider-first cards that distinguish direct-watch destinations from metadata/source-detail links
- Regional TMDB provider availability with access types such as Free, Free with ads, Subscription, Rent, and Buy
- Compact provider pills with expandable `+N more` choices instead of stretching card rows
- Per-user US/region availability behavior, category preferences, TV-first/Balanced/Movies-first content mix, and preferred streaming-service ordering/ranking with live `On <provider>` match feedback and provider-specific watch-option labels when the preferred service is the best reported regional choice
- Independent per-user Watchlist and Favorite state; Favorites are prioritized in discovery and can drive release notifications
- Paginated in-app Favorite release notifications plus optional SMTP email delivery
- Optional Docker notification worker for recurring Favorite release checks
- Optional production backup worker for recurring verified SQLite snapshots with bounded retention in a separate host-mounted directory and Docker health based on backup integrity/freshness
- Staff-only printable guest launch sheet with internally generated same-site Guest Home and Live TV QR codes for hospitality pilot distribution
- Branded ready-to-copy guest handoff message for welcome emails/texts, Wi-Fi portals, and digital guest guides without tracking or URL shorteners
- Guest-first branded Home welcome panel with a primary Live TV action and direct jump into movie/show discovery for anonymous hospitality users
- Tested `refresh_epg` management command plus optional Docker EPG worker for recurring normalized Live TV guide with per-channel source-date schedule browsing across the configured EPG horizon
- Source-supplied episode title/season/number preserved per normalized airing and shown in Live TV guide/channel schedules without implying playback availability
- Accessible current-program progress indicators derived only from normalized airing start/end times in the guide and channel schedule
- Live-source-only home discovery: no seeded/sample catalog fallback
- Configurable Docker host port and persistent SQLite data volume
- Operator-configurable guest-facing site name and welcome message through Django admin
- Operator-configurable default guest region for anonymous discovery and Live TV, with signed-in account preferences taking precedence
- Operator-configurable guest-first navigation that can hide Login/Register prompts while preserving account features when enabled
- Staff-only operator dashboard with guest configuration summary, sanitized EPG health, preview links, and direct settings/diagnostics access
- Operator-selectable classic red, coastal blue, or woodland green accent palettes (existing deployments default to classic)
- Operator warning when the guest default region is missing from the configured EPG refresh regions
- Staff-only absolute guest home and Live TV launch URLs for Wi-Fi portals, welcome messages, QR setup, and guest tablets
- Accessible one-click Copy controls for guest launch URLs with manual-copy fallback
- Permission-aware operator dashboard actions that hide unavailable Admin links instead of presenting dead configuration/diagnostic controls
- Permission-gated inline operator form for guest site name, welcome text, default region, and guest account prompts
- Operator pilot-readiness checklist for saved guest settings, EPG-region coverage, and healthy guide data
- Staff-only true guest preview mode that suppresses account personalization/controls while preserving the operator session for exit
- Automated Django checks and tests in GitHub Actions

## Live-data and provider policy

The dashboard is **live-source only**. It does not render seeded examples or local sample catalog rows when upstream discovery is unavailable. Persisted `ContentItem`/`ContentAvailability` data supports saved titles and provider-aware user state; it is not substituted for live home-page discovery.

aitv does not invent provider URLs. A provider-specific/direct button is shown only when an upstream source supplies a legitimate destination. TMDB regional watch context can identify services and access types, but its regional watch-options URL is kept as a regional options destination rather than guessed into provider deep links.

Missing upstream fields stay visibly unavailable instead of being fabricated. Availability varies by title and region.

## Project structure

```text
aitv/
├── content/         # Catalog persistence, provider detection, and live-source adapters
├── core/            # Dashboard, profile/preferences, registration, and tests
├── notifications/   # Favorite release detection, inbox, email state, and worker tests
├── streamhub/       # Django project package (settings, URLs, WSGI)
├── watchlist/       # Per-user Watchlist/Favorite page and controls
├── static/          # Site CSS and JavaScript
├── templates/       # Shared, account, content, notification, and watchlist templates
├── Dockerfile
├── docker-compose.yml
├── manage.py
└── requirements.txt
```

`streamhub/` is the historical Django project-package name; the application/product is **aitv**.

## Docker deployment and operations

The development/testing Docker guide is maintained in `docs/docker-deployment.md`. A separate hardened single-host/pilot production path is documented in `docs/production-deployment.md` and uses Gunicorn, WhiteNoise, Caddy-managed HTTPS, production Django security settings, and no application source bind mount.

The production path deliberately retains SQLite and defaults to one Gunicorn worker. It is intended for a small SMB pilot, not horizontal scaling or high availability.

Both Docker runbooks use the repository's tested `scripts/sqlite_backup.py` helper for consistent SQLite backups, integrity verification, and explicitly guarded offline restores.

## Quick local testing with Docker

```bash
git clone https://github.com/drakeg/aitv.git
cd aitv
cp .env.example .env
docker compose up -d --build
docker compose logs -f web
```

The web container runs migrations and starts Django. It does **not** load demo content. The default site is `http://127.0.0.1:8000/`.

To use another host port, set for example:

```dotenv
APP_PORT=8007
```

The source tree is bind-mounted, so normal Python/template/static edits are picked up by Django's development reloader. Rebuild when dependencies or the Dockerfile change. Development/debug mode uses Django's non-manifest static storage so local template/static rendering does not require `collectstatic`; the production path keeps WhiteNoise compressed manifest storage and runs `collectstatic` during startup/validation. WhiteNoise middleware is likewise production-only, avoiding missing-`STATIC_ROOT` warnings in local/debug runs while preserving production static serving.

Useful commands:

```bash
docker compose up -d --build
docker compose logs -f web
docker compose run --rm web python manage.py check
docker compose run --rm web python manage.py test
docker compose run --rm web python manage.py createsuperuser
docker compose down
```

### Persistent SQLite data

Compose stores the development database in the named `aitv_data` volume at `/data/db.sqlite3`. This avoids the common SQLite locking problems caused by using the bind-mounted source tree as the active database location.

**Do not use `docker compose down -v` unless you intentionally want to delete the persisted local database volume.** Normal `docker compose down` keeps it.

`SQLITE_DB_PATH` and `SQLITE_TIMEOUT_SECONDS` can override the defaults when needed.

## Accounts and personalization

Registration signs a new user in immediately. Existing users have login/logout, Profile, Watchlist, Favorites, and notifications.

Discovery tuning is account-specific. The public/default experience remains neutral: one user's category, content-mix, region, or provider choices never change another account. News and Soap/Soap Opera are ordinary selectable categories rather than globally suppressed categories.

Preferred streaming services affect ordering only. If TMDB reports legitimate regional providers, a signed-in viewer's selected services are moved ahead in each title's provider choices. As live provider context loads, matching non-favorite titles are also promoted ahead of other non-favorites and show an `On <provider>` badge. Favorites remain the highest-priority account signal, and all nonmatching titles remain available.

## Live source workflow

### TVmaze

TVmaze supplies scheduled TV plus show/network or web-channel, episode, runtime, airtime, genres, and official destinations where available. A card can remain useful as schedule metadata even when TVmaze does not publish a direct show URL. aitv can lazily resolve an exact TVmaze title to a canonical TMDB title for regional provider context and saved/Favorite state. For the normalized Live TV guide, TVmaze now passes through the shared EPG schedule-source adapter contract before Channel/Program/Airing persistence. Home discovery intentionally deduplicates repeated airings of the same show into one card, while EPG refresh disables that discovery deduplication so every distinct scheduled episode can be persisted. Its timezone-aware episode `airstamp` determines the actual calendar date and instant of each airing; entries without an authoritative dated timestamp are skipped instead of assigned a guessed server-local date. Future schedule sources must normalize to the same contract and keep their own provenance.

### Internet Archive

The Internet Archive adapter pulls current public movie records from its search endpoint and links to playable item pages supplied by the source.

### TMDB

TMDB supplies movie/TV discovery, metadata, canonical IDs, and regional watch-provider context. Configure either credential; both are not required:

```dotenv
TMDB_API_KEY=your_key_here
# or
TMDB_READ_ACCESS_TOKEN=your_read_token_here
```

Provider context is ordered Free → Free with ads → Subscription → Rent → Buy, then adjusted within that legitimate result set for a signed-in viewer's preferred services. Cards show the first two providers compactly and allow the remaining provider names/access types to be expanded in place.

TMDB failures or missing credentials do not prevent other live sources from loading. TVmaze discovery also degrades to an empty section on upstream failure; the EPG refresh path instead treats transport, HTTP, malformed JSON, and unexpected response-shape failures as failed refresh attempts, not successful zero-airing updates.

## Live TV EPG refresh

Refresh normalized TVmaze-backed EPG data manually with:

```bash
docker compose run --rm web python manage.py refresh_epg
```

The command defaults to the US region. Repeat `--region` or use comma-separated `--regions` for multiple regions, for example:

```bash
docker compose run --rm web python manage.py refresh_epg --regions US,CA
```

For recurring Docker refreshes, enable the opt-in `epg` profile:

```bash
docker compose --profile epg up -d --build
```

The EPG worker shares the same image, `.env`, and `aitv_data` SQLite volume as the web container. By default it refreshes `US` every 1800 seconds, refreshes two consecutive TVmaze schedule dates (today + tomorrow), and keeps expired source airings for 6 hours. TVmaze refreshes are treated as complete snapshots only for the explicitly requested country/date pair, so removed or cancelled current/future airings are reconciled within that source schedule date without deleting valid airings already stored for another date. Complete-snapshot sources are fetched without an artificial row cap before reconciliation, preventing truncated source data from being mistaken for a full snapshot. A TVmaze complete snapshot is accepted for reconciliation only when every returned row can be normalized and carries stable episode, channel, and show identities. Duplicate airing IDs must also agree on channel, show, and normalized timing; conflicting duplicates fail closed, while exact duplicates are collapsed before persistence. Any malformed or inconsistent row causes the refresh to fail closed before persistence or reconciliation, preserving the previous guide instead of partially applying an untrustworthy snapshot. Configure `EPG_REGIONS`, `EPG_REFRESH_INTERVAL_SECONDS`, `EPG_RETENTION_HOURS`, `EPG_DAYS` (1–7, default 2), and `EPG_STALE_AFTER_SECONDS` in `.env`. The Live TV guide displays the last completed refresh age, warns when it exceeds the stale threshold (default 7200 seconds), and separately warns when the latest refresh attempt failed. Failure details remain operator-only in Django admin; the previous successful refresh timestamp and airing count are preserved. The worker is not started by ordinary `docker compose up`.

### Managing channel destinations

Django admin exposes the normalized Live TV models for operator inspection. Channels, Programs, Airings, and Channel Favorites are source/account-owned and therefore read-only for add/delete operations. Open an existing Channel in admin to add or maintain trusted `ChannelDestination` rows (provider, URL, access type, destination type, and provenance source). Only destinations explicitly marked `Direct playback` or `User-owned tuner` can become Watch actions in the guide. Playable destinations entered through admin must use HTTP or HTTPS.

## Favorite release notifications

Favorites are distinct from ordinary Watchlist saves. The release checker looks for newly reported TV release state for eligible saved TMDB TV Favorites, creates in-app notifications, and can optionally send email. The authenticated notification inbox displays 25 newest-first notifications per page while the navigation badge continues to reflect the account's total unread count. Pagination includes direct page-number links with an elided range for longer histories, alongside Previous/Next controls. Marking one notification or all notifications read keeps the viewer on the current inbox page; both return targets use the same same-site URL validation before redirecting.

Run a one-time check manually with:

```bash
docker compose run --rm web python manage.py check_release_notifications
```

For recurring checks in Docker, enable the opt-in profile:

```bash
docker compose --profile notifications up -d --build
```

The worker uses the same image, `.env`, and `aitv_data` SQLite volume. It runs a check, waits `RELEASE_CHECK_INTERVAL_SECONDS`, and repeats. The default is 3600 seconds. Empty, non-numeric, or zero interval values fall back to 3600. A failed individual check is logged and retried on the next interval; the worker also uses `restart: unless-stopped`.

The worker is **not** started by ordinary `docker compose up` unless the `notifications` profile is selected.

SMTP is optional. Without SMTP, recurring checks can still create in-app notifications.

## Configuration

| Variable | Default | Purpose |
| --- | --- | --- |
| `APP_PORT` | `8000` | Host port exposed by Docker Compose. |
| `DJANGO_SECRET_KEY` | development fallback in Compose | Django signing secret; set a real secret outside local development. |
| `DJANGO_DEBUG` | `true` | Enables/disables Django debug mode. |
| `DJANGO_ALLOWED_HOSTS` | local hosts in Compose | Comma-separated accepted hostnames. |
| `SQLITE_DB_PATH` | `/data/db.sqlite3` in Compose | Active SQLite database path. |
| `SQLITE_TIMEOUT_SECONDS` | `30` | SQLite busy timeout. |
| `TMDB_API_KEY` | empty | Optional TMDB v3 API-key authentication. |
| `TMDB_READ_ACCESS_TOKEN` | empty | Optional TMDB Bearer-token authentication; preferred when set. |
| `TMDB_TIMEOUT_SECONDS` | `5` | TMDB request timeout fallback. |
| `SOURCE_TIMEOUT_SECONDS` | `5` | Shared upstream-source timeout. |
| `EPG_REGIONS` | `US` | Comma-separated two-letter regions refreshed by the opt-in EPG worker. |
| `EPG_REFRESH_INTERVAL_SECONDS` | `1800` | Positive whole-number interval for recurring EPG refreshes. |
| `EPG_RETENTION_HOURS` | `6` | Non-negative hours of expired source airings retained during refresh cleanup. |
| `EPG_DAYS` | `2` | Consecutive TVmaze schedule dates refreshed per region, from 1 through 7. |
| `RELEASE_CHECK_INTERVAL_SECONDS` | `3600` | Positive whole-number interval for the opt-in notification worker. |
| `SMTP_HOST` | empty | SMTP server; empty disables release-notification email. |
| `SMTP_PORT` | `587` | SMTP port. |
| `SMTP_USERNAME` | empty | Optional SMTP username. |
| `SMTP_PASSWORD` | empty | Optional SMTP password. |
| `SMTP_USE_TLS` | `true` | Enable SMTP TLS. |
| `DEFAULT_FROM_EMAIL` | empty | Sender address for notification email. |

## Standard local setup without Docker

```bash
git clone https://github.com/drakeg/aitv.git
cd aitv
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver
```

On Windows PowerShell use `.venv\Scripts\Activate.ps1` to activate the environment. Django admin is available at `/admin/`; create an admin with `python manage.py createsuperuser` when needed.

## Testing

```bash
python manage.py check
python manage.py test
```

Or through Docker:

```bash
docker compose run --rm web python manage.py test
```

GitHub Actions validates Docker Compose configuration with warning-free output, rejects uncommitted Django migration drift, syntax-checks every `static/js/*.js` file with Node, smoke-tests the production application image plus the verified backup/guarded-restore workflow, runs Django checks, and runs the complete test suite for pull requests and pushes to `main`. A separate read-only repository-standards workflow validates required governance files and README badge drift.

## Project planning and backlog

Repository-owned planning lives in:

- `docs/sprints.md` — sprint history plus the numbered near-term queue.
- `docs/backlog.md` — prioritized upcoming work, acceptance direction, maintenance debt, and deferred ideas.
- `docs/agile.md` — sprint workflow and definition of done.
- `docs/coding-standards.md` — implementation and maintenance standards.
- `docs/docker-deployment.md` — development/testing Docker operation.
- `docs/production-deployment.md` — hardened single-host/pilot production deployment and operational boundaries.
- `docs/accessibility.md` — Live TV accessibility and timed-refresh interaction contract.
- `docs/epg-source-evaluation.md` — current candidate EPG/source licensing, cost, technical-fit, and trust decisions.
- `AGENTS.md`, `CONTRIBUTING.md`, `RELEASES.md`, and `SECURITY.md` — repository operating, contribution, release, and security rules.
- `SPRINTS.md` and `BACKLOG.md` — standards-compatible root summaries that point to the detailed records above.
- `docs/commercialization.md` — explicitly unvalidated SMB pilot, value, pricing, and customer-validation hypotheses.
- `docs/pilot-demo.md` — structured hospitality demo flow, discovery questions, paid-pilot ask, and evidence rules.
- `docs/pilot-interview-template.md` — one-record-per-conversation template for problem, objection, willingness-to-pay, and follow-up evidence.

Planning docs are updated as work is completed, reprioritized, or newly discovered so development does not depend on chat history.

### Definition of done

Feature and maintenance work is expected to keep implementation, tests, and documentation synchronized. Behavior changes should include regression coverage at the most appropriate layer and update README/product/operations documentation when user-visible behavior, configuration, architecture, or operating procedures change. CI must pass before a sprint PR is treated as ready. The full sprint workflow and maintenance-review checklist live in `docs/agile.md`. Repository coding rules live in `docs/coding-standards.md`, and the durable sprint history is maintained in `docs/sprints.md`.

## Architecture notes

`core.views.home` assembles live discovery from TVmaze, Internet Archive, and TMDB. Server-side ranking accounts for direct-watch usefulness, user content mix, categories, and known Favorite state. Browser-side enrichment adds TMDB context to eligible TVmaze cards near the viewport and can immediately synchronize Watchlist/Favorite state and provider choices without a page refresh.

The default Docker path remains development-focused for rapid local iteration. The separate production Compose path uses Gunicorn, WhiteNoise, Caddy-managed HTTPS, persistent SQLite, and the optional workers without source bind mounts. That production path is intentionally single-host/pilot scale; client/server database and high-availability work remain demand-driven future architecture. Sprint 71 adds lightweight built-in operational health endpoints: `/health/live/` checks the web process/database path and is used by Docker Compose healthcheck; `/health/ready/` additionally evaluates configured EPG regions against refresh failure/staleness state and returns HTTP 503 when degraded. Readiness responses never expose stored upstream error details. Sprint 72 centralizes region normalization, stale-threshold handling, and EPG state evaluation so the Live TV guide and readiness endpoint use the same policy. Sprint 73 also surfaces the shared `missing` state in the Live TV guide, warning when schedule rows exist before any tracked refresh has completed.

## Security and provider authentication

Do not commit real API keys, SMTP passwords, or production secrets. `.env` is ignored by Git; use appropriate secret storage for deployed environments. State-changing account/catalog/Watchlist/Favorite actions use POST requests with Django CSRF protection.

aitv does not bypass provider authentication or DRM and does not store/replay raw streaming-provider passwords. Future provider-account connections should use provider-supported OAuth/token/session mechanisms where available.

## Status

aitv now centers live TV/movie discovery, a normalized adapter-based Live TV/EPG persistence path with source-provenanced channel destinations, truthful provider/network visibility, recognized provider watch destinations supplied by live sources (visibly labeled `Direct watch`; unrecognized official sites remain details-only; recognized coverage includes The Roku Channel and both Prime Video's native domain and scoped Amazon video paths), compact regional provider choices whose TMDB links are labeled as provider discovery rather than direct playback, account-specific personalization, Watchlist/Favorites, and optional recurring Favorite release notifications.
