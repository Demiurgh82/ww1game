import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="ww1game",
    user="gameuser",
    password="gamepass"
)

cursor = conn.cursor()
print("Connection succeful!")

cursor.execute("""
    insert into players (username, password_hash) 
    values (%s, %s)
""", ("testplayer", "fakehash123"))

conn.commit()
print("Игрок создан!")


cursor.execute("select * from players")
players = cursor.fetchall()
for player in players:
    print(player)

cursor.execute("""
    update players set username = %s where id = %s
""", ("renamedplayer", 1))

conn.commit()
print("Игрок обновлён!")

cursor.execute("delete from players where id = %s", (1))
print("Player deleted!")