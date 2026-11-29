# --- LAB 5 ---
from lab1_solution import DLLNode
class Deque:

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def __repr__(self):
        elements = []
        current = self.head

        while current is not None:
            elements.append(str(current.get_item()))
            current = current.get_next()

        return "[" + ", ".join(elements) + "]"

    def is_empty(self):
        return self.size == 0

    def insert_first(self, item):
        new_node = DLLNode(item)

        # If deque is empty
        if self.is_empty():
            self.head = new_node
            self.tail = new_node

        else:
            # Connect new node to the old first node
            new_node.set_next(self.head)
            self.head.set_prev(new_node)

            # Update head
            self.head = new_node

        self.size += 1

    def insert_last(self, item):
        new_node = DLLNode(item)

        # If deque is empty
        if self.is_empty():
            self.head = new_node
            self.tail = new_node

        else:
            # Connect new node to the old last node
            new_node.set_prev(self.tail)
            self.tail.set_next(new_node)

            # Update tail
            self.tail = new_node

        self.size += 1

    def remove_first(self):
        if self.is_empty():
            raise Exception("Deque is empty")

        # Save item before removing node
        item = self.head.get_item()

        if self.size == 1:
            self.head = None
            self.tail = None

        else:
            # Move head to the next node
            self.head = self.head.get_next()

            # The new head has no previous node
            self.head.set_prev(None)

        self.size -= 1
        return item

    def remove_last(self):
        if self.is_empty():
            raise Exception("Deque is empty")

        # Save item before removing node
        item = self.tail.get_item()

        if self.size == 1:
            self.head = None
            self.tail = None

        else:
            # Move tail to the previous node
            self.tail = self.tail.get_prev()

            # The new tail has no next node
            self.tail.set_next(None)

        self.size -= 1
        return item


# --- LAB 6 ----
from lab6_classes import Entry
from lab1_solution import DLLNode

# Parent Class
class DLLPriorityQueue: 
    
    def __init__(self): 
        self.size = 0 # initialize number of entries
        # Create two sentinel nodes
        self.head_guard = DLLNode()
        self.tail_guard = DLLNode()
        # Link sentinel nodes
        self.head_guard.set_next(self.tail_guard)
        self.tail_guard.set_prev(self.head_guard)

    def __repr__(self): 
        current = self.head_guard.get_next() # start at first node
        entries = [] # empty list to store entries as strings

        # Traverse until reaching tail guard
        while current != self.tail_guard: 
            entries.append(str(current.get_item()))
            current = current.get_next()
        return " " + ", ".join(entries) + " "

    def is_empty(self): 
        # Check if there are no more entries
        return self.size == 0

class UnsortedPQ(DLLPriorityQueue): 

    # Adds an entry to the PQ
    def insert(self, key, value): 
        # Create Entry object containing key and value
        entry = Entry(key, value)
        # Put Entry inside DLLNode
        new_node = DLLNode(entry)
        # Get last node to insert new node at the end
        last_node = self.tail_guard.get_prev()

        # Link new node between last node and tail guard
        new_node.set_prev(last_node)
        new_node.set_next(self.tail_guard)
        last_node.set_next(new_node)
        self.tail_guard.set_prev(new_node)

        # Increase size
        self.size += 1
    
    # Finds node with smallest key
    def find_min_node(self): 
        # Check if PQ is empty
        if self.is_empty(): 
            raise Exception("Empty PQ: cannot find min")

        # Starts at first node
        current = self.head_guard.get_next()

        # Assume first node has the smallest key
        min_node = current

        # Traverse and compare
        while current != self.tail_guard: 
            if current.get_item().key < min_node.get_item().key: 
                min_node = current
            
            current = current.get_next()

        # Returns node with smallest Entry
        return min_node

    # Return and remove entry with smallest key
    def remove_min(self):
        # Check if PQ is empty
        if self.is_empty(): 
            raise Exception("Empty PQ: cannot remove min")
        
        # Find node with smallest key
        min_node = self.find_min_node()

        # Get nodes before and after min_node
        previous_node = min_node.get_prev()
        next_node = min_node.get_next()

        # Connect neighboring nodes
        previous_node.set_next(next_node)
        next_node.set_prev(previous_node)

        # Deecrease size
        self.size -= 1

        return min_node.get_item()

    # Return entry with smallest key without removing it
    def min(self): 
        # Check if PQ is empty
        if self.is_empty(): 
            raise Exception("Empty PQ: no min")

        # Find node with the smallest key
        min_node = self.find_min_node()

        return min_node.get_item()

