import os
import sys
import re
import json
import time
import urllib.request
import urllib.parse
import arabic_reshaper
from bidi.algorithm import get_display

# Initialize Arabic Reshaper (Factorio-compatible TrueType font shaping)
reshaper = arabic_reshaper.ArabicReshaper(
    arabic_reshaper.config_for_true_type_font(
        "C:\\Windows\\Fonts\\arial.ttf",
        arabic_reshaper.ENABLE_ALL_LIGATURES
    )
)

# Global cache for translations
cache = {}
cache_file = "translation_cache.json"

def load_cache():
    global cache
    if os.path.exists(cache_file):
        try:
            with open(cache_file, "r", encoding="utf-8") as f:
                cache = json.load(f)
            print(f"[CACHE] Loaded {len(cache)} translations from cache.")
        except Exception as e:
            print(f"[CACHE WARN] Could not load cache: {e}. Starting fresh.")
    else:
        print("[CACHE] No cache file found. Starting fresh.")

def save_cache():
    temp_path = cache_file + ".tmp"
    try:
        with open(temp_path, "w", encoding="utf-8") as f:
            json.dump(cache, f, ensure_ascii=False, indent=4)
        if os.path.exists(temp_path):
            os.replace(temp_path, cache_file)
    except Exception as e:
        print(f"[CACHE ERROR] Failed to save cache: {e}")

def contains_arabic(text):
    return bool(re.search(r'[\u0600-\u06FF]', text))

def translate_text(text, from_lang='en', to_lang='ar'):
    stripped = text.strip()
    if not stripped:
        return text
    
    # Check cache first
    if stripped in cache:
        return cache[stripped]
    
    # If the text has no alphabetical characters, don't translate
    if not re.search(r'[a-zA-Z]', stripped):
        cache[stripped] = stripped
        return stripped

    url = "https://translate.googleapis.com/translate_a/single?client=gtx&sl=" + from_lang + "&tl=" + to_lang + "&dt=t&q=" + urllib.parse.quote(stripped)
    
    max_retries = 3
    sleep_time = 2.0
    for attempt in range(1, max_retries + 1):
        try:
            req = urllib.request.Request(
                url, 
                headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
            )
            with urllib.request.urlopen(req, timeout=10) as response:
                data = json.loads(response.read().decode('utf-8'))
                translated = "".join([segment[0] for segment in data[0] if segment[0]])
                
                # Save to cache
                cache[stripped] = translated
                return translated
        except Exception as e:
            print(f"\n[WARN] Translation attempt {attempt}/{max_retries} failed: {e}")
            if attempt < max_retries:
                time.sleep(sleep_time)
                sleep_time *= 2
            else:
                return None

def translate_and_reshape_plural(plural_block):
    plural_pattern = re.compile(r'__plural_for_parameter__(\d+)__\{([^\}]+)\}__')
    match = plural_pattern.match(plural_block)
    if not match:
        return plural_block
    
    param_id = match.group(1)
    choices_str = match.group(2)
    
    choices = choices_str.split('|')
    processed_choices = []
    for choice in choices:
        if '=' in choice:
            key, val = choice.split('=', 1)
            # Translate choice value
            trans_val = translate_text(val)
            if not trans_val:
                trans_val = val
            
            # Reshape and reverse the translated choice value for LTR display
            reshaped_val = reshaper.reshape(trans_val)
            bidi_val = get_display(reshaped_val)
            processed_choices.append(f"{key}={bidi_val}")
        else:
            processed_choices.append(choice)
            
    joined_choices = "|".join(processed_choices)
    return f"__plural_for_parameter__{param_id}__{{{joined_choices}}}__"

