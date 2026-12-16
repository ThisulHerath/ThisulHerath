## Private contribution authentication required

The scheduled refresh now sets REQUIRE_PRIVATE_CALENDAR=1. It requires the
PROFILE_TOKEN Actions repository secret and verifies the GraphQL viewer is
ThisulHerath. A missing token, different account, or API failure stops the
refresh before replacing the cached calendar. The repository GITHUB_TOKEN
is no longer used as a substitute for owner authentication. Local public
refreshes are still supported when the requirement is not enabled, and are
marked calendar_visibility=public-only; owner snapshots are marked
owner-authenticated. Token access and GitHub contribution visibility determine
which private counts GitHub returns; no counts are invented or inferred.

Configure the secret in repository Settings > Secrets and variables > Actions,
using an account token with access to the relevant private repositories. Then
run the profile telemetry workflow manually to refresh the artwork. Never paste
the token into chat or commit it to the repository.

# Profile contribution streak

The active hero, monitor and README use `snapshot_streaks(data)` and the same
GitHub contribution calendar as the tile graph, rather than commit search.
No commit-only count is substituted. Private counts appear only when GitHub
makes them available to the viewer used for data collection.

The workflow supports an optional repository Actions secret `PROFILE_TOKEN`
containing a personal token for the profile owner, with access to the relevant
private activity. Never put the token in source files or chat. It is used only
for the aggregate GraphQL contributionCalendar request; the existing repository
GITHUB_TOKEN continues to handle repository operations. Without PROFILE_TOKEN,
the workflow uses GITHUB_TOKEN's visibility; local unauthenticated builds use
the public profile calendar. Neither guarantees access to owner-only counts.
Only dates, totals and intensity levels are saved, never private repo names.
Query errors preserve the last snapshot instead of silently dropping to a
less complete source. The date and data source remain visible in generated data.

Older documentation below describes previous visual versions.

# Tactical Christmas typography and streaks

