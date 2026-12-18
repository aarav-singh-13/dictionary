from pathlib import Path

src = "/mnt/c/Users/Aarav/AppData/Local/Google/Chrome/User Data/Default/History"
target = "/tmp/History_copy"

db_path = Path.home() / ".local" / "share" / "dictionary.db"
db_path.parent.mkdir(parents=True, exist_ok=True)