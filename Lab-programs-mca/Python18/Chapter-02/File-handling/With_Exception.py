class FileHandler:

    def read_file(self):
        try:
            with open("demo.txt", "r") as file:
                data = file.read()
                print(data)
#•'with creates a Context Manager. It guarantees that as soon as your
# code leaves the indented block, Python automatically runs file.close()
# for you—even if your program crashes or hits an error inside the block.
        except FileNotFoundError:
            print("Error: File not found")

        except PermissionError:
            print("Error: Permission denied")

        except Exception as e:
            print(e)


O = FileHandler()
O.read_file()
