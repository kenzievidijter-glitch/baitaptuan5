#W5A2 Viết hàm hoán đổi hai số nguyên. def swap(a, b) -> Tuple[int, int]: 
def swap(a, b)-> tuple[int, int]:
    return b, a
a= int(input())
b= int(input()) 
if __name__=="__main__":
    print(*swap(a, b))