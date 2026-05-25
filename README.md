# noms

Menu planner — meal suggestions based on ingredients you have in your pantry.

Ingredients are persisted in a local SQLite database at `~/.local/share/noms/pantry.db`.

## Install

Requires Python 3.10+.

### macOS

```bash
# Clone the repo
git clone https://github.com/your-username/noms.git
cd noms

# (Optional) create a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install
pip install .
```

### Windows

```powershell
# Clone the repo
git clone https://github.com/your-username/noms.git
cd noms

# (Optional) create a virtual environment
python -m venv .venv
.venv\Scripts\activate

# Install
pip install .
```

If `noms` isn't on your PATH after install, run `python -m noms` instead.

The pantry database is created automatically on first run at:
- **macOS/Linux:** `~/.local/share/noms/pantry.db`
- **Windows:** `%LOCALAPPDATA%\noms\pantry.db`

## Usage

### Pantry management

```bash
noms --add eggs cheese bread    # add ingredients  (-a)
noms --remove eggs              # remove ingredients  (-r)
noms --pantry                   # list pantry contents  (-p)
noms --clear                    # remove all pantry ingredients
noms                            # get meal suggestions from your pantry
```

### One-shot mode

Provide ingredients directly with `-i` (ignores the pantry):

```bash
noms -i eggs cheese bread
noms -i eggs bread -m 1                  # allow 1 missing ingredient
noms -i tomato pasta garlic "olive oil"  # multi-word ingredients need quotes
```

### AI chef

Ask an AI chef to suggest recipes and explain how to make them:

```bash
noms plan                  # plan recipes from your pantry
noms plan -i eggs cheese   # plan from specific ingredients instead
```

### All options

| Flag | Short | Description |
|------|-------|-------------|
| `--add INGREDIENT [...]` | `-a` | Add one or more ingredients to your pantry |
| `--remove INGREDIENT [...]` | `-r` | Remove one or more ingredients from your pantry |
| `--pantry` | `-p` | List all ingredients in your pantry |
| `--clear` | | Remove all ingredients from your pantry |
| `--ingredients INGREDIENT [...]` | `-i` | Match against these ingredients instead of the pantry |
| `--allow-missing N` | `-m` | Include recipes with up to N missing ingredients (default: 0) |
| `--list` | `-l` | List all available recipes and their ingredients |
| `--version` | `-v` | Show version and exit |
| `--help` | `-h` | Show help and exit |

Ingredients are case-insensitive. Results show meals sorted by fewest missing ingredients first.