class SortedPQ(DLLPriorityQueue): 
    # Inserts entry in its corrected sorted position
    def insert(self, key, value):

        # Create Entry and DLLNode
        entry = Entry(key, value)
        new_node = DLLNode(entry)

        # Start at the first node
        current = self.head_guard.get_next()

        # Find correct position based on the key
        while current != self.tail_guard:
            if current.get_item().key > key: 
                break

            current = current.get_next()

        # Get node before insertion position
        previous_node = current.get_prev()

        # Connect new node
        new_node.set_prev(previous_node)
        new_node.set_next(current)

        previous_node.set_next(new_node)
        current.set_prev(new_node)

        # Increase size
        self.size += 1

    def remove_min(self): 
        if self.is_empty(): 
            raise Exception("Empty PQ: cannot remove min")
        
        # Get first node
        min_node = self.head_guard.get_next()

        # Get node after minimum
        next_node = min_node.get_next()

        # Connect head_guard to next node
        self.head_guard.set_next(next_node)
        next_node.set_prev(self.head_guard)

        # Decrease size
        self.size -= 1
 
        return min_node.get_item()

    def min(self): 
        if self.is_empty(): 
            raise Exception("Empty PQ: no min")

        # Return Entry of first Node
        return self.head_guard.get_next().get_item()


# --- LAB 7 ---
from lab1_solution 		import Array, DLLNode
from classes 	import Entry

class DLLMap:
	def __init__(self):
		# NOTE: DO NOT EDIT THIS CODE
		# constructor: set properties head_guard, tail_guard, size
		# link head_guard and tail_guard to each other using set_next() and set_prev()
		self.size = 0
		self.head_guard = DLLNode(None)
		self.tail_guard = DLLNode(None)
		self.head_guard.set_next(self.tail_guard)
		self.tail_guard.set_prev(self.head_guard)

	def __repr__(self):
		# NOTE: DO NOT EDIT THIS CODE
		# string representation of DLLMap object
		display = []
		node = self.head_guard.get_next()
		while node != self.tail_guard:
			display.append(str(node.get_item()))
			node = node.get_next()
		display = ', '.join(display)
		display = '{' + display + '}'
		return display

	def is_empty(self):
		# NOTE: DO NOT EDIT THIS CODE
		# check if map is empty
		return self.size == 0

	def find_node(self,key):
		# start at first node
		node = self.head_guard.get_next()

		# traverse list until tail guard is reached
		while node != self.tail_guard:
			# each node contains an Entry, check if Entry's key matches the given key
			if node.get_item().key == key:
				# return node if key is found
				return node

			# move to next node
			node = node.get_next()
		# if key is not found, return tail guard
		return self.tail_guard

	def get(self,key):
		# search for node containing the given key
		node = self.find_node(key)

		# if returned node is tail guard, it means the key doesnt exist
		if node == self.tail_guard:
			return None

		# if key found, return value inside the Entry
		return node.get_item().value

	def put(self,key,value):
		# check if key already exists in the map
		node = self.find_node(key)

		if node != self.tail_guard:
			# if key already exists, save its old value
			old_value = node.get_item().value
			# replace old Entry with new Entry
			node.set_item(Entry(key,value))
			# return value that was replaced
			return old_value

		# if key doesnt exist, create new Entry
		# get last node
		last = self.tail_guard.get_prev()

		# create new node containing Entry
		# its previous node is last, its next node is tail guard
		new_node = DLLNode(Entry(key,value),last,self.tail_guard)

		# connect previous last node to new node
		last.set_next(new_node)

		# connect tail guard back to new node
		self.tail_guard.set_prev(new_node)

		# increase number of entries
		self.size += 1

		# return None because there was no old value to replace
		return None

	def remove(self,key):
		# search for node containing the given key
		node = self.find_node(key)
		# if key doesnt exist, theres nothing to remove
		if node == self.tail_guard:
			return None
		# save value before removing the node
		old_value = node.get_item().value

		# get node before and after the node we want to remove
		prev_node = node.get_prev()
		next_node = node.get_next()

		# connect previous node directly to next node
		prev_node.set_next(next_node)
		next_node.set_prev(prev_node)

		# disconnect removed node from linked list
		node.set_prev(None)
		node.set_next(None)

		# decrease numbe of entries
		self.size -= 1

		# return old value that was removed
		return old_value

	def keys(self):
		# start at first node
		node = self.head_guard.get_next()

		# visit every node until tail guard
		while node != self.tail_guard:
			# yield returns the current Entry's key one at a time
			yield node.get_item().key

			# move to next node
			node = node.get_next()

	def values(self):
		# start at first node
		node = self.head_guard.get_next()

		while node != self.tail_guard:
			# return the current Entry's value, one at a time
			yield node.get_item().value

			# move to next node
			node = node.get_next()

	def entries(self):
		# start at first node
		node = self.head_guard.get_next()

		while node != self.tail_guard:
			# return entire Entry (both key and value)
			yield node.get_item()
			# move to next node
			node = node.get_next()

