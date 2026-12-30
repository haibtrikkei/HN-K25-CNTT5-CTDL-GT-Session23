def tong_tham_chieu(a):
    prefix = [0]
    for v in a:
        prefix.append(prefix[-1]+v)
    return prefix


def tinh_tong_day(prefix, i, j):
    return prefix[j+1] - prefix[i]


a = [300, 500, 250, 150, 350, 400, 700, 600, 200]

start = 0
end = 1

prefix = tong_tham_chieu(a)
print(f"Tổng từ phần tử thứ {start} đến phần tử thứ {end} là: {tinh_tong_day(prefix, start, end)}")