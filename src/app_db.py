import sqlite3
import app_api
# ====================== Database Configuration ======================
DB_NAME = 'MoviesInfo.db'

# ================= init db ====================
def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.close()
init_db()
# =============== Create Table ===============
def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    query = '''Create Table If Not Exists Movies
    (
    id Integer Primary Key Autoincrement,
    name Text,
    year Integer, 
    country Text,
    imdb_rating Real
    )
    '''
    cursor.execute(query)
    conn.commit()
    conn.close()
create_table()

# =========== Insert Record ==============
def insert_record(title, year, country, imdb_rating):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    query = '''
    Insert Into Movies(name, year, country, imdb_rating)
    Values(?,?,?,?)
    '''
    cursor.execute(query, (title, year, country, imdb_rating))
    conn.commit()
    conn.close()

# ============ Insert Record By APi Id ==============
def insert_record_api_id(movie_id):
    result = app_api.get_movieinfo_id(movie_id)
    if result == "Error":
        return "Error"
    else:
        title, year, country, imdb_rate = result
        insert_record(title, year, country, imdb_rate)
#insert_record_api_id(45)

# ============ Insert Record By Api Movie Name ==========
def insert_record_api_moviename(movie_name):
    result = app_api.get_movieinfo_byName(movie_name)
    if result == "Error":
        return "Error"
    else:
        title, year, country, imdb_rate = result
        insert_record(title, year, country, imdb_rate)
#insert_record_api_moviename("Batman")

# =========== Read All Record ===========
def read_all_record():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    query = '''
    Select *
    From Movies
    '''
    result = cursor.execute(query).fetchall()
    return result
'''reads = read_all_record()
for read in reads:
    print(read)'''

# =========== Update Record ==========
def update_record_byid(movie_id, imdb_rating):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    query = '''
    Update Movies
    set imdb_rating=?
    Where id=?
    '''
    cursor.execute(query,(imdb_rating, movie_id))
    conn.commit()
    conn.close()
#update_record(1, 1.1)

# =========== Delete Record =============
def delete_record_byid(movie_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    query = '''
    Delete From Movies
    Where id=?
    '''
    cursor.execute(query, (movie_id,))
    conn.commit()
    conn.close()
delete_record_byid(3)
