import numpy as np
import matplotlib.pyplot as plt

temps = np.array([18, 20, 15, 17, 22, 24, 19])
days = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс']

print(f"\nСредняя температура: {np.mean(temps)} °C")
print(f"Минимальная температура: {np.min(temps)} °C")
print(f"Максимальная температура: {np.max(temps)} °C")

plt.plot(days, temps, marker="o")
plt.title("График температуры за неделю")
plt.xlabel("Дни недели")
plt.ylabel("Температура")
plt.legend(temps)
plt.grid(True)
plt.show()

plt.savefig("weather_report.png")
print("График сохранён как weather_report.png")