import sqlite3

conn = sqlite3.connect("youtube_videoos.db")

cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS videos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    time TEXT NOT NULL
)
''')
conn.commit()

def list_all_videos():
    cursor.execute("SELECT * FROM videos")
    for row in cursor.fetchall():
        print(row)

def add_video(name,time):
    cursor.execute("INSERT INTO videos (name,time) VALUES(?,?)",(name,time))
    conn.commit()

def update_video(video_id,new_name,new_time):
    cursor.execute("UPDATE videos SET name=? ,time=? WHERE id=?",(new_name,new_time,video_id))
    conn.commit()

def delete_video(video_id):
    cursor.execute("DELETE FROM videos WHERE id=?",(video_id,))
    conn.commit()

def main():
    while True:
        print("youtube manager | choose the number")
        print("1 see all list videos.")
        print("2 add videos in list.")
        print("3 update videos in list.")
        print("4 delete video in list.")
        print("5 exit the youtube manager.")
        result = input("enter number: ")

        match result:
            case "1":
                list_all_videos()
            case "2":
                name= input("Enter name of your video: ")
                time= input("Enter time of your video: ")
                add_video(name,time)
            case "3":
                video_id = int(input("enter the id of video: "))
                name= input("enter the new name for video: ")
                time= input("enter the new time for video: ")
                update_video(video_id,name,time)
            case "4":
                video_id = input("enter the id of video: ")
                delete_video(video_id)
            case "5":
                break
            case _:
                print("you enter invalid input ")
    conn.close()



if __name__ == "__main__":
    main()