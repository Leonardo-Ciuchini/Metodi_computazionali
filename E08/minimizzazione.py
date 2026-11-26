import numpy as np
import pandas as pd
from scipy import optimize
import matplotlib.pyplot as plt
#==============================================================================================================
# FUNZIONI
#==============================================================================================================
def f_g1(x, A, mu, sigma, m, q):
    """Funzione gaussiana più polinomiale di primo grado."""
    return A * np.exp(-0.5 * ((x - mu) / sigma) ** 2) + m * x + q

def f_g2(x, B, sigma_1, C, sigma_2, mu, m, q):
    """Funzione gaussiana doppia più polinomiale di primo grado."""
    return B * np.exp(-0.5 * ((x - mu) / sigma_1) ** 2) + C * np.exp(-0.5 * ((x - mu) / sigma_2) ** 2) + m * x + q
#==============================================================================================================
# LETTURA E RACCOLTA DATI
#==============================================================================================================

dati = pd.read_csv('Jpsimumu.csv', comment='#')
e1 = dati.loc[:, 'E1'].to_numpy()
e2 = dati.loc[:, 'E2'].to_numpy()
px1 = dati.loc[:, 'px1'].to_numpy()
px2 = dati.loc[:, 'px2'].to_numpy()
py1 = dati.loc[:, 'py1'].to_numpy()
py2 = dati.loc[:, 'py2'].to_numpy()
pz1 = dati.loc[:, 'pz1'].to_numpy()
pz2 = dati.loc[:, 'pz2'].to_numpy()

#==============================================================================================================
# CALCOLO DELLA MASSA INVARIANTE
#==============================================================================================================

m_invariante = (np.sqrt((e1 + e2) ** 2 - ((px1 + px2) ** 2 + (py1 + py2) ** 2 + (pz1 + pz2) ** 2)))
m_i_loc = m_invariante[(m_invariante > 2.8) & (m_invariante < 3.4)]



#==============================================================================================================
# CREAZIONE GRAFICO DISTRIBUZIONE MASSA INVARIANTE
#==============================================================================================================

fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(m_invariante, bins=150, color='lightblue', edgecolor='black')
ins_ax = ax.inset_axes([0.52, 0.48, 0.42, 0.42])
ins_ax.hist(m_i_loc, bins=30, color='lightgreen', edgecolor='black')

ax.set_xlabel('Massa Invariante')
ax.set_ylabel('Frequenza')
ax.set_title('Distribuzione della Massa Invariante')

#==============================================================================================================
# PREPARAZIONE DATI PER IL FIT DELLA GAUSSIANA
#==============================================================================================================

# Estrazione dati per il fit della gaussiana
n_bins = 60
conteggi, bordi = np.histogram(m_i_loc, bins=n_bins, range=(2.8, 3.4))
x_centri = 0.5 * (bordi[:-1] + bordi[1:])
err_y = np.sqrt(np.maximum(1, conteggi))


#==============================================================================================================
# FIT GAUSSIANA SINGOLA
#==============================================================================================================

p0_g1 = [np.max(conteggi), 3.097, 0.03, 0.0, np.min(conteggi)]
popt_g1, pcov_g1 = optimize.curve_fit(f_g1, x_centri, conteggi, p0=p0_g1, sigma=err_y, absolute_sigma=True)
perr_g1 = np.sqrt(np.diag(pcov_g1))

y_fit_g1 = f_g1(x_centri, *popt_g1)
chi2_g1 = np.sum(((conteggi - y_fit_g1) / err_y) ** 2)
ndf_g1 = len(conteggi) - len(popt_g1)

print("=" * 55)
print("RISULTATI FIT CON GAUSSIANA SINGOLA (f_g1)")
print("=" * 55)
nomi_g1 = ["A", "mu [GeV/c^2]", "sigma [GeV/c^2]", "m", "q"]
for nome, val, err in zip(nomi_g1, popt_g1, perr_g1):
    print(f"{nome:16s} = {val:10.5f} +/- {err:.5f}")
print(f"Chi2 / ndf       = {chi2_g1:.2f} / {ndf_g1}  (Chi2 ridotto = {chi2_g1 / ndf_g1:.2f})\n")

