t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))

    ans = 0
    length = 0
    found = False

    for x in arr:
        if x > k:
            if found:
                ans += length

            length = 0
            found = False

        else:
            length += 1

            if x == k:
                found = True

    if found:
        ans += length

    print(ans)