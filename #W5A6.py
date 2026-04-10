#W5A6
# Viết hàm tính giai thừa. Nhập vào số nguyên n, trả về giai thừa của n (n!) 
def giaithua(n):
    i=1
    for j in range(1, n+1):
        i*=j
    return i
n= int(input())
print(giaithua(n))
