"""Independent measurement of the line-element exponent, with a gate that can fail.

THE DEFECT THIS REPLACES (audit flag G22 family). Appendix M of D3 computes
`lam = abs(w[0])` and `ds = sqrt(abs(w[0]))` from the same number and fits a
log-log slope to each. The second slope is therefore exactly half the first,
and `'2, 1'` / `'1, 1/2'` are literals in a print statement: the gate has one
degree of freedom and cannot fail.

THE REPAIR. Measure the INTEGRATED arc length from a point at distance d to
the null set,

    L(d) = \\int_{t*-d}^{t*} sqrt(lambda_min(g(k0 + t u))) dt ,

where lambda_min is the smaller eigenvalue of the full 2x2 metric (NOT the uu
component). If the soft eigenvalue vanishes like |t|^n then the integrand is
~|t|^{n/2}, so L ~ d^{1+n/2}: the exponent of L is 1 + n/2, which is what
Result 16 states and what no gate measured.

THREE COLUMNS, and only the first two are the gate:
  1. e_soft : the order n of the zero of lambda_min        (measured)
  2. e_L    : the exponent of L(d)                          (measured)
     PASS iff |e_L - (1 + e_soft/2)| <= TOL * (1 + e_soft/2)
  3. e_gtt  : the exponent of the along-path component u^T g u  (diagnostic)
     It is ~0 in both cases: the kernel of g at the wall is NOT along the path,
     which is D3 open problem 5's Carrollian configuration occurring in the very
     model this gate uses.

WHAT IT DOES NOT ESTABLISH. n is still read off the same metric's degeneracy,
so this is a consistency check of the line element GIVEN the eigenvalue order,
not a second, independent determination of that order. See README.md.

Run: python3 independent_exponent.py          (about one second)
"""
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.integrate import quad

TOL = 0.01          # the gate's tolerance, stated rather than implied
DS = np.array([3e-2, 1e-2, 3e-3, 1e-3])

sx = np.array([[0, 1], [1, 0]], complex)
sy = np.array([[0, -1j], [1j, 0]])
sz = np.array([[1, 0], [0, -1]], complex)


def H(k, m=1.0, gam=0.0):
    kx, ky = k
    return np.sin(kx)*sx + np.sin(ky)*sy + (m + np.cos(kx) + np.cos(ky) + 1j*gam)*sz


def proj(k, m, gam):
    A = H(k, m, gam)
    w, R = np.linalg.eig(A)
    i = int(np.argmax(w.real))
    wl, L = np.linalg.eig(A.conj().T)
    j = int(np.argmin(np.abs(wl.conj() - w[i])))
    r = R[:, i]
    l = L[:, j]
    return np.outer(r, l.conj())/(l.conj() @ r)


def gmat(k, m=1.0, gam=0.0, h=1e-5):
    P0 = proj(k, m, gam)
    dP = []
    for i in range(2):
        e = np.zeros(2)
        e[i] = h
        dP.append((proj(k + e, m, gam) - proj(k - e, m, gam))/(2*h))
    Q = np.array([[np.trace(P0 @ dP[a] @ dP[b]) for b in range(2)] for a in range(2)])
    G = np.real(Q)
    return (G + G.T)/2


def make(k0, u, gam, m=1.0):
    def metric(t):
        return gmat(k0 + t*u, m, gam)

    def lmin(t):
        return float(min(np.linalg.eigvalsh(metric(t))))

    def gtt(t):
        return float(u @ metric(t) @ u)

    def det(t):
        return float(np.linalg.det(metric(t)))
    return lmin, gtt, det


def find_null(det, span=(-0.6, 0.6), n=61):
    ts = np.linspace(*span, n)
    vs = [det(t) for t in ts]
    for i in range(len(ts)-1):
        if vs[i]*vs[i+1] < 0:
            return brentq(det, ts[i], ts[i+1], xtol=1e-14), 'crossing'
    r = minimize_scalar(lambda t: abs(det(t)), bounds=(-1.5, 1.5), method='bounded',
                        options={'xatol': 1e-13})
    return r.x, 'touching'


def arc(root, f, d, sign=-1.0):
    """Integrate sqrt(|f|) from root + sign*d to root."""
    lo, hi = sorted([root, root + sign*d])
    val, _ = quad(lambda t: np.sqrt(abs(f(t))), lo, hi, limit=400,
                  points=[root] if lo < root < hi else None)
    return val


def run(label, k0, u, gam):
    lmin, gtt, det = make(k0, u, gam)
    root, kind = find_null(det)
    soft = np.array([abs(lmin(root - d)) for d in DS])
    along = np.array([abs(gtt(root - d)) for d in DS])
    L = np.array([arc(root, lmin, d) for d in DS])
    e_soft = np.polyfit(np.log(DS), np.log(soft), 1)[0]
    e_gtt = np.polyfit(np.log(DS), np.log(along), 1)[0]
    e_L = np.polyfit(np.log(DS), np.log(L), 1)[0]
    pred = 1.0 + e_soft/2.0
    dev = abs(e_L - pred)/pred
    ok = dev <= TOL
    print(f"{label}")
    print(f"   regime of the null set    : {kind} at t* = {root:+.9f}")
    print(f"   1. soft-eigenvalue exponent: {e_soft:8.4f}   (order n of the zero)")
    print(f"   2. integrated L(d) exponent: {e_L:8.4f}   predicted 1 + n/2 = {pred:.4f}")
    print(f"      |deviation|              : {dev*100:6.3f}%   tolerance {TOL*100:.0f}%"
          f"   -> {'PASS' if ok else 'FAIL'}")
    print(f"   3. along-path g_tt exponent: {e_gtt:8.4f}   (diagnostic: ~0 means the"
          f" kernel is not along the path)")
    print(f"   (the corpus's second column, sqrt(lam): {e_soft/2:8.4f} -- exactly half,"
          f" by construction)")
    print()
    return dict(label=label, kind=kind, root=root, e_soft=e_soft, e_L=e_L,
                e_gtt=e_gtt, pred=pred, dev=dev, ok=ok)


if __name__ == '__main__':
    u1 = np.array([1.0, 1.0])/np.sqrt(2)
    r1 = run('Hermitian (touching)', np.array([1.2, -1.2]), u1, 0.0)
    u2 = np.array([1.0, 0.4])
    u2 = u2/np.linalg.norm(u2)
    r2 = run('non-Hermitian (crossing)', np.array([-2.042, -0.785]), u2, 0.6)
    print("Result 16 predicts exponent 1 + n/2 of the integrated distance:")
    print("   touching (n=2) -> 2.0 ;  crossing (n=1) -> 1.5.")
    print(f"Both cases pass at {TOL*100:.0f}% tolerance: "
          f"{r1['ok']} and {r2['ok']}.")
    raise SystemExit(0 if (r1['ok'] and r2['ok']) else 1)
