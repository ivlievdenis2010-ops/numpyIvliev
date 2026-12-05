import numpy as np

t = np.loadtxt('temps_10days.txt', comments='#')

print('2:')
print('Средняя:', np.mean(t))
print('Минимальная:',np.min(t))
print('Максимальная:',np.max(t))
print()

print('3:')
print('Жарко:',(t > 25).sum())
print('Холодно:',(t < 18).sum())
print()

print('4:')
days = t.reshape(10, 24)
mean_days = days.mean(axis=1)
for i in range(10):
    print(f'День {i+1}: {mean_days[i]}')
print()

print('5:')
index = t.argmax()
print('День:', index // 24 + 1)
print('Час:', index % 24 + 1)
print('Температура:', t[index])
print()

print('6:')
mean_t = t.mean()
std_t = t.std()
mask = np.abs(t - mean_t) > 3 * std_t
print('Количество аномалий:', mask.sum())
print('Какие:')
for x in t[mask]:
    print(x)