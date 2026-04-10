class Booknode:
    def __init__(self,title,author,id):
        self.title=title
        self.author=author
        self.id=id
        self.next=None
        self.available=True
class Reservation:
    def __init__(self):
        self.que=[]

    def enque(self,member):
        self.que.append(member)
    def deque(self):
        if self.que:
            return self.que.pop(0)
        return None
    def show(self):
        print("Reservation Queue: ",self.que)


class Book:
    def __init__(self):
        self.head=None

    def add(self, title, author, id):
        new_book = Booknode(title, author, id)
        if self.head is None:
            self.head = new_book
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_book


    def display(self):
        if self.head is None:
            print("Library is empty")
            return
        current=self.head
        while current:
            if current.available:
                status="Available"
            else:
                status="Not available"
            print(f"{current.title}-{current.author}-{current.id}-{status}")
            current=current.next
    
    def insertion_sort(self):
        sorted_head=None
        current=self.head
        while current:
            next_node=current.next
            if sorted_head is None or current.title.lower()<sorted_head.title.lower():
                current.next=sorted_head
                sorted_head=current
            else:
                sorted_current=sorted_head
                while sorted_current.next and sorted_current.next.title.lower()<current.title.lower():
                    sorted_current=sorted_current.next
                current.next=sorted_current.next
                sorted_current.next=current
            current=next_node
        self.head=sorted_head


    def search(self,target):
        current=self.head
        while current:
            if current.title.lower()==target.lower() or current.id.lower()==target.lower():
                print ("Found")
                return current
            current=current.next
        print("Not found")
        return None
    
    def remove(self,target):
        current = self.head
        prev = None
        while current:
            if current.title.lower()==target.lower() or current.id.lower()==target.lower():
                if prev is None:
                    self.head=current.next
                else:
                    prev.next=current.next
                print("Removed")
                return
            prev=current
            current=current.next
        print("Not found to remove")


class Library:
    def __init__(self):
        self.books=Book()
        self.members=[]
        self.reservations=Reservation()


    def add_member(self,name):
        if name not in self.members:
            self.members.append(name)
            print("Member added")
        else:
            print("Member already have")

    def borrow(self,member,target):
        if member not in self.members:
            print("member not found add member")
            return
        book=self.books.search(target)
        if not book:
            print("Not found")
            return
        if book.available:
            print(f"{book.title} borrowed successfully by {member}")
            book.available=False
        else:
            print(f"{book.title} not available. added to reservation queue")
            self.reservations.enque(member)

    def returnn(self,target):
        book=self.books.search(target)
        if not book.available:
            print(f"{book.title} returned successfully")
            book.available=True
            nextone=self.reservations.deque()
            if nextone:
                print(f"Book reserved by {nextone}")
            else:
                print(f"{book.title} was not borrowed")


#Main
librarydin=Library()

while True:
    print("\n")
    print("1 Add Book")
    print("2 Display Books")
    print("3 Search Book")
    print("4 Sort Books")
    print("5 Add Member")
    print("6 Borrow Book")
    print("7 Return Book")
    print("8 Remove Book")
    print("9 Show Reservations")
    print("0 Exit")

    choice=input("Choose ")

    if choice=="1":
        title=input("Title ")
        author=input("Author ")
        id=input("ID ")
        librarydin.books.add(title,author,id)

    elif choice=="2":
        librarydin.books.display()

    elif choice=="3":
        target=input("title or ID ")
        book=librarydin.books.search(target)

    elif choice=="4":
        librarydin.books.insertion_sort()
        print("Books sorted alphabetically")
        librarydin.books.display()

    elif choice=="5":
        name=input("Member name ")
        librarydin.add_member(name)

    elif choice=="6":
        member=input("Member name ")
        target= input("title or ID ")
        librarydin.borrow(member,target)

    elif choice=="7":
        target=input("title or ID ")
        librarydin.returnn(target)

    elif choice=="8":
        target= input("title or ID ")
        librarydin.books.remove(target)

    elif choice=="9":
        librarydin.reservations.show()

    elif choice=="0":
        print("Exiting bye")
        break

    else:
        print("Invalid choice")

