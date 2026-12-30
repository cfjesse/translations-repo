import json
import sqlite3
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent
PACKS_DIR = REPO_DIR / "packs"
PACKS_DIR.mkdir(parents=True, exist_ok=True)
LOCAL_BIBLE_DB = REPO_DIR.parent / "mobile" / "composeApp" / "src" / "androidMain" / "assets" / "databases" / "mobile_bible_v1.db"
FULL_BIBLE_DB = REPO_DIR.parent / "db" / "bible_versions_selected.sqlite"

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS translations (
    id TEXT PRIMARY KEY,
    short_name TEXT NOT NULL,
    name TEXT NOT NULL,
    language_code TEXT NOT NULL DEFAULT 'en'
);
CREATE TABLE IF NOT EXISTS books (
    id TEXT PRIMARY KEY,
    book_order INTEGER NOT NULL,
    testament TEXT NOT NULL,
    name TEXT NOT NULL,
    short_name TEXT NOT NULL,
    chapter_count INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS verses (
    translation_id TEXT NOT NULL,
    book_id TEXT NOT NULL,
    chapter INTEGER NOT NULL,
    verse INTEGER NOT NULL,
    text TEXT NOT NULL,
    PRIMARY KEY (translation_id, book_id, chapter, verse)
);
CREATE VIRTUAL TABLE IF NOT EXISTS verses_fts USING fts5(
    translation_id,
    book_id,
    chapter UNINDEXED,
    verse UNINDEXED,
    text
);
"""

def export_local_english_packs(catalog_packs):
    if not FULL_BIBLE_DB.exists() or not LOCAL_BIBLE_DB.exists():
        print("Skipping local English export: source DB not found")
        return

    src = sqlite3.connect(str(FULL_BIBLE_DB))
    mb = sqlite3.connect(str(LOCAL_BIBLE_DB))
    canonical_books = mb.execute(
        "SELECT id, book_order, testament, name, short_name, chapter_count FROM books ORDER BY book_order"
    ).fetchall()
    mb.close()

    rows = src.execute("SELECT id, shortName, name FROM Translation ORDER BY id").fetchall()
    for tid, short_name, name in rows:
        out_path = PACKS_DIR / f"{tid}.db"
        if out_path.exists():
            out_path.unlink()
        dst = sqlite3.connect(str(out_path))
        dst.executescript(SCHEMA_SQL)
        dst.execute(
            "INSERT INTO translations (id, short_name, name, language_code) VALUES (?, ?, ?, 'en')",
            (tid, short_name or tid, name or tid)
        )
        dst.executemany("INSERT INTO books VALUES (?, ?, ?, ?, ?, ?)", canonical_books)
        v_rows = src.execute(
            "SELECT translationId, bookId, chapterNumber, number, text FROM ChapterVerse WHERE translationId = ?",
            (tid,)
        ).fetchall()
        if not v_rows:
            dst.close()
            out_path.unlink(missing_ok=True)
            continue
        dst.executemany("INSERT OR IGNORE INTO verses VALUES (?, ?, ?, ?, ?)", v_rows)
        dst.execute(
            "INSERT INTO verses_fts (translation_id, book_id, chapter, verse, text) "
            "SELECT translation_id, book_id, chapter, verse, text FROM verses"
        )
        dst.commit()
        dst.close()
        size_mb = round(out_path.stat().st_size / (1024 * 1024), 2)
        print(f"Exported local English pack: {tid} ({short_name}) -> {size_mb} MB ({len(v_rows)} verses)")
        catalog_packs.append({
            "id": tid,
            "shortName": short_name or tid,
            "name": name or tid,
            "languageCode": "en",
            "languageName": "English",
            "license": "Public Domain / Open License",
            "source": "github",
            "downloadUrl": f"https://raw.githubusercontent.com/cfjesse/digibible-translations/main/packs/{tid}.db",
            "sizeMb": size_mb
        })
    src.close()

def add_world_language_entries(catalog_packs):
    curated_remote = [
        ("spa_rvg", "RVG", "Reina-Valera Gómez (Español)", "es", "Spanish", "Public Domain"),
        ("fra_lsg", "LSG", "Louis Segond 1910 (Français)", "fr", "French", "Public Domain"),
        ("deu_luth1912", "LUT1912", "Luther 1912 (Deutsch)", "de", "German", "Public Domain"),
        ("hat_bka", "BKA", "Bib la an Kreyòl Ayisyen (Haitian Creole)", "ht", "Haitian Creole", "CC BY-SA 4.0"),
        ("ita_riveduta", "RIV1927", "Riveduta 1927 (Italiano)", "it", "Italian", "Public Domain"),
        ("por_blj", "BLJ", "Bíblia Livre (Português)", "pt", "Portuguese", "CC0 / Public Domain"),
        ("kor_kor", "KOR", "한국어 성경 (Korean)", "ko", "Korean", "Public Domain"),
        ("cmn_cuv", "CUV", "和合本 (Chinese Union Version)", "zh", "Chinese", "Public Domain"),
        ("jpn_jlb", "JPN", "日本語聖書 (Japanese)", "ja", "Japanese", "Open License"),
        ("hin_irv", "IRV", "हिन्दी बाइबिल (Hindi IRV)", "hi", "Hindi", "CC BY-SA 4.0"),
        ("rus_syn", "SYN", "Синодальный перевод (Russian)", "ru", "Russian", "Public Domain"),
        ("ara_svd", "SVD", "فانديك (Arabic Smith & Van Dyke)", "ar", "Arabic", "Public Domain"),
    ]
    existing_ids = {p["id"] for p in catalog_packs}
    for tid, short_name, name, lang_code, lang_name, lic in curated_remote:
        if tid in existing_ids:
            continue
        catalog_packs.append({
            "id": tid,
            "shortName": short_name,
            "name": name,
            "languageCode": lang_code,
            "languageName": lang_name,
            "license": lic,
            "source": "helloao",
            "helloAoId": tid,
            "sizeMb": 4.2
        })

def main():
    catalog_packs = []
    export_local_english_packs(catalog_packs)
    add_world_language_entries(catalog_packs)

    catalog = {
        "version": 1,
        "repository": "https://github.com/cfjesse/digibible-translations",
        "description": "DigiBible open-license SQLite translation packs (English, Spanish, French, German, Haitian Creole, Italian, Portuguese, Korean, Chinese, Japanese, Hindi, Russian, Arabic).",
        "packs": catalog_packs
    }
    (REPO_DIR / "catalog.json").write_text(json.dumps(catalog, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Wrote catalog.json with {len(catalog_packs)} translations.")

if __name__ == "__main__":
    main()
