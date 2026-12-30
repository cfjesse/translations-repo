# DigiBible Translations Catalog

Public open-license Bible translation registry for **DigiBible** (Phone, Tablet, Desktop, and PWA).

## How to Publish This Repo on GitHub
1. Create a **Public** repository at `https://github.com/new` named **`digibible-translations`** under `cfjesse`.
2. Push this folder:
   ```powershell
   cd c:\repos\bibleApp2\translations-repo
   git init
   git add -A
   git commit -m "Initial DigiBible translations catalog"
   git branch -M main
   git remote add origin https://github.com/cfjesse/digibible-translations.git
   git push -u origin main
   ```
3. DigiBible automatically reads `https://raw.githubusercontent.com/cfjesse/digibible-translations/main/catalog.json` alongside `https://bible.helloao.org/api/available_translations.json` — anyone can submit a Pull Request to add new Public Domain or Creative Commons translations!
