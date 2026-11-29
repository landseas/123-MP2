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
  middle_subtree = right.child_get_prev()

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
