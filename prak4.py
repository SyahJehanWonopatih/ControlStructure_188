n = int(input("Masukkan nilai n untuk mencetak bilangan ganjil:"))

print("Bilangan ganjil hingga", n, ":")
for i in range(n + 1):
    if i % 2 != 0:
        print(i, end=' ')