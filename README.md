# Python Smart File Organizer

A lightweight Python utility that automatically organizes files by type.

🔗 **Live demo:** https://veereshr4446.github.io/Python-Smart-File-Organizer/

## Features
- Sorts files into `Images`, `Videos`, `Documents`, `Music`, `Archives`, `Code`, `Others`
- **Preview mode by default**: nothing moves until you pass `--apply`
- Never overwrites: duplicates become `name (1).ext`
- Zero dependencies: only `pathlib`, `shutil`, `argparse`

## Screenshots
### Web preview
![Web demo](screenshots/web-demo.png)

### Preview mode (nothing moves)
![Preview](screenshots/preview.png)

### After `--apply`
![Result](screenshots/result.png)
![Folders](screenshots/folders.png)

### Tests
![Tests](screenshots/tests.png)

## Usage
```bash
python organizer.py ~/Downloads            # preview
python organizer.py ~/Downloads --apply    # organize
python -m unittest                         # run tests
```

## How it works
1. `category_for()` maps a file extension to a category.
2. `unique_destination()` picks a safe, non-clashing target path.
3. `organize()` plans every move, and performs it only if `apply=True`.

## Skills demonstrated
Python · File handling · pathlib · CLI (argparse) · Unit testing · Automation

## Web preview (GitHub Pages)
`index.html` is a zero-dependency page that previews the same categorization in your browser.
Enable it via **Settings → Pages → Deploy from branch → main / root**.
