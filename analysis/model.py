"""Reproduce the statistical analysis of the model dataset in report/main.tex.
Does not read or modify the original experiment records.
"""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import t, linregress
from scipy.special import expit

OUT = Path(__file__).resolve().parent / 'figures'
OUT.mkdir(exist_ok=True)
U = np.array([4.50,5.25,6.00,6.75,7.50])
v = np.array([[3.63,3.12,3.45],[4.32,3.92,3.76],[4.72,5.04,4.94],[7.81,6.91,7.18],[7.76,8.35,7.89]])
e = np.array([[12.76,7.41,9.47],[14.12,17.92,19.29],[22.87,23.91,16.61],[46.84,36.72,40.43],[39.86,45.91,42.24]])
D=0.041; S=0.00232; F=0.785*D**2; mu=1.81e-5; rho_p=600; rho_g=1.2
C=4.5*np.sqrt(3.5*1930*D*mu/(0.6*22.2e-6*rho_p))
n=v.shape[1]; k=t.ppf(.975,n-1)
vm=v.mean(1); em=e.mean(1); sv=v.std(1,ddof=1); se=e.std(1,ddof=1)
hv=k*sv/np.sqrt(n); he=k*se/np.sqrt(n); q=60*S*vm
reg=linregress(vm,em)
def eta(Q,d):
    d50=C/np.sqrt(Q/(60*F))
    return 100*expit(1.655*(np.log10(d/d50)/.658-.01868))
def dp(Q): return 120*(Q/(60*F)/3.5)**2*rho_g*(Q/(60*F))**2/2
pred=reg.intercept+reg.slope*vm; theory=eta(q,20)
with (OUT/'summary.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['U_V','v_mean_m_s','v_sd_m_s','v_CI95_m_s','Q_indicator_m3_min','eta_mean_pct','eta_sd_pp','eta_SE_pp','eta_CI95_pp','eta_fit_pct','eta_theory_pct','residual_pp','abs_theory_difference_pp'])
    w.writerows(zip(U,vm,sv,hv,q,em,se,se/np.sqrt(n),he,pred,theory,em-pred,abs(em-theory)))
print(f't={k:.6f}; slope={reg.slope:.6f}; intercept={reg.intercept:.6f}; R2={reg.rvalue**2:.6f}; p={reg.pvalue:.6g}; RMSE={np.sqrt(np.mean((em-pred)**2)):.6f}')
print(f'MAE theory={np.mean(abs(em-theory)):.6f}; RMSE theory={np.sqrt(np.mean((em-theory)**2)):.6f}')
print(f'Qopt={60*F*3.5:.6f}; Qmax={60*F*(530*3.5**2/72)**.25:.6f}')
def save(name):
    plt.grid(alpha=.22); plt.legend(); plt.tight_layout(); plt.savefig(OUT/name,dpi=180); plt.close()
x=np.linspace(vm.min(),vm.max(),200); xx=np.linspace(.1,9,400)
plt.figure(figsize=(8,5)); plt.errorbar(vm,em,xerr=hv,yerr=he,fmt='o',capsize=4,label='Модельные средние ± 95% ДИ'); plt.plot(x,reg.intercept+reg.slope*x,label='МНК'); plt.xlabel('Скорость, м/с'); plt.ylabel('Доля сбора, %'); save('cyclone_student.png')
plt.figure(figsize=(8,5));
for d in [20,50,100]: plt.plot(xx,eta(60*S*xx,d),label=f'{d} мкм')
plt.xlabel('Условная скорость, м/с'); plt.ylabel('Теоретическая эффективность, %'); save('cyclone_theory.png')
plt.figure(figsize=(8,5)); plt.errorbar(vm,em,xerr=hv,yerr=he,fmt='o',capsize=4,label='Модельные средние ± 95% ДИ'); plt.plot(xx,eta(60*S*xx,20),label='Теория: 20 мкм, герметичный тракт'); plt.plot(x,reg.intercept+reg.slope*x,'--',label='МНК'); plt.xlabel('Скорость, м/с'); plt.ylabel('Доля сбора / эффективность, %'); save('comparison.png')
qq=np.linspace(.015,1.2,400); plt.figure(figsize=(8,5)); plt.plot(qq,dp(qq),label='Расчёт ЦН-15'); plt.axhline(530,ls='--',label='Лимит системы'); plt.yscale('log'); plt.xlabel('Расход через циклон, м³/мин'); plt.ylabel('Перепад давления, Па'); save('cyclone_pressure.png')
