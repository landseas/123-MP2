# SELF-BALANCING BINARY TREE implemented using DLLNode

# --- INITIALIZE: 
def initialize_tree(): 
  root = None
  return root

def get_height(node): 
  if node == None:
    return 0

  # get the height of left and right subtrees
  left_height = get_height(node.get_prev())
  right_height = get_height(node.get_next())

  # return 1 plus the taller subtree
  return 1 + max(left_height, right_height)

def get_balance_factor(node): 
  if node == None:
    return 0

  # balance factor = left height - right height
  left_height = get_height(node.get_prev())
  right_height = get_height(node.get_next())

  return left_height - right_height

def rotate_right(root): 
  left_child = root.get_prev # gets left child
  middle_subtree - left_child.get_next()

  left_child.set_next(root) # make the old root the right child
  root.set_prev(middle_subtree) # attach saved subtree to the old root's left

  return left_child # return new root

def rotate_left(root): 
  right_child = root.get_next()
  middle_subtree = right_child.get_prev()

  right_child.set_prev(root)
  root.set_next(middle_subtree)

  return right_child

# --- REBALANCE ---
def rebalance(node): 
  if node == None: 
    return None

  balance = get_balance_factor(node)

  # left heavy: left subtree is too tall
  if balance > 1
    # left-right case
    if get_balance_factor(node.get_prev()) < 0: 
      left_child = rotate_left(node.get_prev())
      node.set_prev(left_child)

    # left-left case, or after fixing left-right
    return rotate_right(node)

# right heavy: right subtree is too tall
if balance < -1: 
  # right-left case
  if get_balance_factor(node.get_next()) > 0: 
    right_child = rotate_right(node.get_next())
    node.set_next(right_child)

  # right-right case, or after fixing right-left
  return rotate_left(node)
return node # already balanced

def insert(root, value): 
  if root = None:
    return DLLNode(value) # create new node

  if value < root.get_item(): 
    # insert into left subtree
    left_child = insert(root.get_prev(), value)
    root.set_prev(left_child)

  elif value > root.get_item(): 
    # insert into right subtree
    right_child = insert(root.get_next(), value)
    root.set_next(right_child)

  else:
    return root # ignore duplicate values

  # rebalance tree after insertion
  return rebalance(root)

def find_min(node): 
  # the smallest value is the leftmost node
  while node.get_prev() != None: 
    node = node.get_prev()

  return node

def delete(root, value): 
  if root == None: 
    return None

  if value < root.get_item(): 
    # search in left subtree
    left_child = delete(root.get_prev(), value)
    root.set_prev(left_child)

  elif value > root.get_item(): 
    # search in right subtree
    right_child = delete(root.get_next(), value)
    root.set_next(right_child)

  else: 
    # case 1: no left child
    if root.get_prev() == None: 
      return root.get_next()

    # case 2: no right child
    if root.get_next() == None: 
      return root.get_prev()

    # case 3: node has two children

    # find smallest node in the right subtree
    successor = find_min(root.get_next())

    # copy the successor's value into current node
    root.set_item(successor.get_item())

    # delete successor from right subtree
    right_child = delete(root.get_next(), successor.get_item())
    root.set_next(right_child)

  # rebalance after deletion
  return rebalance(root)

def search(root, value): 
  if root == None:
    return None

  if value == root.get_item(): 
    return root.get_item() # return found value

  elif value < root.get_item(): 
    return search(root.get_prev(), value)

  else: 
    return search(root.get_next(), value)

def preorder(root): 
  if root == None: 
    return

  print(root.get_item()) # visit root
  preorder(root.get_prev()) # visit left subtree
  preorder(root.get_next()) # visit right subtree

def inorder(root): 
  if root == None: 
    return

  inorder(root.get_prev())  # visit left subtree
  print(root.get_item()) # visit root
  inorder(root.get_next()) # visit right subtree

def postorder(root): 
  if root == None: 
    return

  postorder(root.get_prev()) # visit left subtree
  postorder(root.get_next()) # visit right subtree
  print(root.get_item()) # visit last root
    

