import numpy as np
import matplotlib.pyplot as plt

# Формируем и рисуем массив с синусоидальным сигналом:
ampl = (6, 7, 3, 1)  # Амплитуда сигнала
f0 = (1, 2, 8, 7)     # Частота сигнала
min_limit_x = 0       # Наименьшее значение оси x
max_limit_x = 10       # Набольшее значение оси x
N = 200               # Длина массива
num_sinusoids = 4  

# Частота дискретизации, отсчётов в секунду
fd = N / max_limit_x
x = np.linspace(min_limit_x, max_limit_x, N)  # Создаём ось

# Формируем синусоидальные сигналы
massive_sin1 = np.sum([a * np.sin(2 * np.pi * f * x) for a, f in zip(ampl, f0)], axis=0)
massive_sin2 = 2 * np.sum([a * np.sin(2 * np.pi * (f + 5) * x) for a, f in zip(ampl, f0)], axis=0)
add_sig = massive_sin1 + massive_sin2

# Рисуем полученный массив
plt.figure()
plt.plot(x, add_sig)
plt.title('Синусоидальный сигнал')
plt.xlabel('Время')
plt.ylabel('Амплитуда')
plt.grid("on")  # Сетка на графике

# Приведение отчётов к частотам
M = 4 * N
f_range = np.zeros(M)
for smp_ref in range(-int(M / 2), int(M / 2)):
    f_range[smp_ref] = (smp_ref / M) * fd

# Выполняем прямое преобразование Фурье
# Первый аргумент функции fft - массив с исходным сигналом
# Второй аргумент функции fft - длина выходного массива спектра
fft_result = np.fft.fft(add_sig, M) / N

# Полученный спектр - комплексный, график должен содержать только его модуль
# т.е. амплитудный спектр
mod_fftshift_result = abs(fft_result)

# Рисуем полученный массив
plt.figure()
plt.plot(f_range, mod_fftshift_result)
plt.title('Амплитудный спектр FFT')
plt.xlabel('Частота (Гц)')
plt.ylabel('Амплитуда')
plt.grid("on")  # Сетка на графике

plt.show()
