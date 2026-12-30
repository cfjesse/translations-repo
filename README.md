# DigiBible Translations Repository

## Why This Repository Exists
**DigiBible** (Android, iOS/iPadOS, Windows, macOS, Linux, and PWA) is designed to be **fast, compact, and 100% offline-first**. Instead of bloating the base app with hundreds of megabytes of translations that every user may not need, this repository serves as DigiBible's **open, lightweight translation pack registry**:

- **Compact Base App**: Keeps DigiBible small and fast to install on phones, tablets, laptops, and browsers.
- **100% Offline After Download**: Every pack is a self-contained SQLite database (`.db`) with a pre-built **FTS5 full-text search index**, so once downloaded you never need an internet connection to read, search, cross-reference, or study.
- **Community-Extensible**: Anyone can contribute new Public Domain or Creative Commons Bible translations via a Pull Request to `catalog.json` — all DigiBible apps see new packs automatically without requiring an app store update.
- **Legal & Open-License Compliance**: Only Public Domain, CC0, CC BY, and CC BY-SA translations are hosted here with clear attribution.

---

## Available Translations (19 Packs)

### Pre-Built Offline SQLite + FTS5 Packs (`packs/*.db`)
| ID | Short | Translation | Language | License | Size |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `BSB` | BSB | Berean Standard Bible | English | CC0 1.0 Public Domain | 14.6 MB |
| `eng_asv` | ASV | American Standard Version (1901) | English | Public Domain | 15.8 MB |
| `eng_dby` | DBY | Darby Translation | English | Public Domain | 15.5 MB |
| `eng_gnv` | GNV | Geneva Bible 1599 | English | Public Domain | 15.7 MB |
| `eng_kjv` | KJV | King James (Authorized) Version | English | Public Domain | 15.8 MB |
| `eng_wbs` | NWB | Noah Webster Bible | English | Public Domain | 15.7 MB |
| `eng_web` | WEB | World English Bible Classic | English | Public Domain | 17.6 MB |

### World Language Catalog (On-Demand via HelloAO Open Bible Library)
| ID | Short | Translation | Language | License |
| :--- | :--- | :--- | :--- | :--- |
| `spa_rvg` | RVG | Reina-Valera Gómez (Español) | Spanish | Public Domain |
| `fra_lsg` | LSG | Louis Segond 1910 (Français) | French | Public Domain |
| `deu_luth1912` | LUT1912 | Luther 1912 (Deutsch) | German | Public Domain |
| `hat_bka` | BKA | Bib la an Kreyòl Ayisyen | Haitian Creole | CC BY-SA 4.0 |
| `ita_riveduta` | RIV1927 | Riveduta 1927 (Italiano) | Italian | Public Domain |
| `por_blj` | BLJ | Bíblia Livre (Português) | Portuguese | CC0 / Public Domain |
| `kor_kor` | KOR | 한국어 성경 | Korean | Public Domain |
| `cmn_cuv` | CUV | 和合本 (Chinese Union Version) | Chinese | Public Domain |
| `jpn_jlb` | JPN | 日本語聖書 | Japanese | Open License |
| `hin_irv` | IRV | हिन्दी बाइबिल (Hindi IRV) | Hindi | CC BY-SA 4.0 |
| `rus_syn` | SYN | Синодальный перевод | Russian | Public Domain |
| `ara_svd` | SVD | فانديك (Smith & Van Dyke) | Arabic | Public Domain |

---

## How DigiBible Uses This Repo
DigiBible fetches the live catalog from:
```
https://raw.githubusercontent.com/cfjesse/translations-repo/main/catalog.json
```
and downloads individual SQLite packs from `packs/<id>.db` directly to local device storage.

## Contributing a Translation
1. Ensure the translation is **Public Domain** or **Creative Commons** (CC0 / CC BY / CC BY-SA).
2. Build a SQLite pack matching the schema in `build_packs.py` and place it in `packs/<id>.db`.
3. Add an entry to `catalog.json` with license details and open a Pull Request.
