import os
import shutil

source_folder = input("دخل path ديال folder: ")

files = os.listdir(source_folder)

for file in files:
    file_path = os.path.join(source_folder, file)

    if os.path.isfile(file_path):
        if file.endswith((".jpg", ".png", ".jpeg", ".gif")):
            folder_name = "Images"
        elif file.endswith((".mp4", ".mkv", ".avi")):
            folder_name = "Videos"
        elif file.endswith(".pdf"):
            folder_name = "PDFs"
        elif file.endswith((".mp3", ".wav")):
            folder_name = "Music"
        else:
            folder_name = "Others"

        destination_folder = os.path.join(source_folder, folder_name)

        if not os.path.exists(destination_folder):
            os.mkdir(destination_folder)

        shutil.move(file_path, os.path.join(destination_folder, file))

print("تم ترتيب الملفات بنجاح ✅")
