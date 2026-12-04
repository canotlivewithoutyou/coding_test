N, M = map(int, input().split())
items = [int(input()) for _ in range(N)]

isTrue = True

def solution(arr):
    global isTrue

    cnt = 1
    std = 0
    result = []
    isTrue = False

    for i in range(1, len(arr) + 1):

        if i < len(arr) and arr[std] == arr[i]:
            cnt += 1

        else:
            if cnt >= M:
                isTrue = True
            else:
                result.extend(arr[std:i])

            std = i
            cnt = 1

    return result


while isTrue:
    items = solution(items)

print(len(items))

for item in items:
    print(item)