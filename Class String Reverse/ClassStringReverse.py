class py_solution:
    def reverse_word(self, s):
        return ' '.join(reversed(s.split()))
print(py_solution().reverse_word('This is a reverse word'))