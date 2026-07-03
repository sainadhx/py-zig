import os
from cffi import FFI

ffi = FFI()
ffi.cdef(
    """
    unsigned int levenshtein(char* s1, char* s2);
    """
)

lev = ffi.dlopen(os.path.abspath("liblev.dylib"))

def levenshtein(s1, s2):
    if len(s1) == 0:
        return len(s2)
    if len(s2) == 0:
        return len(s1)

    m, n = len(s1), len(s2)
    dp = [[0 for _ in range(n+1)] for _ in range(m+1)]

    for i in range(m+1):
        dp[i][0] = i
    for j in range(n+1):
        dp[0][j] = j

    for i in range(1, m+1):
        for j in range(1, n+1):
            c1, c2 = s1[i-1], s2[j-1]
            if c1 == c2:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])

    return dp[m][n]

print(levenshtein("den", "hen") == lev.levenshtein(b"den", b"hen"))

