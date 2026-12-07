def digital_root(n):
    n = abs(n)
    if n < 10:
        return n
    return digital_root(sum(int(digit) for digit in str(n)))


number = 9875

print(f"Цифровий корінь: {digital_root(number)}")
