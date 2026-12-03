f1 = [
    [8, 10],
    [12, 8],
    [10, 8],
    [4, 12]
]

f2 = [
    [100, 160],
    [120, 140],
    [110, 150],
    [150, 120]
]

u1 = 1 / 4
u2 = 3 / 4
l = 0.7

p = [0.3, 0.3, 0.25, 0.15]

hl1 = []
hl2 = []

for i in range(2):
    col = [f1[j][i] for j in range(4)]
    b = sum(col[j] * p[j] for j in range(4))
    w = max(col)
    hl1.append(l * b + (1 - l) * w)

for i in range(2):
    col = [f2[j][i] for j in range(4)]
    b = sum(col[j] * p[j] for j in range(4))
    w = min(col)
    hl2.append(l * b + (1 - l) * w)

print("Згортка Ходжеса-Лемана для F1-:",
      [round(x, 3) for x in hl1])

print("Згортка Ходжеса-Лемана для F2+:",
      [round(x, 3) for x in hl2])

norm1 = []
norm2 = []

for x in hl1:
    n = (max(hl1) - x) / (max(hl1) - min(hl1))
    norm1.append(n)

for x in hl2:
    n = (x - min(hl2)) / (max(hl2) - min(hl2))
    norm2.append(n)

print("Нормалізований F1:",
      [round(x, 3) for x in norm1])

print("Нормалізований F2:",
      [round(x, 3) for x in norm2])

f_zag = []

for i in range(2):
    val = u1 * norm1[i] + u2 * norm2[i]
    f_zag.append(val)

print("Інтегральна оцінка:",
      [round(x, 3) for x in f_zag])

best = f_zag.index(max(f_zag)) + 1

print(f"Оптимальне рішення: x{best}")