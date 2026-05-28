# Factorio Smart Translation & Injection Tool Suite

This repository contains a professional, automated localization tool suite tailored specifically for **Factorio 2.0+ (and the Space Age DLC)**. It handles CFG file parsing, protects game variables/tags, processes plural cases, performs Arabic text reshaping/BiDi reversal, manages a smart translation cache, and automates safe injection with rolling backups.

---

## 🛠️ Configuration & Setup

### 1. Configure Game Path in JSON
To link the tool suite to your Factorio game installation, open [file_mappings.json](file:///c:/dev/Factorio%20arabic_translation.po/file_mappings.json) in a text editor and update the `"game_data_path"` field to point to your absolute Factorio data directory:

```json
{
  "game_data_path": "C:\\Program Files (x86)\\Steam\\steamapps\\common\\Factorio\\data",
  "mappings": [ ... ]
}
```

---

### 2. Set Source & Target Languages
The tool suite uses standard ISO language codes to perform translations (e.g., `en` for English, `ar` for Arabic).

* **Folder Structure:** By default, the source files must be located inside the `/en` directory, and translated outputs are generated inside the `/ar` directory.
* **Changing Languages in Scripts:**
  * In [translate_factorio.py](file:///c:/dev/Factorio%20arabic_translation.po/translate_factorio.py), you can modify the default target language parameter (`to_lang='ar'`) in the `translate_text` function to any other language code (e.g., `es`, `fr`, `de`).
  * In [inject_translations.py](file:///c:/dev/Factorio%20arabic_translation.po/inject_translations.py), the copy logic filters files starting with the target directory (e.g., `ar/`). If you change languages, simply update the `ar/` string check in the loop to your target language code.

---

### 3. Quick Launch with `.bat` Files
To simplify execution on Windows and avoid using command lines, two quick-launch Windows Batch files (`.bat`) are provided in the root directory:

* **[1_translate.bat](file:///c:/dev/Factorio%20arabic_translation.po/1_translate.bat) (Run Translation Tool):**
  * Double-click to launch the translation menu.
  * Allows you to perform a dry-run test, translate specific files, or translate all 28 game files completely.
  * Uses a translation cache ([translation_cache.json](file:///c:/dev/Factorio%20arabic_translation.po/translation_cache.json)) to skip previously translated sentences, saving API requests and speeding up subsequent runs.
* **[2_inject.bat](file:///c:/dev/Factorio%20arabic_translation.po/2_inject.bat) (Run Injection & Rollback Tool):**
  * Double-click to inject your translations directly into your active Factorio game directory.
  * **Auto-Backup:** Automatically saves the original vanilla game files into the `backup/` folder before overwriting them.
  * **Auto-Enable:** Automatically finds your local Factorio `config.ini` in `%AppData%` and sets `locale=ar` to launch the game directly in Arabic!
  * **Rollback:** Choose option `2` in the injector menu to instantly restore all vanilla files and revert the language setting back to `auto`.
