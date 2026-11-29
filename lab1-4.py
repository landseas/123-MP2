# --- LAB 1 ----
from operator import index

#-------------------------------------------- ARRAY ---------------------------------------------------------#
class Array:
	def __init__(self,capacity):
		# NOTE: DO NOT EDIT THIS CODE
		# __init__ method: constructor
		# called when creating new Array objects
		# example: a = Array(10), where capacity = 10
		self.capacity = capacity 
		self.items = []
		for i in range(capacity):		# initialize array with None items
			self.items.append(None)

	def __repr__(self):
		# NOTE: DO NOT EDIT THIS CODE
		# string representation of Array object
		# convert all items to string: 	str(x) for x in self.items
		# use a comma to separate them: ', '.join(...)
		display = ', '.join(str(x) for x in self.items)
		return '[' + display + ']' # wrap with [ ] to look like an array

	def __getitem__(self,index):
    		
		min_index = 0	#setting a minimum index to be used for the condition
		
		'''
		if index is out-of-bounds(less than min_index or greater than/equal to capacity)
		raise an error, else get value of item
		'''
		if (index < min_index or index >= self.capacity):	
			raise IndexError('Array.get: Index out of bounds')	
		return self.items[index]

	def __setitem__(self,index,item):

		min_index = 0 # setting a minimum index to be used for the condition

		''' 
		If index is out-of-bounds(less than min_index or greater than/equal to capacity)
		raise an error else, set value of item
		'''
		if (index < min_index or index >= self.capacity): 
			raise IndexError('Array.set: Index out of bounds')
		self.items[index] = item


	def expand(self,new_capacity):
		
		# New bigger array
		new_self = []

		# For loop to reassign the elements in the old array into the new array
		for i in range (new_capacity): 
			if i < self.capacity:
				new_self.append(self.items[i])
			else:
				new_self.append(None)		# append an empty element to fill the remaining slot of the new array with new capacity 

		# Updating self.items and self.capacity 
		self.items, self.capacity = new_self, new_capacity
		
#--------------------------------------------SLL NODE---------------------------------------------------------#
class SLLNode:
	def __init__(self,item=None,next_node=None):
		# NOTE: DO NOT EDIT THIS CODE
		# __init__ method: constructor
		# called when creating new SLLNode objects
		# item and next_node are optional parameters; if not set, use None
		self.item = item 
		self.next = next_node

	def __repr__(self):
		# NOTE: DO NOT EDIT THIS CODE
		# string representation of SLLNode object
		return '<SLLNode: %s>' % str(self.item)

	# Getter and Setter Methods
	# Use self.item and self.next

	def get_item(self):
    	# Get value of self.item
		return self.item 

	def set_item(self,item):
		# To set value of set.item
		self.item = item

	def get_next(self):
		# Get value of self.item
		return self.next

	def set_next(self,next_node):
		# To set value of set.next
		self.next = next_node

#--------------------------------------------DLL NODE---------------------------------------------------------#
class DLLNode:
	def __init__(self,item=None,prev_node=None,next_node=None):
		# __init__ method: constructor
		# called when creating new SLLNode objects
		# item, prev_node, next_node are optional parameters; if not set, use None
		self.item = item 
		self.prev = prev_node
		self.next = next_node

	def __repr__(self):
		# string representation of DLLNode object
		return '<DLLNode: %s>' % str(self.item)

	# Getter and Setter Methods
	# Use self.item, self.prev, and self.next

	def get_item(self):
		# Get value of self.item
		return self.item

	def set_item(self,item):
		# To set value of self.item
		self.item = item

	def get_prev(self):
		# Get value of self.prev
		return self.prev

	def set_prev(self,prev_node):
		# To set value of self.prev to prev_node
		self.prev = prev_node

	def get_next(self):
		# Get value of self.next
		return self.next

	def set_next(self,next_node):
		# To set value of self.next to next_node
		self.next = next_node

