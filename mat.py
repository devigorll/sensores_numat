import main as m
import numpy as np
import matplotlib.pyplot as plt

# Criando a sequência de horas para o eixo X
eixo_x = np.arange(24) 

# Criando a moldura com 1 linha e 2 colunas
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

# --- GRÁFICO 1: Produção por Hora (ax1) ---
# Note o uso de .plot() em vez de .plt()
ax1.plot(eixo_x, m.sensorA, label="Sensor A", color="blue", linewidth=1.5)
ax1.plot(eixo_x, m.sensorB, label="Sensor B", color="orange", linewidth=1.5)

# Adicionando a meta de produção que você tinha no código original
ax1.axhline(y=35, color="green", linestyle="--", label="Meta (35 peças/h)")

ax1.set_title("Produção por Hora", fontsize=14)
ax1.set_xlabel("Horas")
ax1.set_ylabel("Peças produzidas")
ax1.set_facecolor("#222222") # Mantendo seu estilo dark
ax1.legend()
ax1.grid(True, alpha=0.2)

# --- GRÁFICO 2: Histograma de Eficiência (ax2) ---
ax2.hist(m.sensorA + m.sensorB, bins=8, color="green", edgecolor="white", alpha=0.7)

ax2.set_title("Distribuição da Eficiência Total", fontsize=14)
ax2.set_xlabel("Soma da Produção (A+B)")
ax2.set_ylabel("Frequência (Ocorrências)")
ax2.grid(axis='y', linestyle='--', alpha=0.6)

plt.tight_layout() 
plt.show()