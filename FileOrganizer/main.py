import os;
import shutil;

FOLDER_PATH = os.getcwd();

File_types = {
    "PDFs": [".pdf"],
    "Word_Files": [".docx", ".doc"],
    "Images": [".jpg", ".jpeg", ".png"],
    "Videos": [".mp4", ".mkv"],
    "Text_Files": [".txt"]
}

# Create folders if they don't exist
for folder in File_types:
    if not os.path.exists(folder):
        os.mkdir(folder);

for file in os.listdir(FOLDER_PATH):
    if os.path.isdir(file):
        continue;

extension = os.path.splitext(file)[1].lower();

for folder, extensions in File_types.items():
    if extension in extensions:
        shutil.move(file, os.path.join(folder, file));
        break;

print("Files organized successfully!");