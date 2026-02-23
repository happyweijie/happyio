import sys; input=sys.stdin.readline
from collections import deque

class HappyIo:
    def __init__(self):
        self.tokens = deque()

    def next_line(self):
        self.tokens.clear()
        return input().rstrip('\n')
    
    """
    The following methods can be used to read different types of input.
    """
    def next_int(self):
        return int(self._next_token())
    
    def next_float(self):
        return float(self._next_token())

    def next_str(self):
        return self._next_token()
    
    def has_more_tokens(self):
        return bool(self.tokens) or not sys.stdin.closed

    def _next_token(self):
        while not self.tokens:
            self.tokens.extend(input().strip().split())
        return self.tokens.popleft()
    