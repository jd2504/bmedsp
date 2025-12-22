def ma_filt(sig_in, sig_out, Q):
    from scipy.linalg import toeplitz
    x = sig_in
    y = sig_out
    n_coeffs = Q+1

    # avoid edge artifacts
    y_vec = y[Q:]
    col = x[Q:]
    row = x[Q::-1][:n_coeffs]

    X = toeplitz(col, row)
    b_hat, _, _, _ = np.linalg.lstsq(X, y_vec)

    return b_hat


def freqz_fir(coefficients, f, fs):
    """
    an inefficient implementation of scipy freqz
    (DTFT for a single frequency f) for FIR filter coefficients
    """
    w = f/fs * 2 * np.pi
    h = 0
    i = 0
    for x in coefficients:
        h += x * np.e**(-i * 1j * w)
        i += 1
    return h


def gaborfir(fc, fs, Q):
    """
    fc: center freq in Hz
    fs:
    Q: quality factor, bw relative to center freq

    implements lucas' MATLAB Gabor function:
        function b=gaborfir(fc,fs,Q)
            df = fc/Q; % bandwidth in Hz,
            dt = 1/df;
            t = (-3*dt*fs:3*dt*fs)'/fs;
            b = 1/sqrt(pi/2)/fs/dt*exp(-t.^2/2/dt^2).*exp(sqrt(-1)*2*pi*fc*t);
    """
    df = fc/Q  # bandwidth in Hz
    dt = 1/df  # t const related to gauss env spread

    # t = (-3*dt*fs:3*dt*fs)'/fs;
    t_start = -3 * dt * fs
    t_end = 3 * dt * fs

    t_idx = np.arange(np.ceil(t_start), np.floor(t_end) + 1)
    t = t_idx / fs # s

    # b = (1 / sqrt(pi/2) / fs / dt) * exp(-t^2 / (2*dt^2)) * exp(i * 2*pi*fc*t)
    term1 = 1 / (np.sqrt(np.pi / 2) * fs * dt) # normalization factor?
    term2 = np.exp(-t**2 / (2 * dt**2)) # gaussian envelope
    term3 = np.exp(1j * 2 * np.pi * fc * t) # carrier wave

    b = term1 * term2 * term3
    return b


def lpc(x, p):
    """
    Implement equivalant of MATLAB lpc() to estimate coeffs of pth-order linear predictor
    Use Levinson recursion to solve Yule-Walker equations (aurocorr method)
    
    Equivalent to [a, g] = lpc(x, p) in MATLAB.
    """
    import numpy as np
    from scipy.linalg import solve_toeplitz
    
    x = np.array(x).flatten()
    n = len(x)
    r = np.correlate(x, x, mode='full')/n
    
    mid = len(r) // 2
    r_lags = r[mid:mid+p+1]
    
    # Yule-Walker r*a_coeffs = -r_rhs
    # r: toeplitz r[0]...r[p-1]
    # r_rhs: r[1]...r[p]
    toeplitz_col = r_lags[:-1]
    rhs = -r_lags[1:]
    
    # Levinson recursion
    a_coeffs = solve_toeplitz((toeplitz_col, toeplitz_col), rhs)
    a = np.concatenate(([1], a_coeffs))
    g = np.dot(a, r_lags) # prediction error variance g = r(0) + sum(a_k * r(k)) for k=1 to p
    
    return a, np.abs(g)
