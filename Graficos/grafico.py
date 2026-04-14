import pandas as pd
import matplotlib.pyplot as plt

dados = pd.read_csv("dados.csv")

plt.plot(dados["tempo"], dados["posicao"], marker='o')
plt.xlabel("Tempo (s)")
plt.ylabel("Posição X")
plt.title("Posição x Tempo")
plt.grid(True)
plt.show()