def process_value(value):
    if not value or not value.strip():
        return value
        
    # If the value already contains Arabic, it's already translated
    if contains_arabic(value):
        return value

    # Factorio tag regex patterns:
    # 1. Plural formatting: __plural_for_parameter__1__{1=year|rest=years}__
    # 2. Basic parameters: __1__, __2__
    # 3. Control keys: __CONTROL__confirm-message__
    # 4. Rich text formatting tags: [entity=pipe], [img=quality_info]
    # 5. Literal newline tags: \n
    tag_regex = re.compile(
        r'(__plural_for_parameter__\d+__\{[^\}]+\}__|__\d+__|__CONTROL__[a-zA-Z0-9_-]+__|\[[a-zA-Z0-9_-]+=[^\]]+\]|\\n)'
    )
    
    # Tokenize the sentence by splitting on tags
    parts = tag_regex.split(value)
    
    original_tags = {}
    placeholders_parts = []
    
    # Replace tags with safe placeholders for translation
    placeholder_count = 0
    for part in parts:
        if tag_regex.match(part):
            placeholder = f"XYZT_{placeholder_count}"
            
            # Pre-translate and reshape plurals
            if part.startswith("__plural_for_parameter__"):
                processed_tag = translate_and_reshape_plural(part)
            else:
                processed_tag = part
                
            original_tags[placeholder_count] = processed_tag
            placeholders_parts.append(placeholder)
            placeholder_count += 1
        else:
            placeholders_parts.append(part)
            
    # Reassemble the string with placeholders to translate as a whole
    text_to_translate = "".join(placeholders_parts)
    
    # Translate the sentence
    translated_text = translate_text(text_to_translate)
    if not translated_text:
        print(f"\n[ERROR] Failed to translate: '{text_to_translate[:40]}...'")
        return value # Fallback
        
    # Standardize translation output placeholder spaces (sometimes engines add spaces)
    # E.g., XYZT _ 0 or xyzt_0 or XYZT_ 0 -> XYZT_0
    translated_text = re.sub(r'[xX][yY][zZ][tT]\s*_\s*(\d+)', r'XYZT_\1', translated_text)
    
    # Split the translated text by placeholders again
    split_regex = re.compile(r'(XYZT_\d+)')
    trans_parts = split_regex.split(translated_text)
    
    # Reconstruct the sentence with original tags, shaping and reversing Arabic parts
    final_parts = []
    for part in trans_parts:
        if part.startswith("XYZT_"):
            try:
                tag_idx = int(part.split("_")[1])
                original_tag = original_tags[tag_idx]
                final_parts.append(original_tag)
            except Exception:
                final_parts.append(part)
        else:
            if contains_arabic(part):
                # Shape and reverse Arabic text character-by-character for LTR renderer
                reshaped_part = reshaper.reshape(part)
                bidi_part = get_display(reshaped_part)
                final_parts.append(bidi_part)
            else:
                final_parts.append(part)
                
    # Reverse the order of the parts list so LTR drawing is read RTL properly
    final_parts.reverse()
    
    return "".join(final_parts)

