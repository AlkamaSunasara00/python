import sqlite3

conn = sqlite3.connect('youtube_videos.db')

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS videos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    time TEXT NOT NULL
)
""")


def list_all_videos():
    cursor.execute("SELECT * FROM videos")
    for row in cursor.fetchall():
        print(row)

def add_videos(name,time):
    cursor.execute("INSERT INTO videos (name,time) VALUES (?,?)",(name,time))

def update_videos(video_id,new_name,new_time):
    cursor.execute("UPDATE videos SET name=?, time=? WHERE id=?", (new_name,new_time,video_id))

def delete_videos(video_id):
    cursor.execute('DELETE FROM videos WHERE id=?',(video_id,))

def main():  
    while True:
        print("\n Youtube Manager | Choose an option")
        print("1. List all youtube videos")
        print("2. Add a youtube video")
        print("3. Update a youtube video details")
        print("4. Delete a youtube video")
        print("5. Exit the app")
        choice = input("Enter your choice: ")
        

        if choice == "1":
            list_all_videos()
        elif choice == "2":
            name = input("Enter video name: ")
            time = input("Enter video time: ")
            add_videos(name,time)
        elif choice == "3":
            video_id = input("enter video id to update: ")
            name = input("Enter new video name: ")
            time = input("Enter new video time: ")
            update_videos(video_id,name,time)
        elif choice == "4":
            video_id = input("enter video id to delete: ")
            delete_videos(video_id)
        elif choice == "5":
            break
        else:
            print("invalid input id")
    conn.close()       

if __name__ == "__main__":
    main()