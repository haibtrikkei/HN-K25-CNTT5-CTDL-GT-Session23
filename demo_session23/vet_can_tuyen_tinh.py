def tim_cap_tuyentinh(a, value):
    for i in range(len(a)-1):
        for j in range(len(a)):
            if a[i] + a[j] == value:
                return i,j
    return None,None


a = [300, 500, 250, 150, 350, 400, 700, 600, 200]

total = 900

i,j = tim_cap_tuyentinh(a, total)

if i is not None:
    print(f"Tìm thấy cặp ({i},{j}) có tổng bằng: {total}")
else:
    print(f"Không tìm thấy cặp nào giá trị bằng: {total}")