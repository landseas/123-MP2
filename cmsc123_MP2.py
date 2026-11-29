# INITIALIZE HEAP
def initialize_heap(): 
  heap = [] # create empty list to store heap elements
  size = 0 # set initial number of elements to zero
  return heap, size

# DISPLAY
def display(heap): 
  if len(heap) == 0:
    print("Heap is empty.")
  else:
    for element in heap: # visit each element in heap
      print(element) # display current element

# INSERT
def insert(heap, value):
  heap.append(value) # add new value at end of heap

  # restore min heap property after insertion
  heapify_up(heap, len(heap) - 1)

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
