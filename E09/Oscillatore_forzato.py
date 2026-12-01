from scipy import integrate
import numpy as np
import matplotlib.pyplot as plt

def funzione(r, t, gamma, omega0, m, f, omegaf):
    dxdt = r[1]
    dydt = -2 * gamma * r[1] - (omega0 ** 2) * r[0] + f(t, omegaf) / m
    return (dxdt, dydt)

def sinusoidale(t, omegaf):
    return 2 * np.sin(omegaf * t)

def doppia_sinusoide(t, omegaf):
    return 2 * np.sin(omegaf * t) + np.sin(2 * omegaf * t)

def esponenziale(t, omegaf, tau):
    return 2 * ((t/tau) **2) * np.exp(-t/tau)

# Parametri
x0 = 0
y0 = 0
m = 0.5   # Kg
k = 3.0   # N/m
c = 0.5   # Ns/m
omegaf = 3.0
gamma = c / (2 * m)
omega0 = np.sqrt(k / m)
tauu = 1

yinit = (x0, y0)


time_vec = np.linspace(0, 10, 500)

yarr = integrate.odeint(funzione, yinit, time_vec, args=(gamma, omega0, m, sinusoidale, omegaf))
yf = sinusoidale(time_vec, omegaf)
yff = doppia_sinusoide(time_vec, omegaf)
yfff = esponenziale(time_vec, omegaf, tauu)


# Grafico sinusoidale
fig1, ax1 = plt.subplots(3, 1, figsize=(9, 8), sharex=True)

ax1[0].plot(time_vec, yarr[:, 0], color='tab:blue', label='Posizione x(t)')
ax1[0].set_ylabel('x [m]')
ax1[0].legend(loc='upper right', fontsize=11)
ax1[0].grid(True)

ax1[1].plot(time_vec, yarr[:, 1], color='tab:orange', label='Velocità v(t)')
ax1[1].set_ylabel('v [m/s]')
ax1[1].legend(loc='upper right', fontsize=11)
ax1[1].grid(True)

ax1[2].plot(time_vec, yf, color='tab:green', label='Forzante F(t)')
ax1[2].set_ylabel('F [N]')
ax1[2].set_xlabel('Tempo [s]')
ax1[2].legend(loc='upper right', fontsize=11)
ax1[2].grid(True)

fig1.suptitle(rf'Funzione sinusoidale ($\omega_f = {omegaf}$ rad/s)', fontsize=13)
plt.tight_layout()


# Ampiezza sinusoidale
omegas = np.linspace(0.1, 6.0, 100)
time_regime = np.linspace(0, 30, 1500)  # Tempo lungo per esaurire il transitorio
ampiezze_max = []

for wf in omegas:
    sol = integrate.odeint(funzione, yinit, time_regime, args=(gamma, omega0, m, sinusoidale, wf))
    # Prende la seconda metà della simulazione (regime stazionario)
    x_regime = sol[len(time_regime)//2:, 0]
    ampiezze_max.append(np.max(np.abs(x_regime)))

ampiezze_max = np.array(ampiezze_max)
omega_res = omegas[np.argmax(ampiezze_max)]
amp_picco = np.max(ampiezze_max)

fig2, ax2 = plt.subplots(figsize=(9, 5))
ax2.plot(omegas, ampiezze_max, color='tab:purple', linewidth=2, label=r'Ampiezza massima $A(\omega_f)$')
ax2.axvline(omega_res, color='tab:red', linestyle='--', label=rf'Risonanza $\omega_{{res}} \approx {omega_res:.2f}$ rad/s ($A_{{max}} \approx {amp_picco:.2f}$ m)')
ax2.set_title(r'Curva di risonanza: Ampiezza massima in funzione di $\omega_f$')
ax2.set_xlabel(r'$\omega_f$ [rad/s]')
ax2.set_ylabel('Ampiezza massima $A$ [m]')
ax2.legend(fontsize=11)
ax2.grid(True)
plt.tight_layout()

# Grafico Forze
fig3, ax3 = plt.subplots(3, 1, figsize=(9, 8), sharex=True)

ax3[0].plot(time_vec, yf, color='tab:blue', label='Posizione x(t)')
ax3[0].set_ylabel('x [m]')
ax3[0].legend(loc='upper right', fontsize=11)
ax3[0].grid(True)

ax3[1].plot(time_vec, yff, color='tab:orange', label='Velocità v(t)')
ax3[1].set_ylabel('v [m/s]')
ax3[1].legend(loc='upper right', fontsize=11)
ax3[1].grid(True)

ax3[2].plot(time_vec, yfff, color='tab:green', label='Forzante F(t)')
ax3[2].set_ylabel('F [N]')
ax3[2].set_xlabel('Tempo [s]')
ax3[2].legend(loc='upper right', fontsize=11)
ax3[2].grid(True)

fig1.suptitle(rf'Forze di diverse funzioni($\omega_f = {omegaf}$ rad/s)', fontsize=13)
plt.tight_layout()

plt.show()
