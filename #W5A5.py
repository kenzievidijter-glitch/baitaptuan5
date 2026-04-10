#W5A5
#Viết hàm đưa vào một list số nguyên và một số nguyên dương k. 
#Hãy tìm và trả về vị trí của phần tử đầu tiên trong list có giá trị lớn hơn k. 
#Nếu không có phần tử nào thỏa mãn điều kiện, hàm trả về -1.
def vi_tri_lon_hon_k(lst, k):
    for i in range(len(lst)):
        if lst[i]>k:
            return i
    return -1
lst= list(map(int, input().split()))
k= int(input())
print(vi_tri_lon_hon_k(lst, k))