# SELF-BALANCING BINARY TREE: Implemented using DLLNode

# --- INITIALIZE: 

# Creates an empty tree
def initialize_tree(): 
  root = None
  return root

# Finds the height o a node's substree
def get_height(node): 
  if node == None:
    return 0

  # get the height of left and right subtrees
  left_height = get_height(node.get_prev())
  right_height = get_height(node.get_next())

  # return 1 plus the taller subtree
  return 1 + max(left_height, right_height)

# Checks whether the left and right subtrees are balanced
def get_balance_factor(node): 
  if node == None:
    return 0

  # calculate the heigh of both subtrees
  left_height = get_height(node.get_prev())
  right_height = get_height(node.get_next())

  # balance factor = left height - right height
  return left_height - right_height

# ROTATE RIGHT: Moves the left child up to become the new root
def rotate_right(root): 
  left_child = root.get_prev # gets left child
  middle_subtree - left_child.get_next() # save right subtree of the left child

  left_child.set_next(root) # make the old root the right child of left child
  root.set_prev(middle_subtree) # attach saved middle subtree to the old root's left

  return left_child # return new root after rotation

# ROTATE LEFT: Moves right child up to become the new root
def rotate_left(root): 
  right_child = root.get_next() # save right child of current root
  middle_subtree = right_child.get_prev() # save left subtree of right child

  right_child.set_prev(root) # make old root the left child of the right child
  root.set_next(middle_subtree) # attach saved middle subtree to the old root's right

  return right_child # return new root after rotation

# --- REBALANCE ---
# Restores AVL balance property if the tree becomes unbalanced
def rebalance(node): 
  if node == None: 
    return None
  balance = get_balance_factor(node) # calculate the balance factor of the current node

  # left heavy: left subtree is too tall
  if balance > 1
    # left-right case
    if get_balance_factor(node.get_prev()) < 0:  
      left_child = rotate_left(node.get_prev()) # first rotate the left child to the left
      node.set_prev(left_child) # update left child of the node

    # left-left case, or after fixing left-right. perfroms right rotation to fix imbalance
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
    