#==============================================================================================================
# FIT GAUSSIANA DOPPIA
#==============================================================================================================

p0_g2 = [0.7 * np.max(conteggi), 0.02, 0.3 * np.max(conteggi), 0.05, 3.097, 0.0, np.min(conteggi)]
popt_g2, pcov_g2 = optimize.curve_fit(f_g2, x_centri, conteggi, p0=p0_g2, sigma=err_y, absolute_sigma=True)
perr_g2 = np.sqrt(np.diag(pcov_g2))
y_fit_g2 = f_g2(x_centri, *popt_g2)
chi2_g2 = np.sum(((conteggi - y_fit_g2) / err_y) ** 2)
ndf_g2 = len(conteggi) - len(popt_g2)

print("=" * 55)
print("RISULTATI FIT CON GAUSSIANA DOPPIA (f_g2)")
print("=" * 55)
nomi_g2 = ["B", "sigma1 [GeV/c^2]", "C", "sigma2 [GeV/c^2]", "mu [GeV/c^2]", "m", "q"]
for nome, val, err in zip(nomi_g2, popt_g2, perr_g2):
    print(f"{nome:16s} = {val:10.5f} +/- {err:.5f}")
print(f"Chi2 / ndf       = {chi2_g2:.2f} / {ndf_g2}  (Chi2 ridotto = {chi2_g2 / ndf_g2:.2f})\n")

#==============================================================================================================
# CREAZIONE GRAFICO FIT GAUSSIANA SINGOLA E DOPPIA
#==============================================================================================================
def plot_risultati_fit(x, y, yerr, y_fit, x_curva, y_curva, titolo):
    scarti = y - y_fit
    pull = scarti / yerr

    fig, (ax1, ax2, ax3) = plt.subplots(
        3, 1,
        figsize=(9, 8),
        sharex=True,
        gridspec_kw={"height_ratios": [3, 1, 1], "hspace": 0.08}
    )

    # Pannello 1: Dati e curva ottimizzata
    ax1.errorbar(x, y, yerr=yerr, fmt="o", markersize=4, color="black", label="Dati")
    ax1.plot(x_curva, y_curva, color="crimson", linewidth=2, label="Fit")
    ax1.set_ylabel("Eventi / bin")
    ax1.set_title(titolo)
    ax1.grid(True, alpha=0.3)
    ax1.legend()

    # Pannello 2: Scarto semplice (Dati - Fit)
    ax2.errorbar(x, scarti, yerr=yerr, fmt="o", markersize=4, color="steelblue")
    ax2.axhline(0, color="crimson", linestyle="--", linewidth=1)
    ax2.set_ylabel("Dati - Fit")
    ax2.grid(True, alpha=0.3)

    # Pannello 3: Scarto normalizzato ((Dati - Fit) / errore)
    ax3.scatter(x, pull, s=18, color="darkorange")
    ax3.axhline(0, color="crimson", linestyle="--", linewidth=1)
    ax3.axhline(1, color="gray", linestyle=":", linewidth=0.9)
    ax3.axhline(-1, color="gray", linestyle=":", linewidth=0.9)
    ax3.set_ylabel("(Dati - Fit) / $\\sigma$")
    ax3.set_xlabel("Massa Invariante [GeV/$c^2$]")
    ax3.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

# Creazione dei grafici per i fit
plot_risultati_fit(x_centri, conteggi, err_y, y_fit_g1, np.linspace(2.8, 3.4, 300), f_g1(np.linspace(2.8, 3.4, 300), *popt_g1), f"Fit con Gaussiana Singola (f_g1)$\\chi^2/ndf = {chi2_g1:.2f}/{ndf_g1}$")
plot_risultati_fit(x_centri, conteggi, err_y, y_fit_g2, np.linspace(2.8, 3.4, 300), f_g2(np.linspace(2.8, 3.4, 300), *popt_g2), f"Fit con Gaussiana Doppia (f_g2)$\\chi^2/ndf = {chi2_g2:.2f}/{ndf_g2}$")
