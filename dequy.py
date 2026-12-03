def tongChan(n):
    if (n < 2):
        return 0
    if n % 2 != 0:
        return tongChan(n-1)
    else:
        return n + tongChan(n-2)
    
n = 10
print(f"Tổng chẵn từ 1 đến 10: {tongChan(n)}")