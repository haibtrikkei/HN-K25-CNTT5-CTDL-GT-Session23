def tim_cap_dict(a, value):
    seen = {}
    for i in range(len(a)):
        need = value - a[i]
        if need in seen:
            return seen[need],i
        seen[a[i]] = i
    return None,None

a = [150, 300, 350, 450, 500, 600, 700]

total = 950

i,j = tim_cap_dict(a, total)

if i is not None:
    print(f"Tìm thấy cặp ({i},{j}) có tổng bằng: {total}")
else:
    print(f"Không tìm thấy cặp nào giá trị bằng: {total}")