# --- LAB 2 ---
from lab1_solution import Array, SLLNode

class ArrayStack: 

    # creates empty stack using an Array
    def __init__(self, capacity = 10): # set default capacity to 10
        self.array = Array(capacity) # array that stores the stack elements
        self.size = 0 # number of elements currently in the stack

    # displays the stack from top to botton
    def __repr__(self): 
        # get all elements currently stored in the array
        elements = [str(self.array[x]) for x in range(self.size)]
        # reverses order of elements, so the top of stack is displayed first
        elements.reverse()
        return 'top[' + ', '.join(elements) +']'

    # checks if stack has no elements
    def is_empty(self): 
        return self.size == 0 

    # add item to the top of the stack
    def push(self, item): 

        # checks if the array is already full
        if self.size == self.array.capacity: 
            # increase its capacity
            self.array.expand(max(1, 2 * self.array.capacity))
        
        # store new item at the end of array/next available position
        self.array[self.size] = item
        # update size property
        self.size += 1

    # remove and returns the top item
    def pop(self): 
        # cannot remove anything if stack is empty
        if self.is_empty(): 
            raise Exception("Empty stack: cannot pop.")
        
        # get item at the top
        item = self.array[self.size - 1]
        
        # remove item from the top
        self.array[self.size - 1] = None

        # update size property
        self.size -= 1
        return item

    # returns top item without removing it
    def top(self): 
        if self.is_empty(): 
            raise Exception("Empty stack: cannot pop.")
        # top item is located at size - 1
        return self.array[self.size - 1]

# create empty stack using array
stack = ArrayStack()

class SLLStack: 

    # creates empty stack using SLL
    def __init__(self): 
        self.top_node = None # points to the node at the top of the stack
        self.size  = 0 # number of elements in the stack

    # displays stack from top to bottom
    def __repr__(self): 
        display = [] # empty list to temporarily store elements
        current = self.top_node  # start at top node
        # continue until there are no more nodes
        while current is not None: 
            # add current node's item to the display
            display.append(str(current.get_item()))
            # move to the next node
            current = current.get_next()
        return 'top' + ','.join('<' + x + '>' for x in display)
    
    # checks if stack is empty
    def is_empty(self): 
        return self.size == 0

    # add new item at the top of the stack
    def push(self, item): 
        # create new node containing the item
        new_node = SLLNode(item)
        # connect new node to old top node
        new_node.set_next(self.top_node)
        # make the new node the new top node
        self.top_node = new_node
        # increase size
        self.size += 1

    # removes and returns the top item
    def pop(self): 
        # check if empty
        if self.is_empty(): 
            raise Exception("Empty stack: cannot pop")
        # store the current top node
        old_top = self.top_node
        # get the item stored in the top node
        item = old_top.get_item()
        # move the top to the next node
        self.top_node = old_top.get_next()
        # disconnect the old top node
        old_top.set_next(None)
        # decrease size
        self.size -= 1
        # return removed item
        return item
    
    # return top item without removing it
    def top(self): 
        if self.is_empty(): 
            raise Exception("Empty stack: no top.")
        # return item stored in top node
        return self.top_node.get_item()

# --- LAB 3 ---
from lab1_solution import Array, SLLNode


class ArrayQueue:

    # creates an empty queue using an Array
    def __init__(self, capacity=10):
        self.array = Array(capacity)
        self.size = 0

    # displays the queue 
    def __repr__(self):
        elements = [str(self.array[x]) for x in range(self.size)]
        return 'front[' + ', '.join(elements) + ']rear'

    # checks if queue is empty
    def is_empty(self):
        return self.size == 0

    # adds an item to the back of the queue
    def enqueue(self, item):

        # check if array is full
        if self.size == self.array.capacity:

            # double the capacity
            self.array = (2 * self.array.capacity)

        # put new item at the next available position
        self.array[self.size] = item

        # increase size
        self.size += 1

    # removes and returns the front item
    def dequeue(self):

        # cannot remove if queue is empty
        if self.is_empty():
            raise Exception("Empty queue: cannot dequeue.")

        # get the item at the front
        item = self.array[0]

        # move every item one position to the left
        for i in range(1, self.size):
            self.array[i - 1] = self.array[i]

        # remove the duplicate last item
        self.array[self.size - 1] = None

        # decrease size
        self.size -= 1

        # return removed item
        return item

    # returns the front item without removing it
    def front(self):

        if self.is_empty():
            raise Exception("Empty queue: no front.")

        return self.array[0]

