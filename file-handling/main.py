"""
# print("file-handling")
# File handling is an important part of any web application.
# Python has several functions for creating, reading, updating, and deleting files.

# open ()
# The open() function takes two parameters; filename, and mode.


There are four different methods (modes) for opening a file:

"r" - Read - Default value. Opens a file for reading, error if the file does not exist
"a" - Append - Opens a file for appending, creates the file if it does not exist
"w" - Write - Opens a file for writing, creates the file if it does not exist
"x" - Create - Creates the specified file, returns an error if the file exists
"""

"""
In addition you can specify if the file should be handled as binary or text mode

"t" - Text - Default value. Text mode
"b" - Binary - Binary mode (e.g. images)
"""

import os

read_file_path = "/read-demofile.txt"

write_file_path = "/write-demofile.txt"
write_file_path2 = "/write-demofile2.txt"
demo_folder = "/demo"

# ================== open ===============
# f = open(read_file_path)

# ================== read ================
# content = f.read()
# print(content)


# Using the with statement
# with open(read_file_path) as f:
#     print(f.read())

# Read Only Parts of the File
# with open(read_file_path) as f:
#     print(f.read(15))

# Read Lines
# Loop through the file line by line:
# with open(read_file_path) as f:
#     for x in f:
#         print(x)

# =================== close file =================
# f.close()


# =================== create/write to file ================
# f = open(write_file_path, "a") # append
# f = open(write_file_path, "w")  # overwrite
# f = open(write_file_path, "x")  # create file and throw error if file exist
# f.write("content")


# ===================== Remove File ======================
# import os
# os.remove(write_file_path)

# ===================== Check if file exist ============
# if os.path.exists(write_file_path):
#     os.remove(write_file_path)
#     print("File removed")
# else:
#     print("The file does not exist")


# ==================== Delete Folder ==================
# os.rmdir(demo_folder)


class FileHandling:
    def __init__(self, path):
        self.fdir = path

    def readFile(self, name):
        try:
            f = open(self.fdir + name)
            content = f.read()
            print(content)
            f.close()

        except FileNotFoundError:
            print("File does not exist.")

        except PermissionError:
            print("Permission denied.")

        except OSError as error:
            print(f"File error: {error}")

    def readFileByLine(self, name):
        try:
            f = open(self.fdir + name)
            # for l in f:
            #   print(l)

            with open(f) as f:
                print(f.read())

            f.close()

        except FileNotFoundError:
            print("File does not exist.")

        except PermissionError:
            print("Permission denied.")

        except OSError as error:
            print(f"File error: {error}")

    def readFileFirstLine(self, name):
        try:
            f = open(self.fdir + name)
            print(f.readline())
            f.close()

        except FileNotFoundError:
            print("File does not exist.")

        except PermissionError:
            print("Permission denied.")

        except OSError as error:
            print(f"File error: {error}")

    def readFileByChar(self, name, count):
        try:
            f = open(self.fdir + name)
            print(f.readline(count))
            f.close()

        except FileNotFoundError:
            print("File does not exist.")

        except PermissionError:
            print("Permission denied.")

        except OSError as error:
            print(f"File error: {error}")

    def writeFile(self, name, content):
        try:
            f = open(self.fdir + name, "w")
            f.write(content)
            f.close()

        except FileNotFoundError:
            print("File does not exist.")

        except PermissionError:
            print("Permission denied.")

        except OSError as error:
            print(f"File error: {error}")

    def writeFileAppend(self, name, content):
        try:
            # with open(self.fdir + name, "a") as f:
            #   f.write("Now the file has more content!")

            f = open(self.fdir + name, "a")
            f.write(content)
            f.close()

        except FileNotFoundError:
            print("File does not exist.")

        except PermissionError:
            print("Permission denied.")

        except OSError as error:
            print(f"File error: {error}")

    def createOnlyFile(self, name):
        try:
            f = open(self.fdir + name, "x")
            f.close()
            # with open(self.fdir + name, "a") as f:
            #   f.write("Now the file has more content!")

        except FileNotFoundError:
            print("File does not exist.")

        except PermissionError:
            print("Permission denied.")

        except OSError as error:
            print(f"File error: {error}")

    def removeFile(self, name):
        try:
            if self.isPathExist(name):
                os.remove(self.fdir + name)
            else:
                print("File doesn't exit")

        except FileNotFoundError:
            print("File does not exist.")

        except PermissionError:
            print("Permission denied.")

        except OSError as error:
            print(f"File error: {error}")

    def createDir(self, name):
        if self.isPathExist(name):
            print(f"{name} exist.")
        else:
            os.mkdir(self.fdir + name)

    def deleteDir(self, name):
        try:
            if self.isPathExist(name):
                os.rmdir(self.fdir + name)
            else:
                print("Directory doesnt' exist")

        except FileNotFoundError:
            print("File does not exist.")

        except PermissionError:
            print("Permission denied.")

        except OSError as error:
            print(f"File error: {error}")

    def deleteDirWithFiles(self, name):
        try:
            if self.isPathExist(name):
                os.rm(self.fdir + name)
            else:
                print("Directory doesnt' exist")

        except FileNotFoundError:
            print("File does not exist.")

        except PermissionError:
            print("Permission denied.")

        except OSError as error:
            print(f"File error: {error}")

    def isPathExist(self, name):
        return True if os.path.exists(self.fdir + name) else False


fdir = "/"
fh = FileHandling(fdir)

# fh.readFileByLine("read-demofile.txt")

# text = fh.readFile("read-demofile.txt")
# print(text)

# fh.readFileFirstLine("read-demofile.txt")
# fh.readFileByChar("read-demofile.txt", 10)

# text = "This is some context for read-doemfile-1.txt"
# fh.writeFile("read-demofile-1.txt", text)

# text = "This is some context for read-doemfile-2.txt\n"
# fh.writeFileAppend("read-demofile-2.txt", text)

# fh.createOnlyFile("read-demofile-3.txt")
# fh.removeFile("read-demofile-3.txt")

# fh.createDir("test2")
fh.deleteDir("test")
