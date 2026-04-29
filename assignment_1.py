class Node:
    def __init__(self, wert):
        self.wert = wert
        self.next = None
        self.prev = None


class MySinglyLinkedList:
    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0

    def size(self):
        return self._size

    def is_empty(self):
        if self._size == 0:
            return True
        else:
            return False

    def first(self):
        return self._head.wert

    def last(self):
        return self._tail.wert

    def add_first(self, e):
        neuer_node = Node(e)
        neuer_node.next = self._head
        self._head = neuer_node
        if self._size == 0:
            self._tail = neuer_node
        self._size += 1

    def add_last(self, e):
        neuer_node = Node(e)
        if self.is_empty():
            self._head = neuer_node
        else:
            self._tail.next = neuer_node
        self._tail = neuer_node
        self._size += 1

    def remove_first(self):
        wert = self._head.wert
        self._head = self._head.next
        self._size -= 1
        if self._size == 0:
            self._tail = None
        return wert


class MyLinkedList:
    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0

    def size(self):
        return self._size

    def is_empty(self):
        if self._size == 0:
            return True
        else:
            return False

    def first(self):
        return self._head.wert

    def last(self):
        return self._tail.wert

    def add_first(self, e):
        neuer_node = Node(e)
        neuer_node.next = self._head
        if self.is_empty():
            self._tail = neuer_node
        else:
            self._head.prev = neuer_node
        self._head = neuer_node
        self._size += 1

    def add_last(self, e):
        neuer_node = Node(e)
        neuer_node.prev = self._tail
        if self.is_empty():
            self._head = neuer_node
        else:
            self._tail.next = neuer_node
        self._tail = neuer_node
        self._size += 1

    def remove_first(self):
        wert = self._head.wert
        self._head = self._head.next
        self._size -= 1
        if self._size == 0:
            self._tail = None
        else:
            self._head.prev = None
        return wert

    def remove_last(self):
        wert = self._tail.wert
        self._tail = self._tail.prev
        self._size -= 1
        if self._size == 0:
            self._head = None
        else:
            self._tail.next = None
        return wert


def compute(postfix_expression):
    stack = MyLinkedList()
    tokens = postfix_expression.split()

    for token in tokens:
        if token in ('+', '-', '*', '/'):
            b = stack.remove_last()
            a = stack.remove_last()
            if token == '+':
                result = a + b
            elif token == '-':
                result = a - b
            elif token == '*':
                result = a * b
            elif token == '/':
                result = a / b
            stack.add_last(result)
        else:
            stack.add_last(int(token))

    return stack.remove_last()
