#W5A3 Viết hàm kiểm tra một số có phải là số nguyên tố hay không?
def nguyen_to(n):
    if n<2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n%i==0:
            return False
    return True
n= int(input())
print(nguyen_to(n))