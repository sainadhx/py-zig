import os
import time
from cffi import FFI

ffi = FFI()
ffi.cdef(
    """
    unsigned int levenshtein(char* s1, char *s2);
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

# Load words
with open('/usr/share/dict/words', 'r') as f:
    words = [line.strip() for line in f][:1000]

def lev_py(s):
    """Return top 10 closest matches for s."""
    scores = [(levenshtein(s, w), w) for w in words]
    scores.sort(reverse=True)
    return [s[1] for s in scores[:10]]

def lev_zig(s):
    """Return top 10 closest matches for s."""
    scores = [(lev.levenshtein(s.encode(), w.encode()), w) for w in words]
    scores.sort(reverse=True)
    return [s[1] for s in scores[:10]]

# Fuzzy search timing with progressive prefixes
test_word = "programming"

lev_py_times, lev_py_results = [], []
lev_zig_times, lev_zig_results = [], []

for i in range(len(test_word)):
    # Python
    t = time.perf_counter()
    res = lev_py(test_word[:i])
    time_taken = (time.perf_counter() - t) * 1000
    lev_py_results.append(res)
    lev_py_times.append(time_taken)

    # Zig
    t = time.perf_counter()
    res = lev_zig(test_word[:i])
    time_taken = (time.perf_counter() - t) * 1000
    lev_zig_results.append(res)
    lev_zig_times.append(time_taken)


# Verify the results match
if lev_py_results == lev_zig_results:
    print("Results match!")
else:
    print("Results differ!")

print()
print(f"Python lev:   Min: {min(lev_py_times)}, Max: {max(lev_py_times)}, Total: {sum(lev_py_times)} ms")
print(f"Zig lev:      Min: {min(lev_zig_times)}, Max: {max(lev_zig_times)}, Total: {sum(lev_zig_times)} ms")
