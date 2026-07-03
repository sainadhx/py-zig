import os
from cffi import FFI
ffi = FFI()

ffi.cdef(
    """
    int add(int a, int b);
    """
)

math = ffi.dlopen(os.path.abspath("libmath.dylib"))

print(math.add(2, 3))