class SLLQueue: 

    # create an empty queue
    def __init__(self): 
        self.head_node = None
        self.tail_node = None
        self.size = 0

    # display queue from head to tail
    def __repr__(self): 
        display = [] # create an empty list

        current = self.head_node # starts at head node

        while current is not None: 
            display.append(str(current.get_item()))
            current = current.get_next()

        return 'front<' + ', '.join(display) +'>'

    # checks if queue is empty
    def is_empty(self): 
        return self.size == 0

    # adds item to the tail
    def enqueue(self, item): 

        # create new node
        new_node = SLLNode(item)

        if self.is_empty(): 

            # new node becomes both tail and head
            self.head_node = new_node
            self.tail_node = new_node

        else: 

            # connect old tail to new node
            self.tail_node.set_next(new_node)

            # assign new_node as tail
            self.tail_node = new_node

        #increase size
        self.size += 1

    # remove and return item at the head
    def dequeue(self): 

        if self.is_empty(): 
            raise Exception("Empty queue: cannot dequeue.")

        # get item in head node and store it in item
        item = self.head_node.get_item()

        # we set self.head_node as old head
        old_head = self.head_node

        # get next node and assign it as head_node
        self.head_node = self.head_node.get_next()

        # disconnect old head
        old_head.set_next(None)

        self.size -= 1

        # if queue is now empty
        if self.size == 0: 
            self.tail_node = None

        return item

    def front(self): 

        if self.is_empty(): 
            raise Exception("Empty queue: no front.")

        return self.head_node.get_item()

# --- LAB 4.1 ---
from lab1_solution import Array

class ArrayQueue: 

    def __init__(self, capacity = 10):
        self.array = Array(capacity)
        self.front_index = 0  # index of the first item
        self.back_index = 0  # index where the next item will be inserted

    # display queue
    def __repr__(self): 
        return f"{self.array} front_index: {self.front_index}, back_index: {self.back_index}"

    # checks if empty
    def is_empty(self): 
        # if both indices are equal, there are no items in the queue
        return self.front_index == self.back_index

    # count items currently in the queue
    def size(self): 
        # Case 1: Normal: (ex: [A, B, C, _, _])
        if self.front_index <= self.back_index: 
            return self.back_index - self.front_index
        # Case 2: Wrap around: (ex: [E, F, _, _, D])
        # if self.back_index < self.front_index: 
        return self.array.capacity - self.front_index + self.back_index
    
    # add item to the back
    def enqueue(self, item): 
        # if one empty slot left
        if self.size() == self.array.capacity - 1: 
            # save number of items before resizing
            count = self.size()
            # create a bigger array with 2x capacity
            bigger = Array(self.array.capacity * 2)

            if self.front_index <= self.back_index: 
                # Case 1
                for i in range(count): 
                    #  copies each item into the bigger new array
                    bigger[i] = self.array[self.front_index + i]

            else:
                # Case 2
                # copy items from front_index to the end
                first_part = self.array.capacity - self.front_index
                
                # copy first part into bigger array
                for i in range(first_part):
                    bigger[i] = self.array[self.front_index + i]

                # copy items from index 0 to back-index - 1
                for i in range(self.back_index): 
                    # placed after items copied in the first part
                    bigger[first_part + i] = self.array[i]

            # replace old array with bigger array
            self.array = bigger

            # reset indices, array now starts at index 0
            self.front_index = 0

            # back_index points to the next empty position
            self.back_index = count

        # insert the new item
        self.array[self.back_index] = item

        # move back_index forward
        self.back_index += 1  

        # wrap around if back_index exceeds the limit
        if self.back_index == self.array.capacity: 
            self.back_index = 0

    # remove item at front
    def dequeue(self): 
        if self.is_empty():
            raise Exception("Empty queue: cannot dequeue")

        # save front item
        item = self.array[self.front_index]

        # remove front item
        self.array[self.front_index] = None

        # move front_index forward
        self.front_index += 1

        # Wrap around if front_index exceeds the limit
        if self.front_index == self.array.capacity:
            self.front_index = 0

        # reset both indices if the queue becomes empty
        if self.is_empty():
            self.front_index = 0
            self.back_index = 0

        # return the removed item
        return item

    # returns front item without removing
    def front(self): 
        if self.is_empty(): 
            raise Exception("Empty queue: no front")
        
        return self.array[self.front_index]


