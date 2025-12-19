import numpy as np
import matplotlib.pyplot as plt

# Параметры
length = 200            # Длина массива
num_sinusoids = 4      # Число синусоид
amplitudes = [6, 3, 4, 2]  # Амплитуды синусоид
frequencies = [1, 3, 5, 9]  # Частоты синусоид

# Временной массив
t = np.linspace(0, 1, length)

# Генерация аддитивной смеси синусоид
signal = np.zeros(length)
for i in range(num_sinusoids):
    signal += amplitudes[i] * np.sin(2 * np.pi * frequencies[i] * t)

# Генерация равномерного шума
noise = np.random.uniform(-0.5, 0.5, length)

# Смешивание сигналов и шума
mixed_signal = signal + noise

# FFT и IFFT для смешанного сигнала
fft_mixed_signal = np.fft.fft(mixed_signal)
ifft_mixed_signal = np.fft.ifft(fft_mixed_signal)

# Разница между FFT и IFFT
difference_fft_ifft = fft_mixed_signal - ifft_mixed_signal

# Визуализация результатов
plt.figure(figsize=(12, 10))

# Спектр после FFT
plt.subplot(3, 1, 1)
plt.plot(np.abs(fft_mixed_signal), label='Спектр FFT', color='blue')
plt.title('Спектр FFT смешанного сигнала')
plt.xlabel('Частота (Гц)')
plt.ylabel('Амплитуда')
plt.legend()
plt.grid()

# Спектр после IFFT
plt.subplot(3, 1, 2)
plt.plot(ifft_mixed_signal.real, label='Результат IFFT', color='orange')
plt.title('Результат IFFT смешанного сигнала')
plt.xlabel('Время')
plt.ylabel('Амплитуда')
plt.legend()
plt.grid()

# Разница между FFT и IFFT
plt.subplot(3, 1, 3)
plt.plot(difference_fft_ifft.real, label='Разница (FFT - IFFT)', color='green')
plt.title('Разница между FFT и IFFT')
plt.xlabel('Частота (Гц)')
plt.ylabel('Амплитуда')
plt.legend()
plt.grid()

plt.tight_layout()
plt.show()
