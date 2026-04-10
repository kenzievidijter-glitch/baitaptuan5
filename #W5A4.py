#W5A4 VIết hàm kiểm tra một số có phải số hoàn hảo hay không, xử lý trên dữ liệu kiểu số nguyên
def hoan_hao(n):
    if n<1:
        return False
    tong=0
    for i in range(1, n):
        if n%i==0:
            tong+=i
    return tong==n
n= int(input())
print(hoan_hao(n))
