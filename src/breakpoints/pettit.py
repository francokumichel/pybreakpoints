import numpy as np

def pettitt(serie, n_period=10):
    """
    Pettitt test for one breakpoint in a timeseries.
    Python translation of the R function provided.
    """
    serie = np.asarray(serie, dtype=float)
    n = len(serie)

    if n < 2 * n_period:
        raise ValueError("serie not long enough or n_period too long")

    i_ini = n_period
    i_fin = n - n_period

    U_v = -1
    n_row = n - i_ini

    aux1 = np.tile(serie[:i_fin], (n_row, 1))
    aux2 = np.tile(serie[i_ini:], (i_fin, 1)).T  # byrow = TRUE equivalent

    # sign(aux1 - aux2)
    data = np.sign(aux1 - aux2)

    for i in range(i_fin - i_ini + 1):
        aa = i_ini - 1 + i
        # In R: sum(data[1:aa, i:n_row])
        block = data[:aa, i:n_row]
        U = np.abs(np.nansum(block))

        if U > U_v:
            U_v = U
            i_break = i + i_ini

    # p-value formula from R code
    p_value = 2 * np.exp(-6 * U_v**2 / (n**3 + n**2))

    return {
        "breaks": int(i_break),
        "p.value": float(p_value)
    }
