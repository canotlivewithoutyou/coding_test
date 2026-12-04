N, M = map(int, input().split())
arr = [int(input()) for _ in range(N)]

while True:
    result = []
    i = 0

    while i < len(arr):
        j = i + 1

        # 같은 숫자가 연속되는 구간의 끝 찾기
        while j < len(arr) and arr[i] == arr[j]:
            j += 1

        # 폭발하지 않는 폭탄만 저장
        if j - i < M:
            result.extend(arr[i:j])

        # 다음 구간으로 이동
        i = j

    # 폭발한 폭탄이 없다면 종료
    if len(arr) == len(result):
        break

    arr = result

print(len(arr))
for num in arr:
    print(num)