import numpy as np
import matplotlib.pyplot as plt

# Параметры
length = 200            # Длина массива
noise_param1 = -10     # Параметр шума 1 (минимум для равномерного шума)
noise_param2 = -2      # Параметр шума 2 (максимум для равномерного шума)
num_sinusoids = 4      # Число синусоид
amplitudes = [6, 7, 3, 1]  # Амплитуды синусоид
frequencies = [1, 2, 8, 7]  # Частоты синусоид

# Временной массив
t = np.linspace(0, 1, length)

# Генерация аддитивной смеси синусоид
signal = np.zeros(length)
for i in range(num_sinusoids):
    signal += amplitudes[i] * np.sin(2 * np.pi * frequencies[i] * t)

# Генерация равномерного шума
noise = np.random.uniform(noise_param1, noise_param2, length)

# Смешивание сигналов и шума
mixed_signal = signal + noise

# Функция для вычисления спектра
def plot_spectrum(signal, title, subplot_position):
    # Преобразование Фурье
    spectrum = np.fft.fft(signal)
    freqs = np.fft.fftfreq(len(signal))

    # Визуализация
    plt.subplot(3, 1, subplot_position)
    plt.plot(freqs, np.abs(spectrum), color='blue')
    plt.title(title)
    plt.xlabel('Частота (Гц)')
    plt.ylabel('Амплитуда')
    plt.grid()

# Визуализация сигналов
plt.figure(figsize=(10, 12))

# Спектр оригинального сигнала
plot_spectrum(signal, 'Спектр оригинального сигнала', 1)

# Спектр шума
plot_spectrum(noise, 'Спектр шума', 2)

# Спектр смешанного сигнала
plot_spectrum(mixed_signal, 'Спектр смешанного сигнала', 3)

plt.tight_layout()
plt.show()
