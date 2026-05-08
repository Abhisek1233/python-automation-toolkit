import os
import shutil


class FileOrganizer:
    def __init__(self, folder_path):
        self.folder_path = folder_path

    def organize_files(self):
        try:
            files = os.listdir(self.folder_path)

            for file in files:
                file_path = os.path.join(self.folder_path, file)

                if os.path.isfile(file_path):
                    extension = file.split(".")[-1]

                    folder_name = extension.upper() + " Files"
                    target_folder = os.path.join(self.folder_path, folder_name)

                    if not os.path.exists(target_folder):
                        os.makedirs(target_folder)

                    shutil.move(file_path, os.path.join(target_folder, file))

            print("Files organized successfully!")

        except Exception as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    organizer = FileOrganizer("test_files")
    organizer.organize_files()