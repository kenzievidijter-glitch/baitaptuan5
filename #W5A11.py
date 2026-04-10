#W5A11 Viết hàm is_product_divisible_by_10(a, b) trả về True nếu tích a*b chia hết cho 10, ngược lại False
def is_product_divisible_by_10(a, b):
    if (a*b)%10==0:
        return True
    else:
        return False
a,b= map(int, input().split())
print(is_product_divisible_by_10(a,b))