class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    # insert at the end
    def insert(self,data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return
        
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    # insert at the begining
    def start(self,data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # deleting an element
    def delete(self,key):
        current = self.head
        if current and current.data == key:
            self.head == current.next
            current = None
            return
        
        prev = None
        while current and current.data != key:
            prev = current
            current = current.next

        if current is None:
            return

        prev.next = current.next
        current = None

    # searching a value
    def search(self,value):
        current = self.head
        while current:
            if current.data == value:
                return True
            current = current.next
        return False
    
    # print the linked list
    def print(self):
        current = self.head
        while current:
            print(current.data,end = "->")
            current = current.next
        print("None")

linkedlist = LinkedList()
linkedlist.insert(10)
linkedlist.insert(20)
linkedlist.insert(30)
linkedlist.insert(40)
linkedlist.start(5)
linkedlist.print()
linkedlist.delete(20)
linkedlist.print()
a = linkedlist.search(30)
print(a)