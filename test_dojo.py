import sys
sys.path.insert(0, '.')
from dojo import add, multiply
assert add(2, 3) == 5, 'add(2, 3) should be 5'
assert add(-1, 1) == 0, 'add(-1, 1) should be 0'
assert multiply(3, 4) == 12, 'multiply(3, 4) should be 12'
assert multiply(-2, 5) == -10, 'multiply(-2, 5) should be -10'
print('dojo tests pass')
