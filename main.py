import numpy as np
import matplotlib.pyplot as plt
from panel_method.airfoil import naca4
from panel_method.panels import panel_geometry
from panel_method.solver import build_system, solve_system, compute_Cp

#_________________________________ NACA PROFILES _________________________________________
m, p, t = 0.02, 0.4, 0.12
N = 100 
alpha = 5
name =  f"NACA {int(m*100)}{int(p*10)}{int(t*100)}"
#________________________________________PROFILES AND PANELS________________________________________________

X, Y = naca4(m, p, t, N)
Xc, Yc, s, theta, nx, ny, tx, ty = panel_geometry(X, Y)

#__________________________________BUILDING THE SYSTEM___________________________________________________________

A, b, At, Bt = build_system(X, Y, Xc, Yc, s, theta, nx, ny, tx, ty, alpha)
sigma, gamma, CL = solve_system(A, b, s)
Vt, Cp, CL_p = compute_Cp(At, Bt, sigma, gamma, s, nx, ny, tx, ty, alpha)

print(f"{name} a {alpha}°")
print(f"  CL (circulação): {CL:.3f}")
print(f"  CL (pressão):    {CL_p:.3f}")

#________________________________________ SLOPE CL VS ALPHA ___________________________________________
alphas = np.arange(-5, 16, 1)
CLs = []
for a in alphas:
    A, b, At, Bt = build_system(X, Y, Xc, Yc, s, theta, nx, ny, tx, ty, a)
    sigma, gamma, CL = solve_system(A, b, s)
    CLs.append(CL)

#-------------------------------- PLOTTING RESULTS --------------------------------
fig, ax = plt.subplots(1, 3, figsize=(16, 4.5))

ax[0].plot(X, Y, 'k-')
ax[0].set_title(name); ax[0].axis('equal'); ax[0].grid(True)

M = len(s)
ax[1].plot(Xc[M//2:], Cp[M//2:], 'b-', label='Upper')
ax[1].plot(Xc[:M//2], Cp[:M//2], 'r-', label='Lower')
ax[1].invert_yaxis()
ax[1].set_title(f'Cp, α = {alpha}°'); ax[1].set_xlabel('x/c')
ax[1].legend(); ax[1].grid(True)

ax[2].plot(alphas, CLs, 'o-', label='Panel method')
ax[2].plot(alphas, 2*np.pi*np.radians(alphas), '--', label='Thin airfoil: 2πα')
ax[2].set_title('CL vs α'); ax[2].set_xlabel('α (deg)'); ax[2].set_ylabel('CL')
ax[2].legend(); ax[2].grid(True)

plt.tight_layout()
plt.show()