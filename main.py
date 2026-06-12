import matplotlib.pyplot as plt

# Anos analisados
anos = [2019, 2020, 2021, 2022, 2023, 2024, 2025]

# Dados simulados
informatica_media = [68, 70, 72, 74, 73, 75, 77]
informatica_corte = [75, 76, 78, 80, 79, 81, 83]

agronomia_media = [60, 62, 63, 65, 66, 67, 68]
agronomia_corte = [68, 69, 71, 72, 73, 74, 75]

administracao_media = [64, 65, 67, 68, 69, 70, 71]
administracao_corte = [72, 73, 74, 76, 75, 77, 78]

# ==========================
# Gráfico 1 - Informática
# ==========================
plt.figure(figsize=(8, 4))
plt.plot(anos, informatica_media, marker='o', label='Média')
plt.plot(anos, informatica_corte, marker='s', label='Nota de Corte')
plt.title('Curso Técnico em Informática')
plt.xlabel('Ano')
plt.ylabel('Nota')
plt.grid(True)
plt.legend()
plt.show()

# ==========================
# Gráfico 2 - Agronomia
# ==========================
plt.figure(figsize=(8, 4))
plt.plot(anos, agronomia_media, marker='o', label='Média')
plt.plot(anos, agronomia_corte, marker='s', label='Nota de Corte')
plt.title('Curso Técnico em Agronomia')
plt.xlabel('Ano')
plt.ylabel('Nota')
plt.grid(True)
plt.legend()
plt.show()

# ==========================
# Gráfico 3 - Administração
# ==========================
plt.figure(figsize=(8, 4))
plt.plot(anos, administracao_media, marker='o', label='Média')
plt.plot(anos, administracao_corte, marker='s', label='Nota de Corte')
plt.title('Curso Técnico em Administração')
plt.xlabel('Ano')
plt.ylabel('Nota')
plt.grid(True)
plt.legend()
plt.show()
