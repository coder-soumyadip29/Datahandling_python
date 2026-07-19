from pathlib import Path
import os

def createfile():
    try:
        name = input("Tell the file name: ")
        path = Path(name)
        if not path.exists():
            with open(path, "w") as fs:
                data= input("What you want to write ?")
                fs.write(data)
            print("file created successfully: ")
        else:
            print("Error file name already exist")
    except Exception as err:
        print("An error occured.")

def readfile():
    try:
        name = input("Please tell your file name :- ")
        path = Path(name)
        if path.exists():
            with open(path,"r") as fs:
                content = fs.read()
                print(f"your file content is \n {content}")
        else:
            print("error no such file exists")
    except Exception as err:
        print(f"An error occured as {err}")

def updatefile():
    try:
        name = input("Please tell your file name: ")
        path= Path(name)

        if path.exists():
            print("Operations:- ")
            print("1. Renaming the file: ")
            print("2.Apppending the content: ")
            print("3. Overwriting the file: ")

            choice= int(input("Enter your option you are choosing: "))
            
            if choice== 1:
                newname = input("tell your new file name: ")
                new_path= Path(newname)
                if not new_path.exists():
                    path.rename(new_path)
                    print("Successfully renamed")
                else:
                    print("file name already exists")
        elif choice ==2:
            with open(path,"a") as fs:
                data= input("what do you weant to append: ")
                fs.write("\n"+data)
            print("Successfully appended")

        elif choice ==3:
            with open(path,"w") as fs:
                data= input("what do you weant to overwrite: ")
                fs.write("\n"+data)
            print("Successfully overwritten.")

    except Exception as err:
        print(f"An error occurs as {err}")



def deletefile():
    try:
        name= input("Please tell your file name: ")
        path= Path(name)
        if path.exists():
            path.unlink()
            print("file deleted succesfully")

        else:
            print("Error, no such file.")
    except Exception as err:
        print(f"An error occured as {err}")


print("Enter 1 to create file:")
print("Enter 2 to read file:")
print("Enter 3 to update file:")
print("Enter 4 to delete file:")

a= int(input("\n press anyone to proceed "))

if a==1:
    createfile()
if a==2:
    readfile()
if a==3:
    updatefile()
if a==4:
    deletefile()


