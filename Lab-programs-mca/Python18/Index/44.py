#Create class called, library with data attributes like Acc-number publisher, title and author,
# the methods of the class should include 
# ● Read ( ) - Acc- number, title, author, publisher. 
# ● Compute ( ) - to accept the number of day late, calculate and display the fine charged at the rate of Rupees 5/- per day. 
# ● Display the data 

class Library:
    def Read(self):
        self.acc_no = input("Enter Accession Number: ")
        self.title = input("Enter Book Title: ")
        self.author = input("Enter Author Name: ")
        self.publisher = input("Enter Publisher: ")

    def Compute(self):
        days = int(input("Enter number of late days: "))
        fine = days * 5
        print("Fine Amount: Rs.", fine)

    def Display(self):
        print("\n--- Book Details ---")
        print("Accession Number:", self.acc_no)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Publisher:", self.publisher)


obj = Library()
obj.Read()
obj.Compute()
obj.Display()