class ArrayDictionary:
	def __init__(self,capacity=50):
		# NOTE: DO NOT EDIT THIS CODE
		# constructor param: array capacity 
		# example: d = ArrayDictionary(20)
		# set properties: array, size
		self.array = Array(capacity)
		self.size = 0

	def __repr__(self):
		# NOTE: DO NOT EDIT THIS CODE
		# string representation of ArrayDictionary object
		display = ', '.join(str(self.array[i]) for i in range(self.size))
		display = '{' + display + '}'
		return display

	def is_empty(self):
		# NOTE: DO NOT EDIT THIS CODE
		# check if dictionary is empty
		return self.size == 0

	def insert(self,key,value):
		# create new Entry containing the given key and value
		new_entry = Entry(key,value)

		# assume new entry will be placed at the end
		# self.size is also the index of the next available position
		pos = self.size

		# search from right to left to find last entry that has the same key
		for i in range(self.size - 1, -1, -1):
			if self.array[i].key == key:

				# if the key already exists, insert new entry right after that entry
				pos = i + 1
				break

		# move entries one position to the right
		# to create an empty space, at the insertion position
		for i in range(self.size, pos, -1):
			self.array[i] = self.array[i-1]

		# place new Entry in the correct position
		self.array[pos] = new_entry

		# increase number of Entries
		self.size += 1

		# return new Entry
		return new_entry
		
	def remove(self,entry):
		# search for the exact Entry in the array
		for i in range(self.size):

			# check if current Entry matches the one to remove
			if self.array[i] == entry:

				# shift all entries after it one position to the left
				# to fill the empty space left by removed entry
				for j in range(i, self.size - 1):
					self.array[j] = self.array[j+1]

				# clear last position because it is now unused
				self.array[self.size - 1] = None

				# decrease number of entries
				self.size -= 1

				# stop because Entry has already been removed
				return

	def find(self,key):
		# search through all existing entries
		for i in range(self.size):
			# check if current Entry has the given key
			if self.array[i].key == key:
				# return Entry if key is found
				return self.array[i]
		# return None if no matching key exists
		return None
		
	def find_all(self,key):
		# search through all existing entries
		for i in range(self.size):

			# check if current Entry has the given key
			if self.array[i].key == key:

				# return every matching Entry one at a time
				yield self.array[i]

	def entries(self):
		# go through all existing positions in the array
		for i in range(self.size):
			
			# return each Entry one at time
			yield self.array[i]


# --- LAB 8 ---
from lab1_solution import Array, SLLNode

# --- ENTRY CLASS ---
# Stores a key-value pair. Both HashTableSC and HashTableLP use Entry objects.
# Both HashTableSC and HashTableLP use Entry objects
class Entry:

    def __init__(self, key=None, value=None):
        # store the key and its corresponding value.
        self.key = key
        self.value = value

    def __repr__(self):
        # return Entry
        return '(%s: %s)' % (str(self.key), str(self.value))

    def get_key(self):
        # return the key stored in this Entry
        return self.key

    def get_value(self):
        # return the value associated with this key
        return self.value

    def set_value(self, value):
        # replace the current value with a new value, key is unchanged
        self.value = value

# --- HASH FUNCTIONS ---
# Converts a string key into an integer
def hash(key):
    total = 0 # initialize hash code

    # go through each char in the key
    for char in key:
        # multiply current total by 31, then add character's unicode value
        # ord(char) converts character into integer
        total = total * 31 + ord(char)
    return total # return completed has code

# Converts hash code into valid array index
def compress(hash_code, slots):
    return hash_code % slots # modulo ensures result is between 0 and slots -1

