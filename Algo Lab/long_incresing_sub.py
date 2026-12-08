arr = list(map(int, input().split()))

n = len(arr)
dp = [1] * n

for i in range(n):
    for j in range(i):
        if arr[i] > arr[j]:
            dp[i] = max(dp[i], 1 + dp[j])
            
print(f"LIS Length: {max(dp)}")