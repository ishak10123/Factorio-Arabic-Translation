import os
import sys
import shutil
import json

def load_mappings(mappings_path="file_mappings.json"):
    if not os.path.exists(mappings_path):
        print(f"[ERROR] Mappings file '{mappings_path}' not found!")
        return None
    try:
        with open(mappings_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"[ERROR] Failed to read mappings JSON: {e}")
        return None

def enable_arabic_in_config():
    appdata = os.environ.get("APPDATA")
    if not appdata:
        return
    config_path = os.path.join(appdata, "Factorio", "config", "config.ini")
    if os.path.exists(config_path):
        try:
            with open(config_path, "r", encoding="utf-8") as f:
                lines = f.readlines()
            
            updated_lines = []
            found_general = False
            found_locale = False
            
            for line in lines:
                stripped = line.strip()
                if stripped == "[general]":
                    found_general = True
                    updated_lines.append(line)
                    continue
                
                if found_general and not found_locale:
                    if stripped.startswith("locale=") or stripped.startswith("; locale="):
                        updated_lines.append("locale=ar\n")
                        found_locale = True
                        continue
                    if stripped.startswith("["):
                        updated_lines.append("locale=ar\n\n")
                        found_locale = True
                
                updated_lines.append(line)
                
            temp_config = config_path + ".tmp"
            with open(temp_config, "w", encoding="utf-8") as f:
                f.writelines(updated_lines)
            os.replace(temp_config, config_path)
            print(f"[CONFIG] Automatically enabled Arabic language in: {config_path}")
        except Exception as e:
            print(f"[WARN] Failed to automatically update config.ini: {e}")

def restore_arabic_in_config():
    appdata = os.environ.get("APPDATA")
    if not appdata:
        return
    config_path = os.path.join(appdata, "Factorio", "config", "config.ini")
    if os.path.exists(config_path):
        try:
            with open(config_path, "r", encoding="utf-8") as f:
                lines = f.readlines()
            
            updated_lines = []
            found_general = False
            
            for line in lines:
                stripped = line.strip()
                if stripped == "[general]":
                    found_general = True
                    updated_lines.append(line)
                    continue
                
                if found_general:
                    if stripped == "locale=ar":
                        updated_lines.append("locale=auto\n")
                        found_general = False
                        continue
                
                updated_lines.append(line)
                
            temp_config = config_path + ".tmp"
            with open(temp_config, "w", encoding="utf-8") as f:
                f.writelines(updated_lines)
            os.replace(temp_config, config_path)
            print(f"[CONFIG] Reverted language setting back to 'auto' in: {config_path}")
        except Exception as e:
            print(f"[WARN] Failed to revert config.ini: {e}")

def detect_factorio_path(current_json_path, mappings_path="file_mappings.json"):
    # 1. Check if the current JSON path is valid
    if current_json_path and os.path.exists(current_json_path):
        return current_json_path

    # 2. Try Windows Registry for Steam App ID 427520 (Factorio)
    if sys.platform.startswith('win'):
        import winreg
        try:
            for hkey in [winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER]:
                for subkey in [
                    r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\Steam App 427520",
                    r"SOFTWARE\Wow6432Node\Microsoft\Windows\CurrentVersion\Uninstall\Steam App 427520"
                ]:
                    try:
                        key = winreg.OpenKey(hkey, subkey)
                        install_dir, _ = winreg.QueryValueEx(key, "InstallLocation")
                        winreg.CloseKey(key)
                        if install_dir:
                            data_path = os.path.join(install_dir, "data")
                            if os.path.exists(data_path):
                                return data_path
                    except WindowsError:
                        pass
        except Exception:
            pass

        # 3. Try to locate Steam directory registry and check steamapps
        try:
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam")
            steam_path, _ = winreg.QueryValueEx(key, "SteamPath")
            winreg.CloseKey(key)
            if steam_path:
                steam_path = steam_path.replace("/", "\\")
                steam_data_path = os.path.join(steam_path, "steamapps", "common", "Factorio", "data")
                if os.path.exists(steam_data_path):
                    return steam_data_path
        except WindowsError:
            pass

    # 4. Check common installation drives
    drives = ["C", "D", "E", "F", "G"]
    common_subs = [
        r"Program Files (x86)\Steam\steamapps\common\Factorio\data",
        r"Program Files\Steam\steamapps\common\Factorio\data",
        r"SteamLibrary\steamapps\common\Factorio\data",
        r"Steam\steamapps\common\Factorio\data"
    ]
    for drive in drives:
        for sub in common_subs:
            test_path = f"{drive}:\\{sub}"
            if os.path.exists(test_path):
                return test_path

    return None

