# --- 1 HEAP ----
# INITIALIZE: Creates empty heap
def initialize_heap(): 
  heap = [] # create empty list to store heap elements
  size = 0 # set initial number of elements to zero
  return heap, size

# DISPLAY: Displays elements of heap
def display(heap): 
  if len(heap) == 0:
    print("Heap is empty.")
  else:
    for element in heap: # visit each element in heap
      print(element) # display current element

# INSERT: Adds element while maintaining heap property
def insert(heap, value):
  heap.append(value) # add new value at end of heap

  # restore min heap property after insertion
  heapify_up(heap, len(heap) - 1)

# REMOVE ROOT: Removes and returns the root element while maintaining the heap property
def remove_root(heap):
  if len(heap) == 0:
    print("Heap is empty.")
    return None

  root = heap[0] # save the root (smallest element)
  last_element = heap.pop() # remove and get last element

  if len(heap) > 0: # check if elements are still remaining
    heap[0] = last_element # move last element to root
    heapify_down(heap, 0) # restore Min Heap property

  return root # return original root

# HEAPIFY UP: Restores the heap property by moving an element toward the root (after insert)
def heapify_up(heap, index): 
  while index > 0: # continue while element is not at the root
    parent = (index - 1) // 2 # find index of its parent

    if heap[index] < heap[parent]: # check if current element is smaller than its parent
      heap[index], heap[parent] = heap[parent], heap[index] # swap their position because child is smaller

      index = parent # move to parent's position and check again

    else: 
      break # stops if Min heap property is followed

# HEAPIFY DOWN: Restores the heap property by moving an element toward the leaves (after remove root)

def heapify_down(heap, index): 
  size = len(heap): # get total number of elements\

  while True: 
    left = (2 * index) + 1 # find left child's index
    right = (2 * index) + 2 # find right child's index

    smallest = index # assume current element is the smallest

    # check if left child exists and is smaller
    if left < size and heap[left] < heap [smallest]: 
      smallest = left # left child is now the smallest

    # check if right child exists and is smaller
    if right < size and heap[right] < heap[smallest]: 
      smallest = right # right child is now the smallest

    # check if smallest element is one of the children
    if smallest != index: 
      # swap current element with smallest child
      heap[index], heap[smallest] = heap[smallest], heap[index]

      index = smallest # move down to the child's position and check again

    else:
      break # stop if current element is already in the correct position

# PEEK: Returns root element without removing it
def peek(heap): 
  if len(heap) == 0:
    print("Heap is empty.")
    return None
  return heap[0]
    


    