# Combines hash function and compression functions
# Returns final index where the key should be stored
def hash_index(key, slots):
    # generate first the hash code from the key then compress into valid array index
    return compress(hash(key), slots)


# --- HASH TABLE - SEPARATE CHAINING ---
class HashTableSC:

    def __init__(self, slots=10):
        if slots <= 0: # check if valid: hash table must have atleast one slot
            raise ValueError("Number of slots must be positive")

        self.slots = slots # max number of array slots
        self.table = Array(slots) # create Array to store SLLNode chains
        self.size = 0 # number of key-value pairs currently stored

    def __repr__(self):
        result = [] # stores string representation of each array slot

        for i in range(self.slots): # traverse every index in hash tble
            current = self.table[i] # gets first node at current index
            chain = [] # stores entries in this linked list

            # traverse linked list until no more nodes
            while current is not None:
                entry = current.get_item()  # get Entry object inside node
                chain.append(str(entry)) # convert Entry to string

                current = current.get_next() # move to next node

            if len(chain) == 0: # check current slot has no entries
                result.append("None")
            else:
                result.append(" -> ".join(chain)) # join all entries using arrow to show linked list

        # sisplay each index together with its corresponding entries
        return "\n".join(
            str(i) + ": " + result[i]
            for i in range(self.slots)
        )

    def get(self, key):
        index = hash_index(key, self.slots) # calculate array index where the key should be stored
        current = self.table[index] # get first node in linked list at that index

        # case 1: slot emoty. if the slot is empty, key does not exist
        if current is None:
            return None

        # traverse linked list to search for the key
        while current is not None:
            entry = current.get_item() # get Entry object in current node
            if entry.key == key: # check if the key matches
                return entry.value
            current = current.get_next()

        return None # case 2: key was not found

    def put(self, key, value):
        index = hash_index(key, self.slots) # calculate array index for given key
        current = self.table[index] # get first node at calculated index
        
        if current is None: # case 1: slot is empty
            entry = Entry(key, value) # create new Entry object containing key and value
            new_node = SLLNode(entry) # create SLLNode that stores Entry object
            self.table[index] = new_node # place new node in empty array slot
            self.size += 1 # increase number of entries in hash table
            return None # no prev value exists because this is a new key

        previous = None # to keep track of the node before current node

        # case 2 and 3: traverse existing linked list
        while current is not None:
            entry = current.get_item() # get Entry object inside current node
            if entry.key == key:  # case 2: key already exists in the chain
                old_value = entry.value # save old value before overwriting it
                entry.value = value # update Entry with new value
                return old_value # size doesnt increase because no new key was added

            previous = current # move previous to current node
            current = current.get_next() # move current to next node

        # case 3: key does not exist
        new_entry = Entry(key, value) # create new Entry object
        new_node = SLLNode(new_entry) # create new node containing Entry
        previous.set_next(new_node) # connect last node to new node
        self.size += 1 # increase number of entries
        return None # this is a new key

    def remove(self, key):
        index = hash_index(key, self.slots) # calculate array index of given key
        current = self.table[index] # start at first node of linked list
        previous = None # tracks previous node

        # traverse the linked list to find key
        while current is not None:
            entry = current.get_item() # get Entry object stored in current node

            if entry.key == key:  # check if the key matches
                old_value = entry.value # save value before removing entry

                # case 1: the matching node is the first node
                if previous is None:
                    self.table[index] = current.get_next() 

                # case 2: the matching node is after the first node
                else:
                    previous.set_next(current.get_next())
                current.set_next(None) # disconnect removed node
                self.size -= 1 # decrease number of entries in hash table
                return old_value

            previous = current
            current = current.get_next()

        # key does not exist in linked list
        return None

    def keys(self):
        for i in range(self.slots): # traverse every index in hash table
            current = self.table[i] # get first node at current index

            while current is not None: # traverse linked list at this index
                entry = current.get_item() # get Entry object inside current node
                yield entry.key # yield only the key of the Entry
                current = current.get_next() # move to next node

    def values(self):

        for i in range(self.slots): # traverse every index in hash table
            current = self.table[i] # get first node at current index
            while current is not None: # traverse linked list at this index
                entry = current.get_item() # get Entry object inside current node
                yield entry.value # yield only the value of Entry
                current = current.get_next()

    def entries(self):

        for i in range(self.slots): # traverse every index in the hash table
            current = self.table[i] # get first node at current index

            while current is not None: # traverse linked list
                entry = current.get_item() # get Entry object inside current node
                yield entry # yield entire Entry object ( key and value)
                current = current.get_next() 


