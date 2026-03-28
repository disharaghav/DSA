# =============================================================================
# ldst_toolkit.py
# Linear Data Structures Toolkit (LDST)
# Course: Basics of Data Structures | Course Code: ETCCBD201
# Unit 2 Assignment
# =============================================================================


# =============================================================================
# TASK 1: Dynamic Array Simulation
# =============================================================================

class DynamicArray:
    """
    Simulates a dynamic array similar to Python's built-in list.
    Internally stores elements and handles resizing when capacity is reached.
    """

    def __init__(self, initial_capacity=2):
        self._capacity = initial_capacity
        self._size = 0
        self._data = [None] * self._capacity

    def append(self, x):
        """Append element x. Doubles capacity if array is full."""
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        self._data[self._size] = x
        self._size += 1

    def _resize(self, new_capacity):
        """Create a new array with new_capacity and copy elements."""
        print(f"  [Resize] Capacity {self._capacity} → {new_capacity}")
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data
        self._capacity = new_capacity

    def pop(self):
        """Remove and return the last element."""
        if self._size == 0:
            raise IndexError("pop from empty array")
        value = self._data[self._size - 1]
        self._data[self._size - 1] = None
        self._size -= 1
        return value

    def __str__(self):
        elements = [str(self._data[i]) for i in range(self._size)]
        return f"[{', '.join(elements)}]  (size={self._size}, capacity={self._capacity})"


# =============================================================================
# TASK 2: Linked Lists
# =============================================================================

class SLLNode:
    """Node for Singly Linked List."""
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    """Singly Linked List with insert, delete, and traverse operations."""

    def __init__(self):
        self.head = None

    def insert_at_beginning(self, x):
        new_node = SLLNode(x)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, x):
        new_node = SLLNode(x)
        if self.head is None:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def delete_by_value(self, x):
        if self.head is None:
            print(f"  [Delete] List is empty. Cannot delete {x}.")
            return
        if self.head.data == x:
            self.head = self.head.next
            return
        curr = self.head
        while curr.next:
            if curr.next.data == x:
                curr.next = curr.next.next
                return
            curr = curr.next
        print(f"  [Delete] Value {x} not found in list.")

    def traverse(self):
        elements = []
        curr = self.head
        while curr:
            elements.append(str(curr.data))
            curr = curr.next
        result = " → ".join(elements) if elements else "(empty)"
        print(f"  SLL: {result}")

    def get_head(self):
        return self.head


class DLLNode:
    """Node for Doubly Linked List."""
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    """Doubly Linked List with extended operations."""

    def __init__(self):
        self.head = None
        self.tail = None

    def insert_at_end(self, x):
        new_node = DLLNode(x)
        if self.head is None:
            self.head = self.tail = new_node
            return
        self.tail.next = new_node
        new_node.prev = self.tail
        self.tail = new_node

    def insert_after_node(self, target, x):
        """Insert x after the first occurrence of target."""
        curr = self.head
        while curr:
            if curr.data == target:
                new_node = DLLNode(x)
                new_node.next = curr.next
                new_node.prev = curr
                if curr.next:
                    curr.next.prev = new_node
                else:
                    self.tail = new_node
                curr.next = new_node
                return
            curr = curr.next
        print(f"  [Insert After] Target {target} not found.")

    def delete_at_position(self, pos):
        """Delete node at given position (0-based)."""
        if self.head is None:
            print("  [Delete] List is empty.")
            return
        curr = self.head
        index = 0
        while curr:
            if index == pos:
                if curr.prev:
                    curr.prev.next = curr.next
                else:
                    self.head = curr.next
                if curr.next:
                    curr.next.prev = curr.prev
                else:
                    self.tail = curr.prev
                print(f"  [Delete at pos {pos}] Deleted: {curr.data}")
                return
            curr = curr.next
            index += 1
        print(f"  [Delete] Position {pos} out of range.")

    def traverse(self):
        elements = []
        curr = self.head
        while curr:
            elements.append(str(curr.data))
            curr = curr.next
        result = " ⇄ ".join(elements) if elements else "(empty)"
        print(f"  DLL: {result}")


# =============================================================================
# TASK 3: Stack & Queue (built on SinglyLinkedList)
# =============================================================================

class Stack:
    """
    Stack ADT (LIFO) implemented using SinglyLinkedList.
    Push and pop happen at the HEAD for O(1) efficiency.
    """

    def __init__(self):
        self._list = SinglyLinkedList()
        self._size = 0

    def push(self, x):
        self._list.insert_at_beginning(x)
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack underflow: pop from empty stack")
        value = self._list.head.data
        self._list.head = self._list.head.next
        self._size -= 1
        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack underflow: peek from empty stack")
        return self._list.head.data

    def is_empty(self):
        return self._list.head is None

    def __str__(self):
        elements = []
        curr = self._list.head
        while curr:
            elements.append(str(curr.data))
            curr = curr.next
        return f"Stack (top → bottom): {' → '.join(elements) if elements else '(empty)'}"


class Queue:
    """
    Queue ADT (FIFO) implemented using SinglyLinkedList.
    Enqueue at TAIL, dequeue from HEAD — both O(1).
    """

    def __init__(self):
        self._list = SinglyLinkedList()
        self._tail = None
        self._size = 0

    def enqueue(self, x):
        new_node = SLLNode(x)
        if self._list.head is None:
            self._list.head = new_node
            self._tail = new_node
        else:
            self._tail.next = new_node
            self._tail = new_node
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue underflow: dequeue from empty queue")
        value = self._list.head.data
        self._list.head = self._list.head.next
        if self._list.head is None:
            self._tail = None
        self._size -= 1
        return value

    def front(self):
        if self.is_empty():
            raise IndexError("Queue underflow: front of empty queue")
        return self._list.head.data

    def is_empty(self):
        return self._list.head is None

    def __str__(self):
        elements = []
        curr = self._list.head
        while curr:
            elements.append(str(curr.data))
            curr = curr.next
        return f"Queue (front → rear): {' → '.join(elements) if elements else '(empty)'}"


