# Dictionary

A command-line personal dictionary. It reads your Google searches of the form
`<word> meaning` from Chrome's history, looks each word up using the free
[Dictionary API](https://dictionaryapi.dev/), and stores the meanings in a local
SQLite database. You can then browse them in neat, colourful tables in your terminal.

## Features

- Sync words automatically from your Chrome search history
- Allows user to search words through terminal also
- Look up and save a word instantly with `mydict <word> meaning`
- View the whole dictionary as a formatted table
- View a single word in a highlighted box
- Works offline once a word is saved

## Requirements

- Linux or WSL (Windows Subsystem for Linux)
- Python 3.9 or newer
- Google Chrome (only needed for `sync`)

## Installation

```bash
git clone https://github.com/YOUR-USERNAME/dictionary.git
cd dictionary

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Configuration

Open `src/dictionary/constants.py` (or the top of `main.py` if you haven't split
the files yet) and set the path to your Chrome history file.

On WSL it looks like this (replace `YourName` with your Windows username):

```
/mnt/c/Users/YourName/AppData/Local/Google/Chrome/User Data/Default/History
```

On native Linux it is usually:

```
~/.config/google-chrome/Default/History
```

The dictionary database is stored at `~/.local/share/dictionary.db`.

## Usage

Run it directly:

```bash
python src/dictionary/main.py sync
```

Or, after setting up the command below, from anywhere:

| Command | What it does |
|---|---|
| `mydict sync` | Reads new `<word> meaning` searches from Chrome and saves them |
| `mydict see` | Shows the whole dictionary as a table |
| `mydict see <word>` | Shows one saved word |
| `mydict <word> meaning` | Looks up a word, saves it, and shows it |

Example:

```bash
mydict inion meaning
mydict see inion
```

Only searches of exactly two words ending in `meaning` (such as `serendipity meaning`)
are picked up by `sync`.

## Make it a Linux command

By default you would have to be in the project folder and run `python main.py ...`.
A small launcher script in `~/.local/bin` lets you type `mydict` from any folder.

**1. Activate the virtual environment** from the project root:

```bash
cd ~/projects/dictionary
source .venv/bin/activate
```

**2. Create the launcher:**

```bash
mkdir -p ~/.local/bin

cat > ~/.local/bin/mydict << EOF
#!/bin/sh
exec "$VIRTUAL_ENV/bin/python" "$PWD/src/dictionary/main.py" "\$@"
EOF

chmod +x ~/.local/bin/mydict
```

`$VIRTUAL_ENV` and `$PWD` are filled in when the file is created, so the real
paths are saved inside it. The `\$@` is kept as-is and passes your arguments
through each time you run the command.

**3. Make sure `~/.local/bin` is on your `PATH`:**

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

**4. Test it** from any folder:

```bash
mydict see
```

If you move the project or recreate the virtual environment, run steps 1 and 2 again.

To remove the command later:

```bash
rm ~/.local/bin/mydict
```

## Project structure

```
dictionary/
├── requirements.txt
├── README.md
└── src/
    └── dictionary/
        └── main.py
```

## Troubleshooting

| Problem | Fix |
|---|---|
| `mydict: command not found` | Check `ls -l ~/.local/bin/mydict` exists and that step 3 was done |
| `Chrome history file not found` | Fix the Chrome path in the configuration |
| `Chrome history is locked` | Close Chrome and run `mydict sync` again |
| `Couldn't reach the dictionary API` | Check your internet connection and try again |
| `ModuleNotFoundError` | The launcher points to a virtual environment without the packages; re-run `pip install -r requirements.txt` and recreate the launcher |
| `database is locked` | Make sure no other `mydict` command is still running |

## Dependencies

- [httpx](https://www.python-httpx.org/) for the API requests
- [rich](https://github.com/Textualize/rich) for the terminal formatting