# --- HASH TABLE - LINEAR PROBING ---
class HashTableLP:

    def __init__(self, slots=10):

        if slots <= 0: # check ifnumber of slots is available
            raise ValueError("Number of slots must be positive")

        self.slots = slots # max number of array slots
        self.table = Array(slots) # create an Array to store Entry objects
        self.size = 0 # # number of key-value pairs currently stored

        # special marker for deleted entries
        # this is different from None, None means that the slot has never been occupied
        self.DELETED = object()


    def __repr__(self):
        result = []
        for i in range(self.slots):
            entry = self.table[i]
            if entry is None: # check if slot is empty
                result.append("None")
            elif entry is self.DELETED: # check if slot contains a deleted marker
                result.append("DELETED")
            else: # the slot contains an Entry object
                result.append(str(entry)) 
        return "\n".join(
            str(i) + ": " + result[i]
            for i in range(self.slots)
        )

    def get(self, key):
        index = hash_index(key, self.slots) # calculate starting index for given key
        checked = 0  # count how many slots have been checked

        while checked < self.slots: # continue searching while there are still unchecked slots
            entry = self.table[index]

            # case 1: slot is empty
            # an unused slot means the key cannot be found farther along the probe sequence
            if entry is None:
                return None

            # case 2: slot contains deleted marker
            # skip deleted slots and continue searching
            if entry is not self.DELETED:
                if entry.key == key: # check if current Entry has the requested key
                    return entry.value # return value associated with the key

            # move to the next slot, modulo allows wrap around
            index = (index + 1) % self.slots
            checked += 1 # increase number of checked slots
        return None # key not found after checking entire table

    def put(self, key, value):

        index = hash_index(key, self.slots) # calculate starting index for the given key
        checked = 0 # count how many slots have already been checked
        # stores index of the first deleted slot encountered
        # slot can be reused if the key doesnt already exist
        first_deleted = None 

        # search for an existing key or an available slot
        while checked < self.slots:
            entry = self.table[index] # get Entry object at current index

            # case 1: the slot contains a deleted marker
            if entry is self.DELETED:
                if first_deleted is None: # remember the first deleted slot
                    first_deleted = index

            # case 2: slot is empty
            elif entry is None:
                # reuse a previously deleted slot if available
                if first_deleted is not None:
                    index = first_deleted
                new_entry = Entry(key, value)
                self.table[index] = new_entry # store new Entry in the available array slot
                self.size += 1
                return None

            # case 3: slot contains an existing Entry
            else:
                if entry.key == key:
                    old_value = entry.value
                    entry.value = value # overwrite old vlaue with new value
                    return old_value

            # move to the next slot
            index = (index + 1) % self.slots
            checked += 1 # increase number of checked slots

        # the table may have deleted slots but no empty slots
        if first_deleted is not None:
            self.table[first_deleted] = Entry(key, value) # insert new Entry into first deleted slot
            self.size += 1
            return None
        # no available slot
        raise OverflowError("Hash table is full")

    def remove(self, key):
        index = hash_index(key, self.slots) # calculate starting index for given key
        checked = 0 # count how many slots hav already been checked
        while checked < self.slots: # search for key using linear probing
            entry = self.table[index] 

            # empty slot means key does not exist
            if entry is None:
                return None
            # skip deleted slots
            if entry is not self.DELETED:
                if entry.key == key:
                    old_value = entry.value
                    # mark the slot as deleted instead of None
                    # this allows searches to continue through this set
                    self.table[index] = self.DELETED
                    self.size -= 1
                    return old_value
            # continue probing
            index = (index + 1) % self.slots
            checked += 1
        return None

    def keys(self):
        for i in range(self.slots): # traverse every index in hash table
            entry = self.table[i] # get Entry object at current index
            # check if slots contain valid Entry. skip empty and deleted slots
            if entry is not None and entry is not self.DELETED:
                yield entry.key # yield only the key of Entry

    def values(self):
        for i in range(self.slots):
            entry = self.table[i] 
            if entry is not None and entry is not self.DELETED:
                yield entry.value # yield only the value of Entry

    def entries(self):
        for i in range(self.slots):
            entry = self.table[i]
            if entry is not None and entry is not self.DELETED:
                yield entry # yield the entire Entry object (key and value)



