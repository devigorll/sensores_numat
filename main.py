import numpy as np
import random as rd
import matplotlib.pyplot as plt

sensorA = np.array([ rd.randint(0, 40) for i in range(24)])
sensorB = np.array([ rd.randint(0, 40) for i in range(24)])

sensorA[9] = 0
sensorA[10] = 0
sensorA[11] = 0

sensorB[19] = np.random.randint(400, 500)

eficiencia = (sensorA + sensorB)

# Sensor A sem os valores 0
for i in range(len(sensorA)):
    if sensorA[i] == 0:
        sensorA[i] = np.median(sensorA)




# Média dos sensores
mediaA = np.mean(sensorA)
mediaB = np.mean(sensorB)

# Sustituindo valores acima do sensor B acima de 150 pela mediana
medianaB = np.median(sensorB)

for i in range(len(sensorB)):
    if sensorB[i] > 150:
        sensorB[i] = medianaB

sensorC = sensorA - sensorB

print("\n")
print(sensorA)
print("\n")
print(sensorB)
print("\n")
print(eficiencia.reshape(4, 6))