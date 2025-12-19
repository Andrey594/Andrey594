
# Обратное преобразование Фурье
filtered_signal = np.real(np.fft.ifft(filtered_spectrum))

# Вывод графиков
plt.figure(figsize=(14, 8))

plt.subplot(2, 2, 1)
plt.plot(t, additive_mixture, label='Исходная смесь', color='red', alpha=0.7)
plt.title('Исходная аддитивная смесь')
plt.xlabel('Время / Индекс')
plt.ylabel('Амплитуда')
plt.grid(True)
plt.legend()

plt.subplot(2, 2, 2)
plt.plot(freqs_full[:N//2], np.abs(fft_result[:N//2]), label='Исходный спектр', color='blue')
plt.title('Исходный амплитудный спектр')
plt.xlabel('Частота (Гц)')
plt.ylabel('Амплитуда')
plt.grid(True)
plt.legend()

plt.subplot(2, 2, 3)
plt.plot(freqs_full[:N//2], np.abs(filtered_spectrum[:N//2]), label='Отфильтрованный спектр', color='green')
plt.title('Амплитудный спектр после фильтрации')
plt.xlabel('Частота (Гц)')
plt.ylabel('Амплитуда')
plt.grid(True)
plt.legend()

plt.subplot(2, 2, 4)
plt.plot(t, filtered_signal, label='Отфильтрованный сигнал', color='blue')
plt.plot(t, additive_mixture, label='Исходная смесь', color='red', alpha=0.5)
plt.title('Сравнение: исходная vs отфильтрованная')
plt.xlabel('Время / Индекс')
plt.ylabel('Амплитуда')
plt.grid(True)
plt.legend()