def update_json_path(new_path, mappings_path="file_mappings.json"):
    if os.path.exists(mappings_path):
        try:
            with open(mappings_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            data["game_data_path"] = new_path
            with open(mappings_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print(f"[JSON] Updated game path in 'file_mappings.json' to: {new_path}")
        except Exception as e:
            print(f"[WARN] Failed to save path in JSON: {e}")

def main():
    if sys.platform.startswith('win'):
        import codecs
        try:
            sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'replace')
            sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'replace')
        except AttributeError:
            pass

    print("=" * 60)
    print("Factorio Translation Injector & Backupper")
    print("=" * 60)

    data = load_mappings()
    if not data:
        return

    json_path = data.get("game_data_path", "")
    mappings = data.get("mappings", [])

    # Smart auto-detection of Factorio installation path
    game_data_path = detect_factorio_path(json_path)

    if not game_data_path:
        print("\n[WARN] Factorio 'data' directory could not be auto-detected!")
        print("Please enter the absolute path to your Factorio 'data' folder")
        print("Example: D:\\SteamLibrary\\steamapps\\common\\Factorio\\data")
        try:
            user_path = input("\nPath: ").strip()
            # Clean quotes if user dragged and dropped the folder
            user_path = user_path.strip('\"\'')
            if user_path and os.path.exists(user_path):
                game_data_path = user_path
                update_json_path(game_data_path)
            else:
                print("[ERROR] Provided path does not exist!")
                input("\nPress Enter to exit...")
                return
        except Exception as e:
            print(f"[ERROR] Invalid input: {e}")
            input("\nPress Enter to exit...")
            return
    elif game_data_path != json_path:
        # If we auto-detected a path different from what was in JSON, update it!
        print(f"[AUTO-DETECT] Found Factorio installation path dynamically!")
        update_json_path(game_data_path)

    print(f"[INFO] Target Game Data Path: {game_data_path}")
    print("\nSelect Action:")
    print("1. Inject Translations (Backup original game files first, then copy Arabic files)")
    print("2. Revert / Restore original game files from Backup")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ").strip()

    backup_dir = "backup"

    if choice == '1':
        print("\n[START] Starting Backup & Injection process...")
        os.makedirs(backup_dir, exist_ok=True)
        
        backed_up_count = 0
        injected_count = 0

        for mapping in mappings:
            proj_path = mapping.get("project_path", "")
            game_rel = mapping.get("game_relative_path", "")

            # Ensure we are dealing with the Arabic locale translations
            if not proj_path.startswith("ar/"):
                continue

            src_file = os.path.abspath(proj_path)
            dest_file = os.path.abspath(os.path.join(game_data_path, game_rel))
            backup_file = os.path.abspath(os.path.join(backup_dir, game_rel))

            # 1. Check if we actually have the translated file in our project
            if not os.path.exists(src_file):
                print(f"[SKIP] Translated file not found in project: {proj_path}")
                continue

            # 2. Backup the original vanilla game file if it exists in the game folder
            if os.path.exists(dest_file):
                # Create directory in backup folder
                os.makedirs(os.path.dirname(backup_file), exist_ok=True)
                
                # Check if we already have a backup. We only backup ONCE to preserve the original vanilla file.
                if not os.path.exists(backup_file):
                    try:
                        shutil.copy2(dest_file, backup_file)
                        print(f"[BACKUP] Backed up original: {game_rel}")
                        backed_up_count += 1
                    except Exception as e:
                        print(f"[WARN] Failed to backup {game_rel}: {e}")
                else:
                    # Backup already exists, no need to overwrite with potentially modified versions
                    pass
            else:
                # File doesn't exist in the game directory (e.g., Arabic locale was never created for this module)
                pass

            # 3. Create destination directory in the game folder if it doesn't exist
            try:
                os.makedirs(os.path.dirname(dest_file), exist_ok=True)
            except Exception as e:
                print(f"[ERROR] Failed to create game locale directory: {os.path.dirname(dest_file)}: {e}")
                continue

            # 4. Copy the translated file into the game directory
            try:
                shutil.copy2(src_file, dest_file)
                print(f"[INJECTED] Copied translation: {proj_path} -> {game_rel}")
                injected_count += 1
            except Exception as e:
                print(f"[ERROR] Failed to inject {proj_path} to {game_rel}: {e}")

        print(f"\n[COMPLETE] Injected {injected_count} files. Backed up {backed_up_count} new original files.")
        enable_arabic_in_config()
        print("You can now start Factorio and select the Arabic language in Settings!")

    elif choice == '2':
        print("\n[START] Starting Revert / Restore process...")
        if not os.path.exists(backup_dir):
            print("[ERROR] Backup folder does not exist! Nothing to restore.")
            input("\nPress Enter to exit...")
            return

        restored_count = 0

        for mapping in mappings:
            proj_path = mapping.get("project_path", "")
            game_rel = mapping.get("game_relative_path", "")

            if not proj_path.startswith("ar/"):
                continue

            dest_file = os.path.abspath(os.path.join(game_data_path, game_rel))
            backup_file = os.path.abspath(os.path.join(backup_dir, game_rel))

            # If backup file exists, restore it to the game directory
            if os.path.exists(backup_file):
                try:
                    os.makedirs(os.path.dirname(dest_file), exist_ok=True)
                    shutil.copy2(backup_file, dest_file)
                    print(f"[RESTORED] Reverted {game_rel} to original vanilla state.")
                    restored_count += 1
                except Exception as e:
                    print(f"[ERROR] Failed to restore {game_rel}: {e}")

        restore_arabic_in_config()
        print(f"\n[COMPLETE] Restored {restored_count} files back to vanilla state.")

    else:
        print("Exiting.")

    input("\nPress Enter to close...")

if __name__ == "__main__":
    main()
