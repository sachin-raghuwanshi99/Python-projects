import os
import shutil
import datetime
import schedule
import time

source_dir = "C:/Users/soura/OneDrive/Pictures/Screenshots"
destination_dir = "C:/Users/soura/OneDrive/Pictures/Camera imports/backup"

def copy_folder_to_directory(source, dest):
    today = datetime.date.today()
    dest_dir = os.path.join(dest, str(today))
#   "Backups/12-21-2026"

    try:
        shutil.copytree(source, dest_dir)
        print(f"Folder copied to: {dest_dir}")
    except FileExistsError:
        print(f"Folder already exists in: {dest}")

schedule.every().day.at("15:51").do(lambda: copy_folder_to_directory(source_dir, destination_dir))

while True:
    schedule.run_pending()
    time.sleep(60)