The opening banner and signals monitor show a separate **commit-only streak**.
The daily updater searches GitHub for `author:ThisulHerath is:public`, paginates
all results (splitting date ranges beyond the 1,000-result limit), deduplicates
SHAs and groups author timestamps into Asia/Colombo dates. The tracked window
is the 365 days ending at the snapshot. Current and best streaks share the
existing unfinished-day rule. Private activity is outside this public display.
GitHub commit search covers default branches; see [GitHub's commit search scope](https://docs.github.com/en/search-github/searching-on-github/searching-commits).
Incomplete searches fail before replacing the previous snapshot. The source,
daily commit counts, window, and timezone are saved under `commits` in
`assets/stats/public-snapshot.json`. Older offline caches keep their explicit
contribution label until refreshed. The public contribution calendar and its
separate streak remain available in the accessible text edition.

Active scenes use Black Ops One stencil headings, Rajdhani technical body text,
and Cinzel Christmas accents. Unmodified font sources and their OFL licenses are
in `assets/fonts`. Install `scripts/requirements-render.txt` before regenerating.
`bunker_typography.py` converts the final desktop/mobile text into vector outlines
so GitHub image rendering does not require font downloads. Accessible labels and
the README text edition retain the words.

Signals intelligence now includes current daily contribution streak and best
streak in the displayed public calendar. Both use exact daily counts, dated to
the snapshot in Asia/Colombo. A zero on the day still in progress preserves a
streak ending yesterday; gaps and older inactive days break it. This measures
GitHub contributions, which include activity beyond commits, and updates with
the existing daily workflow.

# North Pole Orbital Lab · Christmas 2026

## Active lower-floor redesign: distinct campaign locations

The approved opening remains unchanged. Seven lower scenes now use new original environment plates generated as one cohesive production atlas: overhead briefing table, cold intelligence lab, low-angle engineering bay, satellite terrain, large physical signals monitor, radio room and fireplace lounge. Camera angles, lighting and text placements differ by scene; the same left-text/right-room cutaway is no longer repeated.

`scripts/bunker_rooms.py` owns these scenes. `scripts/tf141_campaign.py` detects `assets/frozen-bunker/rooms/briefing.jpg`, preserves the existing hero generator, and composes only the lower floors with the new renderer. The scheduled updater uses that same entry point, reusing fixed JPEG scenery without image-generation calls. Existing professional facts, accessible text, links, countdown and public-data snapshot are retained.

Source and provenance: `assets/frozen-bunker/rooms/environment-atlas.png`, `atlas.json` and `ART-DIRECTION.txt`. Derivative JPEGs are exact grid-cell extractions with format compression; no people, game logos, downloaded screenshots or new operator artwork were added. Static cinematic human artwork is still pending separately. The generated room plates do not solve that missing-character requirement or claim to.

Review `.preview/distinct-rooms-desktop.png` and `.preview/distinct-rooms-mobile.png`; the previous layout is `.preview/unique-rooms-before/desktop.png`. Open `.preview/christmas.html` for the local embedded SVG preview. The first desktop and mobile hero file hashes were explicitly checked against the saved before-state.

## Active state: clean environment-only fallback

The latest correction removes all procedural human operator drawings, their independent head/arm/body rigs, and the exported `operator-art/*.svg` files. The helicopter, weak blast-door overlay, flat dish, and extra foreground cartoon animals have also been removed from the active campaign renderer. No realistic replacement characters have been claimed. The cinematic bunker artwork, uninterrupted architecture, professional facts, internship availability, links, real stats, contribution history and daily Asia/Colombo countdown remain.

`scripts/tf141_campaign.py` now generates environment-only scenes and contains no human illustration function. Daily updates use that same clean generator, so the removed figures cannot reappear. New operator art must be static raster scene-specific imagery; no human movement is required. Slots and the required mood, camera, lighting, dimensions and transparency are in `assets/frozen-bunker/STATIC-ART-SLOTS.json` and `design/cinematic-v2/manifest.json`. Prompts are in `design/cinematic-v2/prompts/`. The intake pipeline rejects missing, unreviewed or provenance-free artwork rather than falling back to vector people.

Review `.preview/environment-only-desktop.png` and `.preview/environment-only-mobile.png`, or open `.preview/christmas.html`. The older sections below document prior iterations and must not be read as descriptions of currently rendered operator graphics. The cinematic character overhaul remains pending suitable artwork; this release is the explicitly requested cleaner fallback.

## Current campaign: Task Force 141 — The Frozen Bunker

Rebuild the current campaign with `python scripts/tf141_campaign.py`. The daily updater recognizes `TASK FORCE 141` in the README and selects the campaign generator, preserving the operators during stats refreshes. Static environment artwork is reused; no image-generation API is called during daily updates. Identical scene files are not rewritten. Daily data changes are isolated to the visible telemetry and date-bearing scenes plus the existing text snapshot blocks.

Price, Ghost, Soap and Gaz are **original layered vector fan-art interpretations**, not game models or official assets. The built-in image generator was attempted for a transparent operator lineup but returned an output moderation block. No character image was generated, downloaded, or substituted without disclosure. The supplied brief expressly allowed layered vector alternatives, so the final operators use detailed path silhouettes, fabric weave, headgear, face/mask details, separate heads, arms, hands, torso, legs, boots and equipment. The existing environmental background remains the earlier original generated artwork. Character implementation and provenance are in `scripts/tf141_campaign.py` and `assets/frozen-bunker/OPERATORS.txt`.

**Visual limitations:** these are stylized 2D vector characters over cinematic raster scenery. Motion is restrained breathing, head turns, radio/headset arm movement, Ghost's reveal and visible breath, not photorealistic motion capture or full walking cycles. The helicopter, blast doors, night-vision screen, route signals, fireplace and steam are timed image animations. The elevator has a 64-second loop; separate SVGs may start slightly apart and are never synchronized to scrolling. Essential name, skills, location and internship availability stay visible throughout. The campaign is identified as a fan-inspired personal portfolio, not an official Call of Duty or Activision project.

The eight connected scenes are insertion, classified identity, intelligence operations, weapons of intelligence (a tools metaphor), the road ahead, signals intelligence, extraction and Christmas ceasefire. Professional descriptions and live data remain selectable in the text edition. A recurring internship preference is now explicit, as requested. Dates and real counts continue to come from the existing updater. Road checkpoints distinguish prior projects/foundations from current exploration and future learning goals.

Review `.preview/tf141-after-desktop.png` and `.preview/tf141-after-mobile.png`, compared with `.preview/tf141-before/desktop.png`. `assets/frozen-bunker/stills/` contains static alternatives. The webpage preview's controls change the surrounding page; the bunker retains intentional environment-specific lighting in both GitHub appearance modes. Published-profile rendering is still pending approval; embedded-image Chromium checks are local compatibility evidence.

## Current edition: The Frozen Bunker

The README now travels through a continuous mountain bunker, using six modular SVGs in `assets/frozen-bunker/`. Each has an independent readable mobile edition. Adjacent floors share shaft, cable and structural coordinates. `scripts/frozen_bunker.py` owns the room layout, data typography and animations; the generated supporting architecture and exact prompt are recorded in `assets/frozen-bunker/ARTWORK.txt`. The original PNG and compressed runtime JPEG are stored locally. Each SVG embeds that JPEG, so GitHub need not resolve external image references inside the SVG.

Rebuild with `python scripts/frozen_bunker.py`, then `python scripts/preview_profile.py`. Open `.preview/christmas.html`. The existing daily updater regenerates all bunker floors after refreshing real data and the Colombo countdown. No additional secret or image-generation call is used by the daily workflow. Older orbital and tactical assets remain archived.

The lift and doors use native SVG SMIL timing. Environmental signals, lights, searchlights, steam, snow, footprints, fox and ornaments use self-contained CSS animation. Different images may start a few milliseconds apart depending on download and browser scheduling; the shaft geometry remains aligned. Reduced-motion mode hides the moving lift, searchlights, steam and snow and pauses CSS effects. PNG static floor editions in `assets/frozen-bunker/stills/` are the most portable fallback. GitHub and third-party viewers can pause or cache SVG animations; local embedded-image tests are not a published-profile test.

The illustrated floor images are not clickable internally in GitHub. Working repository and contact destinations are below the connected world, and the expandable Markdown edition keeps the full biography, project descriptions, technologies and live-data definitions selectable. The preview shows a continuous seam-free stack; GitHub can introduce a small baseline gap around inline images. No custom page CSS is assumed by the README.

Before/after review images: `.preview/frozen-before/desktop.png`, `.preview/frozen-after-desktop.png`, `.preview/frozen-after-mobile.png`. Nothing in the authoring scripts commits or pushes changes.

## Current compact edition: Winter Ops

The current README uses the **Winter Ops** tactical Christmas redesign. This is original Call of Duty-inspired graphic design, without game logos or extracted game assets. Its palette, condensed typography, radar, animated signals, gift crates and snow are defined in `scripts/winter_ops.py`. Rebuild it using `python scripts/winter_ops.py`; `update_seasonal.py` also rebuilds it after collecting daily data. The prior North Pole assets remain available.

The dossier is one continuous SVG background, with a separate mobile portrait layout. GitHub still controls the surrounding page colour. Working project and contact links sit below the image because links inside an SVG displayed as an image are not interactive. Full selectable text remains in an expandable section. Both light and dark GitHub pages show the same intentional tactical night-vision palette.

The desktop preview measured approximately 2,519 pixels against the previous 7,093 pixels, about 65% less scrolling at the same viewport. Review it at `.preview/christmas.html` before approving a commit. PNG review copies are in `.preview/winter-ops-desktop.png` and `.preview/winter-ops-mobile.png`.

This is a GitHub profile README, built from local SVG illustrations and ordinary Markdown. The README contains no client-side scripts. The JavaScript in the optional local preview only controls the preview's appearance.

## What changed

The orbital identity now lives in a winter research world: a polar observatory, a terminal laboratory, three different project environments, an equipment laboratory, a mountain expedition and a lantern-lit mailbox. PIP, NOVA, BYTE, ORBIT and RUDY share one pixel-inspired character system. Profile information, technologies, project links and contact destinations were retained. Project illustrations are conceptual artwork, not product screenshots or performance claims.

The existing orbital generator, telemetry script, assets and daily contribution snake remain available. The prior README is archived in [profile-orbital.md](profile-orbital.md).

## Files

- `scripts/north_pole.py`: palette, original characters, shared animation rules and seasonal scenes.
- `scripts/generate_assets.py`: selects the Christmas or original orbital artwork generator.
- `scripts/update_seasonal.py`: real public data, seasonal stats, contribution gifts and the Colombo countdown.
- `scripts/render_assets.py`: browser-rendered PNG stills and GIF alternatives.
- `scripts/preview_profile.py`: local README preview with day/night buttons.
- `scripts/validate_profile.py`: reference, syntax, data and countdown checks.
- `scripts/requirements-preview.txt`: optional rendering dependencies; generation and daily updates use only Python's standard library.
- `assets/christmas/`: animated scenes and their light variants, plus hero GIFs.
- `assets/projects/`: separate AI laboratory, digital library and community village scenes.
- `assets/characters/`: individual mascot SVGs and crew GIFs.
- `assets/stats/`: real public data snapshot, stats and contribution calendar images.
- `assets/static/`: PNG editions of all seasonal SVGs, taken at render time.
- `.github/workflows/profile-telemetry.yml`: extended existing daily updater; `snake.yml` remains unchanged.

## Preview and rebuild

From the repository root:

```powershell
python scripts/generate_assets.py
python scripts/update_seasonal.py --offline
python -m pip install -r scripts/requirements-preview.txt
python scripts/preview_profile.py
Start-Process .preview/christmas.html
```

Choose Daytime or Nighttime. Append `?theme=day` or `?theme=night` to the preview URL to choose the initial appearance. GitHub itself selects images through `picture` and the viewer's light/dark preference, not clock time.

To fetch a fresh public snapshot, run `python scripts/update_seasonal.py` without `--offline`. Fetching completes before the cached snapshot is replaced; a failure does not create invented or empty numbers. The calendar comes from GitHub's public profile calendar HTML; if its markup changes, the parser fails explicitly so it can be repaired.

Generate still images and optimized animation alternatives:

```powershell
python scripts/render_assets.py
```

The renderer uses installed Chrome on Windows. Elsewhere install Chromium with `python -m playwright install chromium`. `--stills-only` skips GIF generation. Static PNGs and GIFs are render-time snapshots; daily activity and countdown are maintained in SVG, not in those archived PNGs. Re-render after visual changes.

Validate with `python scripts/validate_profile.py` (requires PyYAML, `python -m pip install PyYAML`).

## Automatic updates

After you approve and publish the files, enable Actions in the profile repository and allow **Read and write permissions** under Settings → Actions → General → Workflow permissions. The existing `Refresh North Pole mission control` workflow uses the built-in `GITHUB_TOKEN`; no personal token is required. Run it once from Actions → Run workflow. The current work has not been committed, pushed or dispatched.

The workflow is scheduled at **18:37 UTC / 00:07 Asia/Colombo** each day. [GitHub schedules can be delayed](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule). The countdown uses the Colombo date at generation time, displays the snapshot date, says Merry Christmas on December 25, and targets the following Christmas after December 25. It is a daily snapshot, not a live client timer. Marked blocks in the README also receive a selectable countdown and activity summary; the updater preserves content outside those blocks.

Public repositories and followers come from the GitHub users API. Stars sum original public repositories, excluding forks. Language bars count original public repositories with detected primary languages; they do not represent code percentages. Each contribution gift retains the real calendar date, count and GitHub intensity in its SVG title. The count covers the displayed date range, not a fabricated streak or score. Private activity is only represented to the extent it is aggregated on the publicly visible calendar.

The original snake continues to regenerate on its own existing daily workflow and output branch. No third-party statistics image service is used. The [users REST API](https://docs.github.com/en/rest/users/users#get-a-user) and publicly displayed calendar are the sources of truth.

## Animation compatibility

SVG animation was checked in Chromium both as a document and through README-style image embedding. Self-contained CSS animates layered snow, aurora, stars, Christmas lights, mascot idle actions, a satellite and an occasional 32-second sleigh pass. There are no SVG scripts, external fonts, embedded remote images or foreign objects. Reduced-motion preferences pause decorative animation; snow and the sleigh are hidden.

GitHub's read-only Markdown API was also used to check that it preserves `picture` and light/dark media markup. This is not an end-to-end published-profile animation test: the redesign has not been published. GitHub caching, browser settings and third-party Markdown viewers may freeze SVG motion. Every scene has a readable first frame and the full professional content is repeated as selectable Markdown. The README links to local hero GIFs and includes a crew GIF alternative; PNG stills cover the entire theme. GIFs cannot respond to reduced-motion settings by themselves, so motion-sensitive visitors should use the PNG editions. GIF sampling is 3 frames per second to keep repository downloads small; it is less fluid than the SVG edition. The final second blends back to frame zero to soften the GIF loop seam; independent SVG animations loop at their own staggered periods.

## Change or disable the season

Edit palette, scenery or characters in `scripts/north_pole.py`, then regenerate scenes, stats and PNG/GIF editions. The original generator in `scripts/build_profile.py` is independent, so another seasonal library can replace North Pole scenes without rewriting data collection.

To return to the previous profile, copy `docs/profile-orbital.md` to `README.md` and change its `../assets/` paths back to `./assets/`. Run `python scripts/generate_assets.py --theme orbital` to rebuild the previous assets. Remove the `python scripts/update_seasonal.py` line and seasonal `git add` line from the daily telemetry workflow to disable seasonal updates; keep `update_telemetry.py` and the snake workflow. Archive seasonal assets rather than deleting unrelated files. To return to Christmas, restore the Christmas README from the reviewed revision and run the Christmas generator again.

## Verification limits

Desktop and mobile appearance previews, both colour schemes, XML/Python/workflow syntax, local destinations, countdown year/date boundaries and exact contribution tile values are checked. External destinations inherited from the original README are preserved and checked for HTTP reachability where possible. The project repositories, portfolio, Kaggle and Instagram returned HTTP 200; LinkedIn returned its anti-automation response (999), so its inherited link was preserved but could not be verified automatically. GitHub Actions cannot be run end to end until this revision is published with your approval.
