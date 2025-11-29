import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

plt.rcParams.update({
    'text.usetex': False,
    'font.family': 'DejaVu Sans',
    'font.size': 10,
    'axes.labelsize': 10,
    'axes.titlesize': 11,
    'legend.fontsize': 9,
    'xtick.labelsize': 9,
    'ytick.labelsize': 9,
    'figure.figsize': (6.2, 3.8),
    'lines.linewidth': 1.8,
    'lines.markersize': 6,
    'savefig.dpi': 300,
    'savefig.format': 'pdf',
    'savefig.bbox': 'tight',
    'savefig.pad_inches': 0.02,
})
sns.set_style("whitegrid")

df = pd.read_csv("results.csv")

# grafico 1 – Speedup Máximo Observado (N=2048, 8 threads, melhor schedule)
data2048 = df[df['size'] == 2048]
best8 = data2048.loc[data2048.groupby('type')['average_time'].idxmin()]
base1 = data2048[data2048['threads'] == 1].set_index(['type','schedule'])['average_time']

speedups = []
for _, row in best8.iterrows():
    t1 = base1.loc[row['type'], row['schedule']]
    speedups.append({'type': row['type'], 'speedup': t1 / row['average_time']})
spdf = pd.DataFrame(speedups)

plt.figure()
bars = plt.bar(spdf['type'], spdf['speedup'], color=['#1f77b4','#ff7f0e','#2ca02c','#d62728'], edgecolor='black', linewidth=0.8)
plt.ylabel('Speedup (relativo a 1 thread)')
plt.title('Speedup Máximo Alcançado (N=2048, 8 threads, melhor schedule)')
plt.ylim(0, 8.2)
plt.axhline(8, color='red', linestyle='--', linewidth=1.2, label='Ideal 8×')
for bar in bars:
    h = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, h + 0.15, f'{h:.2f}×', ha='center', va='bottom', fontweight='bold')
plt.legend()
plt.savefig('grafico1_speedup_maximo.pdf')
plt.close()

# Gráfico 2 -Impacto do Número de Threads (N=2048, schedule dynamic)
dyn = df[(df['size'] == 2048) & (df['schedule'] == 'dynamic')]
plt.figure()
for tipo in ['int', 'long long', 'float', 'double']:
    sub = dyn[dyn['type'] == tipo]
    plt.plot(sub['threads'], sub['average_time'], 'o-', label=tipo, markersize=7)
plt.yscale('log')
plt.xlabel('Número de threads')
plt.ylabel('Tempo Médio (s)')
plt.title('Impacto do Número de Threads (N=2048, schedule=dynamic)')
plt.legend(title='Tipo de dado')
plt.xticks([1,2,4,8])
plt.grid(True, which="both", ls=":", alpha=0.6)
plt.savefig('grafico2_threads_dynamic.pdf')
plt.close()

# Gráfico 3 – Impacto do Schedule (8 threads, N=2048)
t8 = df[(df['threads'] == 8) & (df['size'] == 2048)]
plt.figure()
sns.barplot(data=t8, x='type', y='average_time', hue='schedule', palette="colorblind", edgecolor='black', linewidth=0.8)
plt.ylabel('Tempo Médio de Execução (s)')
plt.title('Comparação entre Schedules (8 threads, N=2048)')
plt.legend(title='Schedule', loc='upper right')
plt.savefig('grafico3_schedule_8threads.pdf')
plt.close()

# gráfico 4 – Desvio Padrão (1 thread, N=2048)
t1 = df[(df['threads'] == 1) & (df['size'] == 2048)]
plt.figure()
bars = plt.bar(t1['type'], t1['standard_deviations_time'], color=['#1f77b4','#ff7f0e','#2ca02c','#d62728'], edgecolor='black', linewidth=0.8)
plt.ylabel('Desvio Padrão (s)')
plt.title('Desvio Padrão das 5 Repetições (N=2048, 1 thread)')
for bar in bars:
    h = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, h + 0.04, f'{h:.4f}', ha='center', va='bottom', fontsize=9)
plt.savefig('grafico4_desvio_padrao.pdf')
plt.close()