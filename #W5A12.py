#W5A12
#Viết hàm divide_with_remainder(dividend, divisor) trả về bộ (q, r) sao cho dividend = divisor*q + r và 0 <= |r| < |divisor|.
def divide_with_remainder(dividend, divisor):
    q= dividend//divisor
    r= dividend%divisor
    return q,r
dividend, divisor = map(int, input().split())
print(divide_with_remainder(dividend, divisor))

