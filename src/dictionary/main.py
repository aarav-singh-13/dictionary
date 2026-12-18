import sqlite3, sys
from constants import db_path
from chrome import get_history
from db import *
from display import *
# do i make db connection in each function??

# this function is called when user asks to syn
def syncing () :

    conn = sqlite3.connect(db_path)

    # create table if it does not already exist
    create_table (conn)

    last_id_seen = get_last_id_seen (conn)

    new_last_id_seen, new_data = get_history(last_id_seen)
    add_data (new_data, conn)
    update_last_seen (new_last_id_seen, conn)
    conn.commit()
    conn.close()
    
    return 

if(len(sys.argv) <= 1) : pass
elif (sys.argv[1] == "sync") :
    syncing()
elif (len(sys.argv) == 2 and sys.argv[1] == "see") :
    display_dict()
elif (len(sys.argv) == 3 and sys.argv[1] == "see") :
    display_word (sys.argv[2])
elif (len(sys.argv) == 3 and sys.argv[2] == "meaning") :

    conn = sqlite3.connect(db_path)

    add_data ([("garbage", sys.argv[1])], conn)
    conn.commit()
    conn.close()

    syncing()

    display_word (sys.argv[1])

else : pass # error