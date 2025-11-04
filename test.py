import random

names = [
    "강지호",
    "김민준", "이도현", "박서준", "정현우", "최지호",
    "장우진", "윤태현", "조민성", "오준호", "한시우",
    "김서연", "이지민", "박하윤", "정다은", "최예린",
    "장수아", "윤지아", "조하늘", "오소율", "한은채",
    "서지후", "배도윤", "임하람", "강유진", "노은서",
    "문채린", "신예준", "류아린", "홍지호", "곽서현"
]

def sort_insert(arr, start, end_inclusive):
  for i in range(start+1, end_inclusive+1):
    temp = arr[i]
    at = i
    for j in range(i-1, start-1,-1):
      if temp >= arr[j]:
        break
      else:
        arr[j+1] = arr[j]
        at = j
    arr[at] = temp

def merge(arr, left, right, end):
    merged = []
    l, r = left, right
    while l < right and r <= end:
        if arr[l] <= arr[r]:
            merged.append(arr[l])
            l += 1
        else:
            merged.append(arr[r])
            r += 1
    while l < right:
        merged.append(arr[l])
        l += 1
    while r <= end:
        merged.append(arr[r])
        r += 1
    arr[left:end+1] = merged

def sort_merge(arr, start, end_inclusive):
    if start >= end_inclusive:
        return
    if end_inclusive < start + 5:
        sort_insert(arr, start, end_inclusive)
        return
    mid = (start + end_inclusive) // 2
    sort_merge(arr, start, mid)
    sort_merge(arr, mid + 1, end_inclusive)
    merge(arr, start, mid + 1, end_inclusive)

def partition(arr, start, end_inclusive):
    pi = random.randint(start, end_inclusive)
    pivot = arr[pi]
    arr[start], arr[pi] = arr[pi], arr[start]
    p, q = start, end_inclusive+1

    while True:
        while True:
            p += 1
            if p >= end_inclusive or arr[p] > pivot:
                break

        while True:
            q -= 1
            if q <= start or arr[q] < pivot:
                break
        if p >= q:
            break
        arr[p], arr[q] = arr[q], arr[p]

    if start != q:
        arr[start], arr[q] = arr[q], arr[start]
    return q

def sort_quick(arr, start, end_inclusive):
    if end_inclusive <= start:
        return
    if end_inclusive < start + 5:
        sort_insert(arr,start,end_inclusive)
        return
    pi = partition(arr, start, end_inclusive)
    sort_quick(arr, start, pi - 1)
    sort_quick(arr, pi + 1, end_inclusive)


def main():
    last = len(names) - 1
    arr = names[:]
    print('=' * 60)
    print(f'ME< {arr}')
    sort_merge(arr, 0, last)
    print(f'ME> {arr}')
    print(f'My name index = {arr.index(names[0])}')
    arr = names[:]
    print('=' * 60)
    print(f'QU< {arr}')
    sort_quick(arr, 0, last)
    print(f'QU> {arr}')
    print(f'My name index = {arr.index(names[0])}')

if __name__ == '__main__':
  main()