# =============================================================================
# TASK 4: Balanced Parentheses Checker (using Stack)
# =============================================================================

def is_balanced(expr):
    """
    Check if the parentheses in expr are balanced.
    Supports: (), {}, []
    Uses the custom Stack implementation (not Python list).
    """
    stack = Stack()
    matching = {')': '(', '}': '{', ']': '['}

    for ch in expr:
        if ch in '({[':
            stack.push(ch)
        elif ch in ')}]':
            if stack.is_empty():
                return False
            top = stack.pop()
            if top != matching[ch]:
                return False

    return stack.is_empty()


# =============================================================================
# MAIN RUNNER — All Test Cases
# =============================================================================

def separator(title):
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)


def run_task1():
    separator("TASK 1: Dynamic Array Simulation")

    da = DynamicArray(initial_capacity=2)
    print("\nAppending 12 elements (initial capacity = 2):\n")
    for i in range(1, 13):
        print(f"  append({i})", end="")
        da.append(i)
        print(f"  → {da}")

    print("\nPopping 3 elements:")
    for _ in range(3):
        val = da.pop()
        print(f"  pop() returned {val} → {da}")


def run_task2():
    separator("TASK 2: Linked List Operations")

    # --- Singly Linked List ---
    print("\n--- Singly Linked List ---\n")
    sll = SinglyLinkedList()

    print("Insert 10, 20, 30 at beginning:")
    for v in [10, 20, 30]:
        sll.insert_at_beginning(v)
        sll.traverse()

    print("\nInsert 40, 50, 60 at end:")
    for v in [40, 50, 60]:
        sll.insert_at_end(v)
        sll.traverse()

    print("\nDelete by value 20:")
    sll.delete_by_value(20)
    sll.traverse()

    print("\nDelete by value 40:")
    sll.delete_by_value(40)
    sll.traverse()

    print("\nDelete non-existent value 99:")
    sll.delete_by_value(99)

    # --- Doubly Linked List ---
    print("\n--- Doubly Linked List ---\n")
    dll = DoublyLinkedList()

    print("Insert 1, 2, 3, 4, 5 at end:")
    for v in [1, 2, 3, 4, 5]:
        dll.insert_at_end(v)
    dll.traverse()

    print("\nInsert 99 after node with value 3:")
    dll.insert_after_node(3, 99)
    dll.traverse()

    print("\nInsert 77 after node with value 5 (tail):")
    dll.insert_after_node(5, 77)
    dll.traverse()

    print("\nDelete at position 1 (0-based):")
    dll.delete_at_position(1)
    dll.traverse()

    print("\nDelete at position 0 (head):")
    dll.delete_at_position(0)
    dll.traverse()

    print("\nDelete at last position (5):")
    dll.delete_at_position(5)
    dll.traverse()


def run_task3():
    separator("TASK 3: Stack & Queue from Scratch")

    # --- Stack ---
    print("\n--- Stack (LIFO) using SinglyLinkedList ---\n")
    stack = Stack()

    print("Push 10, 20, 30, 40:")
    for v in [10, 20, 30, 40]:
        stack.push(v)
        print(f"  push({v}) → {stack}")

    print(f"\npeek() → {stack.peek()}")

    print("\nPop all elements:")
    while not stack.is_empty():
        val = stack.pop()
        print(f"  pop() → {val}   |  {stack}")

    print("\nAttempt pop on empty stack:")
    try:
        stack.pop()
    except IndexError as e:
        print(f"  Exception caught: {e}")

    # --- Queue ---
    print("\n--- Queue (FIFO) using SinglyLinkedList ---\n")
    queue = Queue()

    print("Enqueue 'A', 'B', 'C', 'D':")
    for v in ['A', 'B', 'C', 'D']:
        queue.enqueue(v)
        print(f"  enqueue({v}) → {queue}")

    print(f"\nfront() → {queue.front()}")

    print("\nDequeue all elements:")
    while not queue.is_empty():
        val = queue.dequeue()
        print(f"  dequeue() → {val}   |  {queue}")

    print("\nAttempt dequeue on empty queue:")
    try:
        queue.dequeue()
    except IndexError as e:
        print(f"  Exception caught: {e}")


def run_task4():
    separator("TASK 4: Balanced Parentheses Checker")

    test_cases = [
        ("([])","Balanced"),
        ("([)]","Not balanced"),
        ("(((","Not balanced"),
        ("","Balanced"),
        ("{[()]}","Balanced"),
        ("{[(])}","Not balanced"),
        ("()[]{}","Balanced"),
        (")","Not balanced"),
    ]

    print()
    print(f"  {'Expression':<20} {'Expected':<16} {'Result':<16} {'Pass?'}")
    print(f"  {'-'*20} {'-'*16} {'-'*16} {'-'*6}")
    all_pass = True
    for expr, expected in test_cases:
        result = "Balanced" if is_balanced(expr) else "Not balanced"
        status = "✓" if result == expected else "✗"
        if result != expected:
            all_pass = False
        display = f'"{expr}"' if expr else '""'
        print(f"  {display:<20} {expected:<16} {result:<16} {status}")

    print(f"\n  All tests passed: {all_pass}")


if __name__ == "__main__":
    run_task1()
    run_task2()
    run_task3()
    run_task4()

    print("\n" + "=" * 60)
    print("  All tasks completed successfully.")
    print("=" * 60 + "\n")
