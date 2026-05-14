# TrackTheBank (Experimental)

A local Python desktop application for tracking monthly expenditures, setting savings goals, and reviewing progress.

> Experimental project: the structure and features are under active development.

## Project Structure

- `app/` - main application and window logic
- `pages/` - separate pages for home, spending, goals, progress, insights, and notes
- `services/` - data loading, goal math, and analysis helpers
- `styles/` - colors and UI theming
- `assets/` - icons and future assets

## Setup

1. Install Python 3.11+.
2. Create a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

## Run

```powershell
python -m app.main
```

## Build an executable

Install `pyinstaller` and then run:

```powershell
pyinstaller --onefile --name TrackTheBank app\main.py
```

The executable will be available in `dist\TrackTheBank.exe`.

## Notes

- Data import is handled in `pages/home_page.py` using `services/data_loader.py`.
- Goal calculations are in `services/goals.py`.
- Styles are centralized in `styles/theme.py` and `styles/colors.py`.
- Use separate pages to keep features loosely coupled and easy to update.
