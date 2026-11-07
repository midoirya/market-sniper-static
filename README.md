# market-sniper-static

Compact, pre-converted copy of [ByMykel/CSGO-API](https://github.com/ByMykel/CSGO-API) data used by Market Sniper:

- `static-skins.json` - per skin: float range, rarity, StatTrak/Souvenir flags, paint index to phase.
- `static-stickers.json` - sticker id (equals CSFloat stickerId) to name, effect, rarity, tournament.

Rebuilt daily by `.github/workflows/update-static.yml` (also runnable by hand from the Actions tab). The files are small
(about 1.2 MB in total) so every CDN can serve them, unlike the 30 MB originals. No secrets live in this repo.