# --- LAB 4.2 ---
from lab1_solution import DLLNode

class Deque: 

    def __init__(self): 
        # two guard nodes that mark start and end of deque
        self.head_guard = DLLNode(None)
        self.tail_guard = DLLNode(None)

        # connect two guard nodes
        # initially, the deque is empty
        self.head_guard.set_next(self.tail_guard)
        self.tail_guard.set_prev(self.head_guard)

        # to count the items in deque
        self.size = 0

    def __repr__(self): 
        elements = [] # empty list to store items for display
        current = self.head_guard.get_next() # start node after the head_guard

        # continue until tail guard is reached
        while current != self.tail_guard: 
            elements.append(str(current.get_item()))
            current = current.get_next()

        return "[" + ", ".join(elements) + "]"

    def is_empty(self): 
        return self.size == 0

    def insert_first(self, item):
        # get the current first node 
        first_node = self.head_guard.get_next()
        # create a new node 
        new_node = DLLNode(item)

        # connect head guard to new node
        self.head_guard.set_next(new_node)
        new_node.set_prev(self.head_guard)
        # connect new node to previous first node
        new_node.set_next(first_node)
        first_node.set_prev(new_node)

        self.size += 1
    
    def insert_last(self, item): 
        # get the current last node
        last_node = self.tail_guard.get_prev()

        # create a new node 
        new_node = DLLNode(item)

        # connect previous last node to new node
        last_node.set_next(new_node)
        new_node.set_prev(last_node)
        # connect new node to tail guard
        new_node.set_next(self.tail_guard)
        self.tail_guard.set_prev(new_node)

        self.size += 1

    def remove_first(self): 
        # check if no items to remove
        if self.is_empty(): 
            raise Exception("Deque is empty")

        # get current first node
        first_node = self.head_guard.get_next()
        # get node after first node
        second_node = first_node.get_next()

        # connect head guard to second node
        self.head_guard.set_next(second_node)
        second_node.set_prev(self.head_guard)

        first_node.set_next(None)
        first_node.set_prev(None)

        self.size -= 1

        return first_node.get_item()

    def remove_last(self): 
        if self.is_empty(): 
            raise Exception("Deque is empty")

        # get current last node
        last_node = self.tail_guard.get_prev()
        # get node before last node
        second_last_node = last_node.get_prev()

        # connect tail guard to second last node
        second_last_node.set_next(self.tail_guard)
        self.tail_guard.set_prev(second_last_node)

        last_node.set_next(None)
        last_node.set_next(None)
        
        self.size -= 1

        return last_node.get_item()


    def first(self): 
        # check if deque is empty
        if self.is_empty(): 
            raise Exception("Deque is empty")

        return self.head_guard.get_next().get_item()

    def last(self): 
        # return item at front of deque
        if self.is_empty(): 
            raise Exception("Deque is empty")

        # retrn item at back of deque
        return self.tail_guard.get_prev().get_item()

