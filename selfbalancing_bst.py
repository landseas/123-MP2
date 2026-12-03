
# SELF-BALANCING BINARY TREE: Implemented using DLLNode

# INITIALIZE: Creates an empty tree
FUNCTION initialize_tree()

    root = NULL
    RETURN root


# GET HEIGHT: Returns height of a given node
FUNCTION get_height(node)

    IF node == NULL THEN
        RETURN 0
    END IF

    # get the height of the left and right subtrees
    left_height = get_height(node.prev)
    right_height = get_height(node.next)

    # add 1 for the current node and return the taller subtree
    RETURN 1 + MAX(left_height, right_height)


# GET BALANCE FACTOR: Checks whether the left and right subtrees are balanced
FUNCTION get_balance_factor(node)

    IF node == NULL THEN
        RETURN 0
    END IF

    # calculate the height of both subtrees
    left_height = get_height(node.prev)
    right_height = get_height(node.next)

    # subtract right height from left height to get the balance factor
    RETURN left_height - right_height


# ROTATE RIGHT: Moves the left child up to become the new root
FUNCTION rotate_right(root)

    left_child = root.prev
    middle_subtree = left_child.next

    left_child.next = root
    root.prev = middle_subtree

    RETURN left_child


# ROTATE LEFT: Moves the right child up to become the new root
FUNCTION rotate_left(root)

    right_child = root.next
    middle_subtree = right_child.prev

    right_child.prev = root
    root.next = middle_subtree

    RETURN right_child


# REBALANCE: Restores the AVL balance property if the tree becomes unbalanced
FUNCTION rebalance(node)

    IF node == NULL THEN
        RETURN NULL
    END IF

    balance = get_balance_factor(node)

    # LEFT HEAVY: left subtree is too tall
    IF balance > 1 THEN

        # LEFT-RIGHT CASE: check if the left child is right-heavy
        IF get_balance_factor(node.prev) < 0 THEN
            left_child = rotate_left(node.prev)
            node.prev = left_child
        END IF

        # LEFT-LEFT CASE, or after fixing LEFT-RIGHT
        RETURN rotate_right(node)

    END IF

    # RIGHT HEAVY: right subtree is too tall
    IF balance < -1 THEN

        # RIGHT-LEFT CASE: check if the right child is left-heavy
        IF get_balance_factor(node.next) > 0 THEN
            right_child = rotate_right(node.next)
            node.next = right_child
        END IF

        # RIGHT-RIGHT CASE, or after fixing RIGHT-LEFT
        RETURN rotate_left(node)

    END IF

    RETURN node


# INSERT: Adds an element while maintaining the BST and AVL properties
FUNCTION insert(root, value)

    IF root == NULL THEN
        RETURN NEW DLLNode(value)
    END IF

    # if the value is smaller, insert it into the left subtree
    IF value < root.item THEN

        left_child = insert(root.prev, value)
        root.prev = left_child

    # if the value is larger, insert it into the right subtree
    ELSE IF value > root.item THEN

        right_child = insert(root.next, value)
        root.next = right_child

    ELSE
        # ignore duplicate values because they are not inserted again
        RETURN root

    END IF

    # check and restore the tree's balance after insertion
    RETURN rebalance(root)


# FIND MIN:
# Finds the smallest value in a subtree
FUNCTION find_min(node)

    # keep moving to the left while a left child exists
    WHILE node.prev != NULL DO

        # move to the left child
        node = node.prev

    END WHILE

    # return the leftmost node, which contains the smallest value
    RETURN node


# DELETE: Removes a value while maintaining the BST and AVL properties
FUNCTION delete(root, value)

    IF root == NULL THEN
        RETURN NULL
    END IF

    # if the value is smaller, search in the left subtree
    IF value < root.item THEN

        left_child = delete(root.prev, value)
        root.prev = left_child

    # if the value is larger, search in the right subtree
    ELSE IF value > root.item THEN

        right_child = delete(root.next, value)
        root.next = right_child

    ELSE

        # the node containing the value to be deleted has been found

        # CASE 1: node has no left child
        IF root.prev == NULL THEN
            RETURN root.next
        END IF

        # CASE 2: node has no right child
        IF root.next == NULL THEN
            RETURN root.prev
        END IF

        # CASE 3: node has two children

        # find the smallest node in the right subtree
        successor = find_min(root.next)

        # copy the successor's value into the current node
        root.item = successor.item

        # delete the original successor from the right subtree
        right_child = delete(root.next, successor.item)
        root.next = right_child

    END IF

    # restore the tree's balance after deletion
    RETURN rebalance(root)


# SEARCH: Searches for a specified element
FUNCTION search(root, value)

    IF root == NULL THEN
        RETURN NULL
    END IF

    # return the value if it matches the current node
    IF value == root.item THEN
        RETURN root.item

    # if the value is smaller, continue searching in the left subtree
    ELSE IF value < root.item THEN
        RETURN search(root.prev, value)

    # if the value is larger, continue searching in the right subtree
    ELSE
        RETURN search(root.next, value)

    END IF


# PREORDER TRAVERSAL:
# Visits the Root first, then the Left subtree, then the Right subtree
PROCEDURE preorder(root)

    IF root == NULL THEN
        RETURN
    END IF

    # visit and display the current root
    PRINT root.item

    # recursively visit the left subtree
    preorder(root.prev)

    # recursively visit the right subtree
    preorder(root.next)


# INORDER TRAVERSAL:
# Visits the Left subtree, then the Root, then the Right subtree
PROCEDURE inorder(root)

    IF root == NULL THEN
        RETURN
    END IF

    # recursively visit the left subtree
    inorder(root.prev)

    # visit and display the current root
    PRINT root.item

    # recursively visit the right subtree
    inorder(root.next)


# POSTORDER TRAVERSAL:
# Visits the Left subtree, then the Right subtree, then the Root
PROCEDURE postorder(root)

    IF root == NULL THEN
        RETURN
    END IF

    # recursively visit the left subtree
    postorder(root.prev)

    # recursively visit the right subtree
    postorder(root.next)

    # visit and display the current root last
    PRINT root.item
