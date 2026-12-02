# --- 1 HEAP Using Array ADT ----

# INITIALIZE: Creates empty heap
def initialize_heap():
  heap = Array(10) # create array
  size = 0  # set number of elements to zero
  return heap, size

# DISPLAY: Displays all elements currently in the heap
def display (heap, size): 
  if size == 0: 
    print("Heap is empty.")

  else: 
    for i = 0 to size -1:
      print(heap[i])

# INSERT: Adds an element while maintaining the Min Heap property
def insert(heap, size, value): 
  if size == heap.capacity:
    # double array capacity
    heap.expand(heap.capacity * 2)

  # insert new value at next available position
  heap[size] = value
  size = size + 1

  # restore Min Heap property  
  heapify_up(heap, size - 1)

  return size

  # --- REMOVE ROOT: Removes and returns the smallest element
  def remove_root(heap, size): 
    if size == 0: 
      print("Heap is empty.")
      return None, size

    # save root element
    root = heap[0]

    # get last element
    last_element = heap[size - 1]

    # remove last element
    heap[size - 1] = None
    size = size - 1

    if size > 0: 
      # move last element to the root
      heap[0] = last_element

      # restore Min Heap property
      heapify_down(heap, size, 0)

    return root, size

# --- HEAPIFY UP: Moves an element toward the root to restore the Min Heap property ---
def heapify_up(heap, index): 
  
  while index > 0: 
    # find parent of current element
    parent = (index - 1) // 2
    
    # check if current element is smaller than its parent
    if heap[index] < heap[parent]: 
      # swap current element with its parent
      swap(head[index], heap[parent])

      # move to the parent's position
      index = parent

    else: 
      break

# --- HEAPIFY DOWN: Moves an element toward the leaves to restore Min Heap property ---
def heapify_down(heap, size, index):
  while true: 
    # find indices of children
    left = (2 * index) + 1
    right = (2 * index) + 2

    # assume current element is the smallest
    smallest = index

    # check if left child exists and is smaller
    if left < size and heap[left] < heap[smallest]: 
      smallest = left

    # check if right child exists and is smaller
    if right < size and heap[right] < heap[smallest]: 
      smallest = right

    # check if a child is smaller than the current element
    if smallest != index: 
      # swap current element with smallest child
      swap(heap[index], heap[smallest])

      # move down to the child's position
      index = smallest

    else: 
      break

# --- PEEK: Returns root without removing it ---
def peek(heap, size): 
  if size == 0: 
    print("Heap is empty")
    return None

  return heap[0]

