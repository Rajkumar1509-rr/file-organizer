import os
import shutil
from datetime import datetime

# ----------------------------
# FILE TYPE CATEGORIES
# ----------------------------
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Audio": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"]
}

# ----------------------------
# GET CATEGORY
# ----------------------------
def get_category(extension):
    for category, ext_list in FILE_TYPES.items():
        if extension.lower() in ext_list:
            return category
    return "Others"

# ----------------------------
# CREATE FOLDER
# ----------------------------
def create_folder(base_path, folder_name):
    path = os.path.join(base_path, folder_name)
    if not os.path.exists(path):
        os.makedirs(path)
    return path

# ----------------------------
# HANDLE DUPLICATES
# ----------------------------
def get_unique_name(path, filename):
    name, ext = os.path.splitext(filename)
    counter = 1

    new_path = os.path.join(path, filename)

    while os.path.exists(new_path):
        new_filename = f"{name}_{counter}{ext}"
        new_path = os.path.join(path, new_filename)
        counter += 1

    return new_path

# ----------------------------
# SORT FILES BY TYPE
# ----------------------------
def organize_by_type(folder):
    print("\n🔄 Organizing by file type...\n")

    summary = {}

    for file in os.listdir(folder):
        file_path = os.path.join(folder, file)

        if os.path.isfile(file_path):
            _, ext = os.path.splitext(file)

            category = get_category(ext)
            target_folder = create_folder(folder, category)

            new_path = get_unique_name(target_folder, file)

            shutil.move(file_path, new_path)

            summary[category] = summary.get(category, 0) + 1

    print("✅ Sorting completed")
    show_summary(summary)

# ----------------------------
# SORT FILES BY DATE
# ----------------------------
def organize_by_date(folder):
    print("\n🔄 Organizing by date...\n")

    summary = {}

    for file in os.listdir(folder):
        file_path = os.path.join(folder, file)

        if os.path.isfile(file_path):
            timestamp = os.path.getmtime(file_path)
            date_folder = datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d")

            target_folder = create_folder(folder, date_folder)

            new_path = get_unique_name(target_folder, file)

            shutil.move(file_path, new_path)

            summary[date_folder] = summary.get(date_folder, 0) + 1

    print("✅ Date-based sorting completed")
    show_summary(summary)

# ----------------------------
# SHOW SUMMARY
# ----------------------------
def show_summary(summary):
    print("\n📊 Summary Report")
    print("------------------------")
    for key, value in summary.items():
        print(f"{key}: {value} files")

# ----------------------------
# PREVIEW FILES
# ----------------------------
def preview_files(folder):
    print("\n📂 Files in Folder:\n")

    files = os.listdir(folder)

    if not files:
        print("No files found")
        return

    for f in files:
        print(f)

# ----------------------------
# CLEAN EMPTY FOLDERS
# ----------------------------
def remove_empty_folders(folder):
    print("\n🧹 Removing empty folders...\n")

    removed = 0

    for root, dirs, files in os.walk(folder, topdown=False):
        for d in dirs:
            dir_path = os.path.join(root, d)
            if not os.listdir(dir_path):
                os.rmdir(dir_path)
                removed += 1

    print(f"✅ Removed {removed} empty folders")

# ----------------------------
# MENU
# ----------------------------
def menu():
    while True:
        print("\n=== FILE ORGANIZER ===")
        print("1. Preview Files")
        print("2. Organize by Type")
        print("3. Organize by Date")
        print("4. Clean Empty Folders")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice in ["1", "2", "3", "4"]:
            folder = input("Enter folder path: ")

            if not os.path.exists(folder):
                print("❌ Invalid path")
                continue

        if choice == "1":
            preview_files(folder)
        elif choice == "2":
            organize_by_type(folder)
        elif choice == "3":
            organize_by_date(folder)
        elif choice == "4":
            remove_empty_folders(folder)
        elif choice == "5":
            print("👋 Exiting...")
            break
        else:
            print("❌ Invalid choice")

# ----------------------------
# RUN
# ----------------------------
if __name__ == "__main__":
    menu()