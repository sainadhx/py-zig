const std = @import("std");

export fn levenshtein(s1: [*:0]const u8, s2: [*:0]const u8) u32 {
    const m = std.mem.len(s1);
    const n = std.mem.len(s2);
    if (m == 0) return @intCast(n);
    if (n == 0) return @intCast(m);

    const allocator = std.heap.c_allocator;

    var dp = allocator.alloc([]u32, m + 1) catch return 0;
    defer allocator.free(dp);

    for (dp) |*row| {
        row.* = allocator.alloc(u32, n + 1) catch return 0;
    }
    defer for (dp) |row| {
        allocator.free(row);
    };

    for (0..m+1) |i| {
        for (0..n+1) |j| {
            dp[i][j] = 0;
        }
    }

    for (0..m+1) |i| {
        dp[i][0] = @intCast(i);
    }

    for (0..n+1) |j| {
        dp[0][j] = @intCast(j);
    }

    for (1..m+1) |i| {
        for (1..n+1) |j| {
            if (s1[i-1] == s2[j-1]) {
                dp[i][j] = dp[i-1][j-1];
            } else {
                dp[i][j] = 1 + @min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]);
            }
        }
    }

    return dp[m][n];
}
