import numpy as np
from scipy.stats import gamma, norm

def SNHT(serie, n_period=10, dstr='norm', simulations=1000):
    """
    Standard Normal Homogeneity Test (SNHT)
    """
    serie = np.asarray(serie, dtype=float)
    n = len(serie)

    na_ind = np.isnan(serie)
    n_no_na = n - np.sum(na_ind)

    if n < 2 * n_period:
        raise ValueError("serie not long enough or n_period too long")

    i_ini = n_period
    i_fin = n - n_period

    serie_mean = np.nanmean(serie)
    serie_sd  = np.nanstd(serie)

    # For gamma distribution
    if dstr == 'gamma':
        serie_no_na = serie[~na_ind]
        delta = np.min(serie_no_na) - 1
        shifted = serie_no_na - delta
        # Fit gamma: scipy uses shape, loc, scale. R uses shape, rate.
        shape, loc, scale = gamma.fit(shifted, floc=0)

    serie_com = serie[~na_ind]
    serie_std = (serie - serie_mean) / serie_sd

    # Compute SNHT statistic t[i]
    t = np.zeros(i_fin)
    for i in range(i_ini, i_fin):
        z1 = np.nanmean(serie_std[:i])
        z2 = np.nanmean(serie_std[i:])
        i_no_na = i - np.sum(np.isnan(serie_std[:i]))
        t[i] = i_no_na * z1**2 + (n_no_na - i_no_na) * z2**2

    i_break = int(np.nanargmax(t))
    t_crit  = np.nanmax(t)

    # Monte Carlo simulations
    a_sim = np.zeros(simulations)

    rng = np.random.default_rng(14243)

    for j in range(simulations):

        if dstr == 'norm':
            aux = rng.normal(loc=serie_mean, scale=serie_sd, size=n_no_na)

        elif dstr == 'gamma':
            aux = rng.gamma(shape, scale=scale, size=n_no_na) + delta

        elif dstr == 'self':
            aux = rng.choice(serie_com, size=n_no_na, replace=True)

        else:
            raise ValueError("not supported dstr input")

        sd_aux = np.std(aux)
        if sd_aux == 0:
            continue

        aux = (aux - np.mean(aux)) / sd_aux

        t_aux = np.zeros(n_no_na)
        for i in range(n_period, n_no_na - n_period - 1):
            z1 = np.mean(aux[:i])
            z2 = np.mean(aux[i:])
            t_aux[i] = i * z1**2 + (n_no_na - i) * z2**2

        a_sim[j] = np.max(t_aux)

    # p-value via empirical CDF
    p = np.mean(a_sim > t_crit)

    return {
        "breaks": int(i_break + 1),
        "p.value": float(p)
    }
