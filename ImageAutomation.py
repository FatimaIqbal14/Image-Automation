import os
import shutil

source_path = 'G:\Fatima I'
destination_path = 'g:\Fatima I\pictures'

def image_automation():

    if not os.path.exists(destination_path):
        os.makedirs(destination_path)
        print(f"New directory created '{destination_path}'")

    moved_files = 0

    try:
        files = os.listdir(source_path)
        for file in files:
           
            if file.lower().endswith(('.jpg', '.png', '.jpeg' )):
                shutil.move(os.path.join(source_path, file), os.path.join(destination_path, file))
                moved_files += 1
                print(f"Moved file '{moved_files}' to {destination_path}")
    except FileNotFoundError:
        print(f"the directory named '{source_path}' doesnot exist")
        return

if __name__ == "__main__":
    image_automation()

