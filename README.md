# Jury Token Observatory

## О проекте / токене

JURY is the voting token of the Telemarket oracle DAO. Holders resolve disputed oracle outcomes on Telemarket prediction markets by voting with their tokens. JURY may also be used in future projects.

Самоописание из метаданных токена; заявления проекта не проверены независимо.

Источники (проверены 2026-11-26):

- <https://tonapi.io/v2/jettons/-1:bf7e01ea11ccc2b302e99c112822f832aee254be7fd00ede5046379c63cc3796>
- <https://telemarket.org/oracle/dao>

Generated from https://github.com/Freebielife/TON-Observatory-Template.

Run python3 -m scripts.refresh_observatory; python3 build.py; python3 verify.py.
Publish index.html in TON Sites only after independent on-chain verification.
The embedded snapshot contains observed on-chain sections; unavailable sections are explicitly listed in data/snapshot.json errors.
Only native TON swap pairs supported. Locks, staking and custom project NFT badges are configured through project.json and verified against TonAPI.
Configure your GitHub workflow scheduler before launch.

Foundation version: 1.3.0. Holders show 10, expandable to top 20.
`project.json` is the per-project specification. Contract/pool/precision changes require regenerating from the factory; do not reuse another token's snapshot.
Run `python3 build.py` for an atomic bundle and `build/report.json` size report.
No external fonts, scripts or images are needed to render the saved page. Fresh data checks and manual wallet lookups require network access.
Cloudflare dispatch registration and GitHub repository access remain separate deployment steps. No credentials go into HTML.

## JURY: verified scope (2026-12-02)

Exact raw master: `-1:bf7e01ea11ccc2b302e99c112822f832aee254be7fd00ede5046379c63cc3796`. Friendly address retains workchain -1. Decimals: 9, verified with TonAPI. The user-provided attachment is used for both hero and section artwork by explicit instruction.

Seven native GRAM (formerly TON) pairs are configured after verifying successful swaps involving the exact master via TonAPI: six DeDust pairs and one STON.fi pair. The primary pair is `EQBSjZLmojVcR7c8rMmvWNkhju4gWD-Klt0QnsUUIZMcaezW`, selected by the largest observed USD liquidity. The DEX Screener exact-token endpoint supplies pool discovery and indexed liquidity, including non-native pairs; only configured native pairs enter the transaction feed and seller rankings. The market-cap chart uses the primary pair's observed swaps, not the indexed market cap. Sources: `project.json` pool evidence, <https://api.dexscreener.com/token-pairs/v1/ton/Ef-_fgHqEczCswLpnBEoIvgyruJUvn_QDt5QRjecY8w3lr2i>, <https://t.me/telemarket>. No prices, sellers or transactions are fabricated.

Existing validate.yml is retained. update.yml supports the existing external workflow_dispatch mechanism. The live Cloudflare scheduler registry is not modified, and its JURY registration cannot be independently verified here. Publication in main is distinct from uploading to TON Storage.

## Обновление интерфейса JURY, 3 декабря 2026

Сборка самостоятельного HTML получает метку в подвале. Она зависит от исходников страницы, графики и встроенного снимка. На баннере находятся канал Telemarket и покупка JURY в Kito Trade. Вторая кнопка покупки рядом с адресом контракта использует тот же Telegram-переход.

Раз в сутки сборщик сопоставляет обе стороны пары с мастер-контрактом JURY. Он читает пары DEX Screener, каталог Moon.cx (CPMM и CLMM) и GraphQL-каталог TONCO. Индекс DEX Screener может быть неполным. У пропавших из индекса пар сохраняется последняя запись с датой проверки. Нулевую оценку в долларах без подтверждения резервов сборщик не считает пустым пулом. Суточная проверка стейкинга использует JVault и TON Raffles. Блокировки TON Raffles учитываются по контракту самого JURY.

Источники форматов данных — [Moon.cx SDK](https://www.npmjs.com/package/@moon-cx/sdk), [TONCO](https://docs.tonco.io/en/technical-reference/indexer.html), [DEX Screener](https://docs.dexscreener.com/api/reference), [JVault SDK](https://github.com/JVault-app/jvault-sdk) и [TON Raffles](https://tonraffles.app). Флаг DYOR — №095 из набора «Флаги». Для JURY сохранена предоставленная владельцем иллюстрация. Иконки Old Icons и анимированные флаги встроены в HTML.
