# Method 1: Simple import
import mysum
print("Addition:", mysum.add(5, 3)) 
# Method 2: Import with alias
import mysum as ms
print("Subtraction:", ms.sub(10, 4))
# Method 3: Import specific function
from mysum import add
print("Addition using direct import:", add(7, 2))
# Method 4: Import all
from mysum import *
print("Subtraction using *:", sub(9, 5))
