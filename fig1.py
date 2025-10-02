# =============================
# Схема "Связь стандартов с ТО РТК"
# Зависимости: networkx, matplotlib
# pip install networkx matplotlib
# =============================

import matplotlib.pyplot as plt
import networkx as nx

# --- Данные ---
international = [
    "ISO 10218-1/-2 (2025)",
    "ISO/TS 15066:2016",
    "ISO 13849-1:2023",
    "IEC 62061:2021",
    "IEC 61508",
]

gost_current = [
    "ГОСТ Р 60.0.0.4-2023",
    "ГОСТ Р 60.0.0.14-2024",
    "ГОСТ Р 60.0.0.16-2024",
    "ГОСТ Р 60.0.0.17-2024",
    "ГОСТ Р 60.4.0.1-2024",
    "ГОСТ Р 71063-2023",
]

gost_future = [
    "ГОСТ Р 60.6.2.2-2025",
    "ПНСТ 1002-2025",
    "ГОСТ Р Наземные РТК (проект)",
    "ГОСТ Р Транспортные РТК (испытания)",
    "ГОСТ Р СМК для РТК (проект)",
]

center = "ТО РТК"

# --- Граф ---
G = nx.DiGraph()
G.add_node(center)

for node in international + gost_current + gost_future:
    G.add_node(node)
    G.add_edge(node, center)

# --- Размещение узлов (фиксируем seed для воспроизводимости) ---
pos = nx.spring_layout(G, seed=42, k=1.2)

# --- Рисование ---
plt.figure(figsize=(14, 10))

nx.draw_networkx_nodes(
    G, pos, nodelist=international, node_color="lightblue", node_size=2000,
    label="Международные стандарты"
)
nx.draw_networkx_nodes(
    G, pos, nodelist=gost_current, node_color="lightgreen", node_size=2000,
    label="Действующие ГОСТ"
)
nx.draw_networkx_nodes(
    G, pos, nodelist=gost_future, node_color="lightcoral", node_size=2000,
    label="Перспективные ГОСТ"
)
nx.draw_networkx_nodes(
    G, pos, nodelist=[center], node_color="gold", node_size=2500,
    label="Центральный объект"
)

nx.draw_networkx_edges(G, pos, arrowstyle="->", arrowsize=14, edge_color="gray")
nx.draw_networkx_labels(G, pos, font_size=9, font_family="sans-serif")

plt.title("Связь стандартов с техническим обслуживанием РТК", fontsize=14)
plt.legend(scatterpoints=1, loc="best")
plt.axis("off")

# Сохранить в файл (по желанию)
plt.tight_layout()
plt.savefig("standards_to_rtk_maintenance.png", dpi=200)
plt.show()
