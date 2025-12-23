# mongodb+srv://<db_username>:<db_password>@clustertest.iyj8yyi.mongodb.net/

from pymongo import MongoClient
from bson import ObjectId

client = MongoClient("mongodb+srv://python:python000@clustertest.iyj8yyi.mongodb.net/ytmanager")

# tlsAllowInvalidCertificates= True
db = client["ytmanager"]

video_collection = db["videos"]

print(video_collection)



def add_videos(name,time):
    video_collection.insert_one({"name":name,'time':time})

def list_videos():
    for video in video_collection.find():
        print(f"ID: {video['_id']}, Name: {video['name']} and Time: {video['time']}")


def update_videos(video_id,new_name, new_time):
    result = video_collection.update_one(
        {'_id': ObjectId(video_id.strip())},
        {'$set':{'name':new_name,'time':new_time}})
    
    print("Matched:", result.matched_count)
    print("Modified:", result.modified_count)

def delete_videos(video_id):
    oid = ObjectId(video_id.strip())
    result = video_collection.delete_one({'_id': oid})
    if result.deleted_count == 0:
        print("❌ Delete failed: No document matched this ID")
    else:
        print("✅ Video deleted successfully")



def main():
    while True:
        print("\n youtube manager app")
        print("1. List all videos")
        print("2. Add a new videos")
        print("3. Upadate a videos")
        print("4. Delete a videos")
        print("5. Exit the app")
        choice = input("enter your choice: ")

        if choice == '1':
            list_videos()
        elif choice == '2':
            name = input('Enter the video name: ')
            time = input('Enter the video time: ')
            add_videos(name,time)
        elif choice == '3':
            video_id = input('Enter the video id: ')
            name = input('Enter the updated video name: ')
            time = input('Enter the updated video time: ')
            update_videos(video_id,name, time)
        elif choice == '4':
            video_id = input('Enter the video id: ')
            delete_videos(video_id)
        elif choice == '5':
            break
        else:
            print("invalid input")







if __name__ == "__main__":
    main()