import os
import re

directories_to_search = [
    '/Volumes/D/JulgaMultas'
]

exclude_dirs = {'.git', 'venv', '__pycache__', 'staticfiles', 'static', '.venv', 'migrations'}
exclude_files = {'google-credentials.json', 'gcp-credentials.json.json', 'rename_script.py', 'rename_files.py'}

def replace_case_aware(match):
    word = match.group(0)
    if word == "Jari":
        return "JulgaMultas"
    if word == "jari":
        return "julgamultas"
    if word == "JARI":
        return "JULGAMULTAS"
    
    # Fallback to pure case preservation
    if word.isupper():
        return "JULGAMULTAS"
    elif word.islower():
        return "julgamultas"
    elif word.istitle():
        return "JulgaMultas"
    else:
        return "JulgaMultas"

# 1. Replace content in files
for root, dirs, files in os.walk(directories_to_search[0]):
    dirs[:] = [d for d in dirs if d not in exclude_dirs]
    for file in files:
        if file in exclude_files: continue
        if not file.endswith(('.py', '.html', '.md', '.json', '.sh', '.txt')): continue
        
        filepath = os.path.join(root, file)
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Use regex to find isolated 'jari' or 'jari_' or '_jari' (so using \b boundary, but allowing it to be part of snake_case or camelCase?)
            # Wait, python's \b matches between \w and \W. Underscore is \w.
            # So \bjari\b WON'T match `test_jari_math`.
            # We want to match `jari` anywhere it appears as a distinct word part.
            # Let's just match `jari` case insensitively. It's safe enough.
            
            new_content = re.sub(r'(?i)jari', replace_case_aware, content)
            
            if new_content != content:
                print(f"Updating content: {filepath}")
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)
        except Exception as e:
            print(f"Error reading/writing {filepath}: {e}")

# 2. Rename files and directories
# We need to do this bottom-up so renaming a dir doesn't break paths inside it
for root, dirs, files in os.walk(directories_to_search[0], topdown=False):
    for d in list(dirs):
        if d in exclude_dirs:
            # We shouldn't process excluded dirs, but wait, topdown=False means we visited them anyway? 
            # Well, it's safer to check.
            pass
        if 'jari' in d.lower() and not any(excl in root for excl in exclude_dirs):
            old_path = os.path.join(root, d)
            new_name = re.sub(r'(?i)jari', replace_case_aware, d)
            new_path = os.path.join(root, new_name)
            print(f"Renaming DIRECTORY: {old_path} -> {new_path}")
            os.rename(old_path, new_path)

    
    # Rename files
    if not any(excl in root.split(os.sep) for excl in exclude_dirs):
        for f in files:
            if f in exclude_files: continue
            if 'jari' in f.lower():
                old_path = os.path.join(root, f)
                new_name = re.sub(r'(?i)jari', replace_case_aware, f)
                new_path = os.path.join(root, new_name)
                print(f"Renaming FILE: {old_path} -> {new_path}")
                try:
                    os.rename(old_path, new_path)
                except Exception as e:
                    print(f"Error renaming {old_path}: {e}")

