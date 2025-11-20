val = 0xCAFE

last4 = val & 0xF
count_bits = bin(last4).count("1")
condition = count_bits >= 3

reverse_bytes = ((val >> 8) & 0xFF) | ((val & 0xFF) << 8)

rotate4 = ((val >> 4) | (val << 12)) & 0xFFFF

print(condition)
print(hex(reverse_bytes))
print(hex(rotate4))
