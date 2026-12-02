
# SELF-BALANCING BINARY TREE: Implemented using DLLNode

# --- INITIALIZE ---

# Creates an empty tree
def initialize_tree():
  root = None # set root to None because the tree has no nodes yet
  return root # return the empty tree


# GET HEIGHT:
# Finds the height of a node's subtree
def get_height(node):
  if node == None:
    return 0 # an empty subtree has a height of 0

  # get the height of the left and right subtrees
  left_height = get_height(node.get_prev())
  right_height = get_height(node.get_next())

  # add 1 for the current node and return the taller subtree
  return 1 + max(left_height, right_height)


# GET BALANCE FACTOR:
# Checks whether the left and right subtrees are balanced
def get_balance_factor(node):
  if node == None:
    return 0 # an empty node has a balance factor of 0

  # calculate the height of both subtrees
  left_height = get_height(node.get_prev())
  right_height = get_height(node.get_next())

  # subtract right height from left height to get the balance factor
  # positive = left subtree is taller
  # negative = right subtree is taller
  return left_height - right_height


# ROTATE RIGHT: Moves the left child up to become the new root
def rotate_right(root):
  left_child = root.get_prev() # save the left child of the current root
  middle_subtree = left_child.get_next() # save the right subtree of the left child

  left_child.set_next(root) # make the old root the right child of the left child
  root.set_prev(middle_subtree) # attach the saved middle subtree to the old root's left

  return left_child # return the new root after rotation


# ROTATE LEFT: Moves the right child up to become the new root
def rotate_left(root):
  right_child = root.get_next() # save the right child of the current root
  middle_subtree = right_child.get_prev() # save the left subtree of the right child

  right_child.set_prev(root) # make the old root the left child of the right child
  root.set_next(middle_subtree) # attach the saved middle subtree to the old root's right

  return right_child # return the new root after rotation


# --- REBALANCE ---

# Restores the AVL balance property if the tree becomes unbalanced
def rebalance(node):
  if node == None:
    return None # no need to balance an empty node

  balance = get_balance_factor(node) # calculate the balance factor of the current node

  # LEFT HEAVY: left subtree is too tall
  if balance > 1:

    # LEFT-RIGHT CASE: check if the left child is right-heavy
    if get_balance_factor(node.get_prev()) < 0:
      left_child = rotate_left(node.get_prev()) # first rotate the left child to the left
      node.set_prev(left_child) # update the left child of the current node

    # LEFT-LEFT CASE, or after fixing LEFT-RIGHT
    return rotate_right(node) # rotate right to fix the imbalance

  # RIGHT HEAVY: right subtree is too tall
  if balance < -1:

    # RIGHT-LEFT CASE: check if the right child is left-heavy
    if get_balance_factor(node.get_next()) > 0:
      right_child = rotate_right(node.get_next()) # first rotate the right child to the right
      node.set_next(right_child) # update the right child of the current node

    # RIGHT-RIGHT CASE, or after fixing RIGHT-LEFT
    return rotate_left(node) # rotate left to fix the imbalance

  return node # return the current node if it is already balanced


# INSERT:
# Adds a new value while maintaining the BST and AVL properties
def insert(root, value):
  if root == None:
    return DLLNode(value) # create a new node when an empty position is found

  if value < root.get_item():
    # if the value is smaller, insert it into the left subtree
    left_child = insert(root.get_prev(), value)
    root.set_prev(left_child) # connect the inserted node to the left side

  elif value > root.get_item():
    # if the value is larger, insert it into the right subtree
    right_child = insert(root.get_next(), value)
    root.set_next(right_child) # connect the inserted node to the right side

  else:
    return root # ignore duplicate values because they are not inserted again

  # check and restore the tree's balance after insertion
  return rebalance(root)


# FIND MIN:
# Finds the smallest value in a subtree
def find_min(node):
  # keep moving to the left while a left child exists
  while node.get_prev() != None:
    node = node.get_prev() # move to the left child

  return node # return the leftmost node, which contains the smallest value


# DELETE:
# Removes a value while maintaining the BST and AVL properties
def delete(root, value):
  if root == None:
    return None # value was not found because the position is empty

  if value < root.get_item():
    # if the value is smaller, search in the left subtree
    left_child = delete(root.get_prev(), value)
    root.set_prev(left_child) # update the left subtree after deletion

  elif value > root.get_item():
    # if the value is larger, search in the right subtree
    right_child = delete(root.get_next(), value)
    root.set_next(right_child) # update the right subtree after deletion

  else:
    # the node containing the value to be deleted has been found

    # CASE 1: node has no left child
    if root.get_prev() == None:
      return root.get_next() # replace the node with its right child

    # CASE 2: node has no right child
    if root.get_next() == None:
      return root.get_prev() # replace the node with its left child

    # CASE 3: node has two children

    # find the smallest node in the right subtree
    successor = find_min(root.get_next())

    # copy the successor's value into the current node
    root.set_item(successor.get_item())

    # delete the original successor from the right subtree
    right_child = delete(root.get_next(), successor.get_item())
    root.set_next(right_child) # update the right subtree after deleting the successor

  # restore the tree's balance after deletion
  return rebalance(root)


# SEARCH:
# Looks for a specific value in the tree
def search(root, value):
  if root == None:
    return None # value was not found because the position is empty

  if value == root.get_item():
    return root.get_item() # return the value if it matches the current node

  elif value < root.get_item():
    # if the value is smaller, continue searching in the left subtree
    return search(root.get_prev(), value)

  else:
    # if the value is larger, continue searching in the right subtree
    return search(root.get_next(), value)


# PREORDER TRAVERSAL:
# Visits the Root first, then the Left subtree, then the Right subtree
def preorder(root):
  if root == None:
    return # stop if the current node is empty

  print(root.get_item()) # visit and display the current root
  preorder(root.get_prev()) # recursively visit the left subtree
  preorder(root.get_next()) # recursively visit the right subtree


# INORDER TRAVERSAL:
# Visits the Left subtree, then the Root, then the Right subtree
def inorder(root):
  if root == None:
    return # stop if the current node is empty

  inorder(root.get_prev()) # recursively visit the left subtree
  print(root.get_item()) # visit and display the current root
  inorder(root.get_next()) # recursively visit the right subtree


# POSTORDER TRAVERSAL:
# Visits the Left subtree, then the Right subtree, then the Root
def postorder(root):
  if root == None:
    return # stop if the current node is empty

  postorder(root.get_prev()) # recursively visit the left subtree
  postorder(root.get_next()) # recursively visit the right subtree
  print(root.get_item()) # visit and display the current root last


