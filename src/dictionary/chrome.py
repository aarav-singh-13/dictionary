import shutil, sqlite3, sys
from constants import src, target

def get_history( last_id_seen ):  # do i want to set default to 0 ? and where to save this?

    try :
        shutil.copy(src, target)
    except FileNotFoundError :
        sys.exit("History File not found")
    except PermissionError :
        sys.exit("History file is locked")

    conn = sqlite3.connect(target)

    # search all rows in keyword_search_terms table whose rowid is greater than last_id_seen, and term is of the form "xxxxx meaning"
    res = conn.execute("SELECT rowid, term FROM keyword_search_terms WHERE rowid > ? ORDER BY rowid DESC;", (last_id_seen,))
    data = res.fetchall()
    # print(data)

    new_last_id_seen = data[0][0] if len(data) > 0 else last_id_seen
    new_data = []

    for element in data:
        query = element[1]
        query = query.split(" ")
        if(len(query) == 2 and query[1] == "meaning"):
            new_data.append((element[0], query[0]))
                         
    conn.close()

    return new_last_id_seen, new_data