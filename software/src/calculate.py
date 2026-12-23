import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from pathlib import Path
from scipy.stats import t

p = Path(__file__).resolve().parent
raw_dir = Path(__file__).resolve().parents[2] / 'data' / 'raw'
raw = pd.concat([pd.read_csv(f) for f in sorted(raw_dir.glob('exp-0*.csv'))])

g = raw.groupby('U_set_V')
x = g.v_anem_m_s.mean().to_numpy()
y = g.collection_pct.mean().to_numpy()
h = t.ppf(0.975, 2) / np.sqrt(3)
ex = h * g.v_anem_m_s.std().to_numpy()
ey = h * g.collection_pct.std().to_numpy()

R = 0.0205
L = 0.093
S = np.pi * R**2
A = 0.029 * 0.080
mu = 1.81e-5
rho = 600.0
d = 20e-6

K = rho * d * d * L * S / (9 * mu * R**2 * A)
f = lambda v: 100 * (-np.expm1(-K * v))
z = np.linspace(0, 8.5, 500)

a, b = np.polyfit(x, y, 1)
r2 = 1 - ((y - a * x - b) ** 2).sum() / ((y - y.mean()) ** 2).sum()
diff = f(x) - y

print(K, a, b, r2, abs(diff).mean(), np.sqrt(np.mean(diff**2)))
print(np.c_[x, y, f(x), diff, ex, ey])
print('Re', 1.2 * d * (rho * d * d / (18 * mu) * 8**2 / R) / mu)

pd.DataFrame(
    dict(U=g.size().index, v=x, eta=y, CI_v=ex, CI_eta=ey, theory=f(x), difference=diff)
).to_csv(p / 'summary.csv', index=False)

for name in ['theory', 'comparison', 'empirical']:
    fig, ax = plt.subplots(figsize=(8, 4.7))
    ax.set(xlabel='Скорость на выходе вентилятора, м/с', ylabel='Доля сбора, %', xlim=(0, 8.6), ylim=(0, 105))
    ax.grid(alpha=0.25)
    if name != 'empirical':
        ax.plot(z, f(z), label=f'Идеализированная модель, K = {K:.3f} с/м')
    if name != 'theory':
        ax.errorbar(x, y, xerr=ex, yerr=ey, fmt='o-', capsize=4, label='Средние CSV; условные интервалы 95%')
    if name == 'empirical':
        ax.plot(x, a * x + b, '--', label='Линейная аппроксимация')
    ax.legend()
    fig.tight_layout()
    fig.savefig(p / (name + '.png'), dpi=300)
    plt.close(fig)
