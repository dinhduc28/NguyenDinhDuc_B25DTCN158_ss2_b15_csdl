
# PHAN TICH VA DUYET MA
#
# 1. CAC LOI CUA CODE AI BAN DAU
#
# Loi 1: Sai dieu kien nguong
# Dong loi: buyers.count(b) > min_orders
# De bai yeu cau tu min_orders don tro len.
# Phai dung >= thay vi >.
#
# Vi du:
# buyers = ["KH01", "KH01"]
# min_orders = 2
# So don cua KH01 la 2.
# Code AI kiem tra 2 > 2 la False.
# Ket qua AI: []
# Ket qua dung: ["KH01"]
#
# Loi 2: Khong chuan hoa ma khach hang
# Dong loi: buyers.count(b)
# count() so sanh chuoi chinh xac.
# "KH03" va "kh03 " bi xem la hai ma khac nhau.
# Can dung strip().upper() de chuan hoa.
#
# Vi du:
# buyers = ["KH03", "kh03 ", "KH03", "kh03 "]
# min_orders = 1
# Code AI: ["KH03", "kh03 "]
# Ket qua dung: ["KH03"]
#
# Loi 3: Khong sap xep ket qua
# Dong loi: result.append(b)
# Ket qua duoc them theo thu tu xuat hien.
# De bai yeu cau sap xep tang dan theo ma.
#
# Vi du:
# buyers = ["KH09", "KH02", "KH09", "KH02"]
# min_orders = 1
# Code AI: ["KH09", "KH02"]
# Ket qua dung: ["KH02", "KH09"]
#
# 2. PHAN TICH DO PHUC TAP CODE AI
#
# Vong lap ben ngoai chay n lan.
# Moi lan buyers.count(b) phai duyet n phan tu.
# So lan so sanh cua count trong truong hop n ma khac nhau:
# n * n = n^2.
#
# Phep kiem tra b not in result cung phai tim trong list.
# Trong truong hop xau nhat, result co O(n) phan tu.
# Tong chi phi cua phep kiem tra nay co the la O(n^2).
#
# Thoi gian toan ham AI: O(n^2).
# Bo nho phu that: O(n), do co list result.
# Khong phai O(n) va O(1) nhu AI giai thich.
#
# 3. GIAI PHAP THU HAI
#
# Tao list moi da chuan hoa.
# Sap xep list de cac ma giong nhau nam canh nhau.
# Duyet list va dem cac ma trung nhau lien tiep.
# Neu so don >= min_orders thi them ma vao ket qua.
#
# Khong su dung set, dict hoac collections.
#
# Chuan hoa: O(n).
# Sap xep: O(n log n).
# Dem cac ma lien tiep: O(n).
# Tong thoi gian: O(n log n).
# Bo nho phu: O(n).
#
# 4. SO SANH HAI GIAI PHAP
#
# Tieu chi                  Dung count()     Sap xep va dem
# Thoi gian                 O(n^2)           O(n log n)
# Bo nho phu                O(n)             O(n)
# 50.000 don                Cham             Nhanh
# Do de doc                 De               Can hieu sap xep
# Gian hang 100 don         Dung duoc         Dung duoc
# Gian hang 50.000 don      Khong phu hop     Phu hop
#
# Chon loyal_customers_fast cho bao cao quy
# vi gian hang co the co 50.000 don.
#
# 5. NHAT KY GIU - SUA - LOAI BO
#
# Giu:
# - Ten ham loyal_customers.
# - Tham so buyers va min_orders.
# - Vong lap duyet tung ma khach.
# - result.append(b) de them khach du dieu kien.
#
# Sua:
# - Chuan hoa ma bang strip().upper().
# - Doi > thanh >=.
# - Sap xep result truoc khi return.
#
# Loai bo:
# - Nhan dinh O(n), O(1) cua code AI vi khong chinh xac.
#
# Bo sung:
# - loyal_customers_fast de xu ly du lieu lon.
#
# 6. BO DU LIEU KIEM THU
#
# Test 1:
# buyers = ["KH01", "KH01"], min_orders = 2
# Dung: ["KH01"]
#
# Test 2:
# buyers = ["KH03", "kh03 ", "KH03", "kh03 "], min_orders = 1
# Dung: ["KH03"]
#
# Test 3:
# buyers = ["KH09", "KH02", "KH09", "KH02"], min_orders = 1
# Dung: ["KH02", "KH09"]
#
# Test 4:
# buyers = ["KH01", " kh01", "KH01"], min_orders = 2
# Dung: ["KH01"]
#
# Test 5:
# buyers = ["kh07", "KH07", "kh07"], min_orders = 2
# Dung: ["KH07"]
#
# Test 6:
# buyers = ["KH01", "KH02", "KH03"], min_orders = 2
# Dung: []
#
# Test 7:
# buyers = [], min_orders = 1
# Dung: []
#
# 7. KIEM CHUNG SAU KHI SUA
#
# Ca hai ham phai cho ket qua dung voi ca 7 bo du lieu.
# Ca hai ham khong duoc sua list buyers ban dau.
# Ma khach phai duoc viet hoa va bo khoang trang.
# Ket qua phai duoc sap xep tang dan.
#
# 8. DO THOI GIAN
#
# Tao du lieu 50.000 don cua 25.000 khach.
# Moi khach co 2 don.
# Chay ca hai ham va do bang time.perf_counter().
# Ghi thoi gian thuc te tren may vao bao cao.
#
# Khong tu dien thoi gian benchmark neu chua chay tren may.
#
# 9. KET LUAN
#
# Khong su dung nguyen ban code AI vi co loi nghiep vu
# va phan tich Big-O khong chinh xac.
# Chon loyal_customers_fast cho bao cao quy
# vi phu hop voi gian hang co 50.000 don.


def loyal_customers(buyers, min_orders):
    normalized_buyers = [b.strip().upper() for b in buyers]
    result = []

    for b in normalized_buyers:
        if normalized_buyers.count(b) >= min_orders and b not in result:
            result.append(b)

    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    normalized_buyers = [b.strip().upper() for b in buyers]
    normalized_buyers.sort()

    result = []
    n = len(normalized_buyers)
    i = 0

    while i < n:
        j = i + 1

        while j < n and normalized_buyers[j] == normalized_buyers[i]:
            j += 1

        if j - i >= min_orders:
            result.append(normalized_buyers[i])

        i = j

    return result


if __name__ == "__main__":
    test_cases = [
        ("Test 1 - Dung nguong", ["KH01", "KH01"], 2),
        ("Test 2 - Chu thuong va khoang trang", ["KH03", "kh03 ", "KH03", "kh03 "], 1),
        ("Test 3 - Thu tu ma khach", ["KH09", "KH02", "KH09", "KH02"], 1),
        ("Test 4 - Khoang trang dau ma", ["KH01", " kh01", "KH01"], 2),
        ("Test 5 - Chu hoa chu thuong", ["kh07", "KH07", "kh07"], 2),
        ("Test 6 - Khong du nguong", ["KH01", "KH02", "KH03"], 2),
        ("Test 7 - Danh sach rong", [], 1)
    ]

    for name, buyers, min_orders in test_cases:
        original = buyers[:]

        print("\n" + name)
        print("Danh sach don:", buyers)
        print("Ket qua loyal_customers:", loyal_customers(buyers, min_orders))
        print("Ket qua loyal_customers_fast:", loyal_customers_fast(buyers, min_orders))
        print("Danh sach goc khong doi:", buyers == original)
