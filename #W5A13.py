#W5A13 Viết hàm max_of_two(a, b) trả về số lớn hơn trong hai số. 
def max_of_two(a, b):
    if a>b:
        return a
    elif a<b:
        return b
    else:
        return a
a,b= map(int, input().split())
print(max_of_two(a,b))
