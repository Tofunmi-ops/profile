import os
import shutil

TARGET_DIR = "c:/Users/New/Downloads"

EXTENTIONS = {
    "images":[".jpg",".jpeg", ".png",".gif"],
    "Documents": [".pdf",".docx",".txt",".xlsx"],
    "Archives": [".zip",".rar"],
    "Setup_Files":[".exe",".msi"]
}

def organize_files():
    if not os.path.exists(TARGET_DIR):
        print("Error:Target directory does not exist.")
        return
    for filename in os.listdir(TARGET_DIR):
        file_path = os.path.join(TARGET_DIR,filename)\
        
        _,ext = os.path.splitext(filename)
        ext = ext.lower()
        moved = False

        for folder_name,valid_extentions in EXTENTIONS.items():
            if ext in valid_extentions:
                dest_folder = os.path.join(TARGET_DIR,folder_name)
                if not os.path.exists(dest_folder):
                    os.mkdir(dest_folder)
                    print(f"Created folder:{folder_name}")
                    shutil.move(file_path,os.path.join(dest_folder,filename))
                    print(f"Moved'{filename}'to {folder_name}")
                    moved = True
                    break
        if not moved:
            print(f"Skipped '{filename}'(Unkown extenstion)")

organize_files()