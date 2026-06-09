# File Handling Project


from pathlib import Path
import os


def filesandfolders():
    print("Bellow files already exist!")
    path = Path("")
    items = list(path.rglob("*"))
    for i, items in enumerate(items):
        print(f" {i+1} : {items} ")


def create_file():
    try:

        filesandfolders()
        name = input("Enter file name: ")
        p = Path(name)
        if not p.exists():
            with open(p, "w") as fs:
                choice = input("Do you want to write anything in your file [Y/N]: ")
                if choice == "Y":
                    data = input("Write your content here: ")
                    fs.write(data)

            print("----FILE CREATED SUCCESSFULLY----")
        else:
            print("----File already exists!----")
    except Exception as err:
        print(f"An error occurred as {err}")


def read_file():
    try:
        filesandfolders()
        name = input("Enter file name you want to read: ")
        p = Path(name)
        if p.exists() and p.is_file():
            with open(p, "r") as fs:
                data = fs.read()
                print(data)
            print("----FILE READ SUCCESSFULLY----")

        else:
            print("----File doesnot exist!----")
    except Exception as err:
        print(f"An error occurred as {err}")


def update_file():
    try:
        filesandfolders()
        name = input("Enter file name you want to update: ")
        p = Path(name)
        if p.exists() and p.is_file():
            print("Press 1 for changing only file name")
            print("Press 2 for overwriting the file")
            print("Press 3 for appending some content in the file")
            res = int(input("Enter your response: "))
            if res == 1:
                name2 = input("Enter new name for file: ")
                p2 = Path(name2)
                p.rename(p2)
                print("----FILE RENAMED SUCCESSFULLY----")
            if res == 2:
                with open(p, "w") as fs:
                    data = input("Enter content for overwriting: ")
                    fs.write(data)
                print("----FILE OVERWRITTEN SUCCESSFULLY----")
            if res == 3:
                with open(p, "a") as fs:
                    data = input("Enter content for appending in your file: ")
                    fs.write(" " + data)
                print("----CONTENT APPENDED SUCCESSFULLY----")
        else:
            print("----File doesnot exist!----")
    except Exception as err:
        print(f"An error occurred as {err}")


def delete_file():
    try:
        filesandfolders()
        name = input("Enter file name you want to delete: ")
        p = Path(name)
        if p.exists() and p.is_file():
            os.remove(p)
            print("----FILE REMOVED SUCCESSFULLY!----")
        else:
            print("----No such file exists!----")

    except Exception as err:
        print(f"An error occurred as {err}")


print("Press 1 for creating a file")
print("Press 2 for reading a file")
print("Press 3 for updating a file")
print("Press 4 for deleting a file")
print("--------------------------")

num = int(input("Enter your response: "))
if num == 1:
    create_file()

if num == 2:
    read_file()

if num == 3:
    update_file()

if num == 4:
    delete_file()
