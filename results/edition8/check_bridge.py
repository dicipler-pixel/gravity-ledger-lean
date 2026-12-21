"""Exact checks for the neutrino bridge (Edition 8, section 23).

Everything here is exact linear algebra on the neutrino moment chain:

   c_ell = (ell+1)/sqrt((2 ell+1)(2 ell+3)),   H = k mu,  mu |ell> = c_ell |ell+1> + c_{ell-1} |ell-1>
   P = |0><0|            (the kept, isotropic moment)
   E_B = ||P H (1-P)||_F^2 = (1/2)||[H,P]||_F^2 = Var_{|0>}(H) = k^2/3

   L = -i k mu - kappa (1-P)    (one rate)   ->   (1/8)||[L,L*]||_F^2 = kappa^2 k^2 / 3
   D = diag(0, -kappa1, -kappa2, -kappa2, ...) (two rates)
                                              ->   (1/8)||[L,L*]||_F^2 = k^2 kappa1^2/3
                                                 + (4 k^2/15)(kappa2-kappa1)^2

   and the speed limit of the kept population, A = |v0|^2:
       (dA/dt)^2 <= 4 E_B A (1-A)     for  vdot = -(i H + Gamma(t)(1-P)) v,  ||v(0)||=1.
"""
import numpy as np


def chain(L, k=1.0):
    """H = k*mu on the Legendre chain ell=0..L-1."""
    c = np.array([(l + 1) / np.sqrt((2 * l + 1) * (2 * l + 3)) for l in range(L - 1)])
    M = np.zeros((L, L))
    for l in range(L - 1):
        M[l + 1, l] = c[l]
        M[l, l + 1] = c[l]
    return k * M, c


def fro2(X):
    return float(np.real(np.sum(np.conj(X) * X)))


def check_chain(L=200, k=1.3):
    H, c = chain(L, k)
    P = np.zeros((L, L)); P[0, 0] = 1.0
    Q = np.eye(L) - P
    EB = fro2(P @ H @ Q)
    half_comm = 0.5 * fro2(H @ P - P @ H)
    var = (H @ H)[0, 0] - H[0, 0] ** 2
    c0sq = c[0] ** 2
    print(f"L={L} k={k}")
    print(f"  E_B = ||P H (1-P)||_F^2        = {EB:.15f}   (k^2/3 = {k**2/3:.15f})")
    print(f"  (1/2)||[H,P]||_F^2             = {half_comm:.15f}")
    print(f"  Var_|0>(H) = <0|H^2|0>-<0|H|0>^2 = {var:.15f}")
    print(f"  k^2 c0^2 with c0^2 = {c0sq:.15f}   -> k^2 c0^2 = {k**2*c0sq:.15f}")
    assert abs(EB - k**2/3) < 1e-14 and abs(half_comm - EB) < 1e-14 and abs(var - EB) < 1e-14
    return H, c, P, Q


def check_nonnormality(L=60, k=1.3, kappa=0.7, kappa2=None):
    H, c = chain(L, k)
    P = np.zeros((L, L)); P[0, 0] = 1.0
    Q = np.eye(L) - P
    D = -kappa * Q
    if kappa2 is not None:
        D = np.diag([0.0, -kappa] + [-kappa2] * (L - 2))
    Lm = -1j * H + D
    comm = Lm @ Lm.conj().T - Lm.conj().T @ Lm
    val = fro2(comm) / 8.0
    if kappa2 is None:
        pred = kappa**2 * k**2 / 3
        print(f"  one rate  : (1/8)||[L,L*]||_F^2 = {val:.15f}   kappa^2 k^2/3 = {pred:.15f}")
    else:
        pred = k**2 * kappa**2 / 3 + (4 * k**2 / 15) * (kappa2 - kappa) ** 2
        print(f"  two rates : (1/8)||[L,L*]||_F^2 = {val:.15f}   predicted      = {pred:.15f}")
    assert abs(val - pred) < 1e-12, (val, pred)


def speed_limit_trajectories(L=40, k=1.0, seed=3):
    """vdot = -(i H + Gamma(t)(1-P)) v, Gamma(t) = a t^{n-1}; measure (Adot)^2/(4 E_B A(1-A))."""
    rng = np.random.default_rng(seed)
    H, c = chain(L, k)
    P = np.zeros((L, L)); P[0, 0] = 1.0
    Q = np.eye(L) - P
    EB = k**2 / 3
    worst = 0.0
    for n in (3, 6):
        for a in (0.3, 1.0, 4.0):
            v = np.zeros(L, complex); v[0] = 1.0
            dt = 2e-4
            ts = np.arange(0, 3.0, dt)
            for t in ts:
                # RK4 step on vdot = -(iH + Gamma Q) v
                def f(vv, tt):
                    G = a * tt ** (n - 1) if tt > 0 else 0.0
                    return -(1j * H + G * Q) @ vv
                k1 = f(v, t); k2 = f(v + dt / 2 * k1, t + dt / 2)
                k3 = f(v + dt / 2 * k2, t + dt / 2); k4 = f(v + dt * k3, t + dt)
                v = v + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
                # Adot = 2 Re(conj(v0) * vdot0); vdot0 = -(i H v)_0 = -i k c0 v1
                vdot0 = -(1j * (H @ v))[0]
                A = abs(v[0]) ** 2
                Adot = 2 * np.real(np.conj(v[0]) * vdot0)
                if A < 1 - 1e-9:
                    r = Adot**2 / (4 * EB * A * (1 - A))
                    worst = max(worst, r)
    print(f"  speed limit: max over trajectories of (Adot)^2/[4 E_B A(1-A)] = {worst:.6f}  (<= 1)")
    assert worst <= 1 + 1e-9


def speed_limit_random(n=6, trials=200, seed=7):
    """The general statement: any Hermitian H and rank-one P=|u><u|."""
    rng = np.random.default_rng(seed)
    worst = 0.0
    for _ in range(trials):
        A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        H = (A + A.conj().T) / 2
        u = rng.normal(size=n) + 1j * rng.normal(size=n); u /= np.linalg.norm(u)
        P = np.outer(u, u.conj()); Q = np.eye(n) - P
        EB = fro2(P @ H @ Q)
        # random state, random Gamma, short integrate
        v = rng.normal(size=n) + 1j * rng.normal(size=n); v /= np.linalg.norm(v)
        dt = 1e-3; G = rng.uniform(0, 3)
        for _s in range(200):
            def f(vv):
                return -(1j * H + G * Q) @ vv
            k1 = f(v); k2 = f(v + dt / 2 * k1); k3 = f(v + dt / 2 * k2); k4 = f(v + dt * k3)
            v = v + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            A0 = abs(u.conj() @ v) ** 2
            vdot = -(1j * H + G * Q) @ v
            Adot = 2 * np.real(np.conj(u.conj() @ v) * (u.conj() @ vdot))
            if 1e-8 < A0 < 1 - 1e-8:
                worst = max(worst, Adot**2 / (4 * EB * A0 * (1 - A0)))
    print(f"  random Hermitian H, rank-one P ({trials} trials): max ratio = {worst:.6f}  (<= 1)")
    assert worst <= 1 + 1e-8


if __name__ == '__main__':
    print('=== 1. the cut weight ===')
    check_chain()
    print('=== 2. non-normality is the link energy ===')
    check_nonnormality()
    check_nonnormality(kappa2=1.1)
    print('=== 3. the speed limit ===')
    speed_limit_trajectories()
    speed_limit_random()
    print('ALL CHECKS PASSED')
