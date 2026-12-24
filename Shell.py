M, N, K = map(int, input().split())

for i in range(M):
    row=input().strip()
    enlarged = ''.join(ch * K for ch in row)

    for j in range(K):
        print(enlarged)
