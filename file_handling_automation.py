import os
import shutil


def write_file(filename, data):
    try:
        # 'w' mode creates file if not exists
        with open(filename, 'w') as file:
            file.write(data)
        print(f" Data written to {filename}")
    except Exception as e:
        print(" Error while writing file:", e)


def read_file(filename):
    try:
        with open(filename, 'r') as file:
            content = file.read()
        print(f"\n Content of {filename}:\n{content}")
    except FileNotFoundError:
        print(" File not found!")
    except Exception as e:
        print(" Error while reading file:", e)

def rename_file(old_name, new_name):
    try:
        os.rename(old_name, new_name)
        print(f" File renamed: {old_name} → {new_name}")
    except FileNotFoundError:
        print(" File not found for renaming!")
    except Exception as e:
        print(" Error while renaming:", e)

def move_file(source, destination):
    try:
        shutil.move(source, destination)
        print(f" File moved to {destination}")
    except Exception as e:
        print(" Error while moving file:", e)

def delete_file(filename):
    try:
        os.remove(filename)
        print(f" File {filename} deleted successfully")
    except FileNotFoundError:
        print(" File not found for deletion!")
    except Exception as e:
        print(" Error while deleting file:", e)


def main():
    print("🚀 File Handling Automation Started\n")

    filename = "sample.txt"

  
    write_file(filename, "Hello! This is a Python File Handling Project.\nLearning automation is fun!")

    read_file(filename)

    new_name = "updated_sample.txt"
    rename_file(filename, new_name)

    folder = "test_folder"
    os.makedirs(folder, exist_ok=True)  # Create folder if not exists
    move_file(new_name, f"{folder}/{new_name}")

   
    delete_file(f"{folder}/{new_name}")

    print("\nAutomation Completed!")

if __name__ == "__main__":
    main()