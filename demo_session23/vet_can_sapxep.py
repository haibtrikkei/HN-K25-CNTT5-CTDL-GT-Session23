def tim_cap_sapxep(a, value):
    low, hight = 0, len(a)-1
    while low < hight:
        if a[low] + a[hight] == value:
            return low, hight
        elif a[low] + a[hight] > value:
            hight -= 1
        else:
            low += 1
    return None, None

a = [300, 500, 250, 150, 350, 400, 700, 600, 200]
a.sort()

print(a)
total = 950

i,j = tim_cap_sapxep(a, total)

if i is not None:
    print(f"Tìm thấy cặp ({i},{j}) có tổng bằng: {total}")
else:
    print(f"Không tìm thấy cặp nào giá trị bằng: {total}")