def parse_and_translate_cfg(src_path, dest_path, dry_run=False, limit=10):
    print(f"\n[PROCESSING] File: {src_path} -> {dest_path}")
    
    # Create destination directories if they don't exist
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    
    translated_lines = []
    
    try:
        with open(src_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except Exception as e:
        print(f"[ERROR] Could not read file {src_path}: {e}")
        return
        
    total_lines = len(lines)
    translated_count = 0
    current_section = ""
    
    for idx, line in enumerate(lines, 1):
        stripped = line.strip()
        
        # 1. Preserve empty lines, comments, and section headers
        if not stripped or stripped.startswith(";") or stripped.startswith("#"):
            translated_lines.append(line)
            continue
            
        if stripped.startswith("[") and stripped.endswith("]"):
            current_section = stripped
            translated_lines.append(line)
            continue
            
        # 2. Parse key=value
        if "=" in stripped:
            key, val = stripped.split("=", 1)
            
            # Skip translation for keyboard/mouse keys to keep them in English
            if current_section == "[control-keys]":
                translated_lines.append(f"{key}={val}\n")
                continue
            
            # Apply limit if dry run is active
            if dry_run and translated_count >= limit:
                # Fill remaining keys with their English original for dry run completeness
                translated_lines.append(f"{key}={val}\n")
                continue
                
            print(f"\rTranslating key {translated_count + 1} ({idx}/{total_lines})...", end="", flush=True)
            
            # Translate and reshape value
            translated_val = process_value(val)
            translated_lines.append(f"{key}={translated_val}\n")
            translated_count += 1
            
            # Save cache periodically to prevent loss of data
            if translated_count % 10 == 0:
                save_cache()
        else:
            translated_lines.append(line)
            
    print(f"\n[DONE] Translated {translated_count} keys in {src_path}")
    
    # Save the cache and write translated lines atomically
    save_cache()
    
    temp_dest = dest_path + ".tmp"
    try:
        with open(temp_dest, "w", encoding="utf-8") as f:
            f.writelines(translated_lines)
        if os.path.exists(temp_dest):
            os.replace(temp_dest, dest_path)
        print(f"[SUCCESS] Saved translation to {dest_path}")
    except Exception as e:
        print(f"[ERROR] Failed to save {dest_path}: {e}")

def main():
    if sys.platform.startswith('win'):
        import codecs
        try:
            sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'replace')
            sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'replace')
        except AttributeError:
            pass

    print("=" * 60)
    print("Factorio Smart Translation Tool (Space Age Edition)")
    print("=" * 60)
    
    load_cache()
    
    workspace_en = "en"
    workspace_ar = "ar"
    
    if not os.path.exists(workspace_en):
        print(f"[ERROR] English source folder '{workspace_en}' not found. Run this from project root.")
        return
        
    print("\nSelect translation mode:")
    print("1. Dry-Run Quality (Test translation on first 10 keys of quality.cfg)")
    print("2. Translate ALL files completely (Full translation of all 28 files)")
    print("3. Translate a specific file")
    print("4. Exit")
    
    try:
        choice = input("\nEnter your choice (1-4): ").strip()
    except KeyboardInterrupt:
        print("\nExiting.")
        return
        
    # Get all .cfg files recursively from 'en'
    all_files = []
    for root, dirs, files in os.walk(workspace_en):
        for file in files:
            if file.endswith(".cfg"):
                rel_path = os.path.relpath(os.path.join(root, file), workspace_en)
                all_files.append(rel_path)
                
    if choice == '1':
        # Dry Run on quality.cfg
        target_file = "quality.cfg"
        if target_file in all_files:
            src = os.path.join(workspace_en, target_file)
            dest = os.path.join(workspace_ar, target_file)
            parse_and_translate_cfg(src, dest, dry_run=True, limit=10)
        else:
            print("[ERROR] quality.cfg not found in workspace!")
            
    elif choice == '2':
        # Translate ALL files
        print(f"\n[START] Translating {len(all_files)} files...")
        for file in all_files:
            src = os.path.join(workspace_en, file)
            dest = os.path.join(workspace_ar, file)
            parse_and_translate_cfg(src, dest, dry_run=False)
        print("\n[COMPLETE] All files translated successfully!")
        
    elif choice == '3':
        # Translate specific file
        print("\nAvailable files:")
        for idx, file in enumerate(all_files, 1):
            print(f"{idx}. {file}")
            
        try:
            file_idx = int(input("\nEnter the file number to translate: ").strip()) - 1
            if 0 <= file_idx < len(all_files):
                selected_file = all_files[file_idx]
                src = os.path.join(workspace_en, selected_file)
                dest = os.path.join(workspace_ar, selected_file)
                parse_and_translate_cfg(src, dest, dry_run=False)
            else:
                print("[ERROR] Invalid choice!")
        except Exception as e:
            print(f"[ERROR] Invalid input: {e}")
            
    else:
        print("Exiting.")

if __name__ == "__main__":
    main()
