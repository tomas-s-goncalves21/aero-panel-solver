import numpy as np
from airfoil import naca4
from panels import panel_geometry
from panel_influence_function import panel_influence

def build_system(X, Y, X_c, Y_c, s, theta, nx, ny, tx, ty, alpha_deg):

    N = len(s)       # Number of panels
    alpha = np.radians(alpha_deg)  # Convert angle of attack to radians

    An = np.zeros((N, N))  # Normal influence coefficient matrix    
    At = np.zeros((N, N))  # Tangential influence coefficient matrix
    Vn = np.zeros(N)       # Normal vortex influence coefficient vector
    Vt = np.zeros(N)       # Tangential vortex influence coefficient vector

    for i in range(N):
        for j in range(N):
            if i == j:
                An[i, j] = 0.5      # fonte: metade, para fora
                At[i, j] = 0.0
                Vn[i] += 0.0        # vórtice: nada na normal
                Vt[i] += 0.5        # vórtice: metade, ao longo do painel
            else:
                u_src, v_src, u_vort, v_vort = panel_influence(
                    X_c[i], Y_c[i], X[j], Y[j], s[j], theta[j]
                )
                An[i, j] = u_src * nx[i] + v_src * ny[i]
                At[i, j] = u_src * tx[i] + v_src * ty[i]
                Vn[i] += u_vort * nx[i] + v_vort * ny[i]
                Vt[i] += u_vort * tx[i] + v_vort * ty[i]
    A = np.zeros((N + 1, N + 1))  # Combined influence coefficient matrix
    b = np.zeros(N + 1)            # Combined boundary condition vector

    A[:N, :N] = An
    A[:N, N] = Vn
    b[:N] = -(np.cos(alpha) * nx + np.sin(alpha) * ny)

    A[N, :N] = At[0, :] + At[N - 1, :]
    A[N, N] = Vt[0] + Vt[N - 1]
    b[N] = -(np.cos(alpha) * (tx[0] + tx[N - 1]) +
             np.sin(alpha) * (ty[0] + ty[N - 1]))

    return A, b, At, Vt


if __name__ == "__main__":
    X, Y = naca4(0, 0, 0.12, 50)
    X_c, Y_c, s, theta, nx, ny, tx, ty = panel_geometry(X, Y)
    A, b, At, Bt = build_system(X, Y, X_c, Y_c, s, theta, nx, ny, tx, ty, 10)

    print("Forma de A:", A.shape)                  # (50, 50)  → 49 painéis + 1
    print("Diagonal:", A[0, 0], A[10, 10])         # 0.5  0.5
    print("Há NaN?", np.isnan(A).any())           # False

def solve_system(A, b, s):
    N = len(s)
    sol = np.linalg.solve(A, b)                   # Solving the linear System Ax = b

    sigma = sol[:N]
    gamma = sol[N]

    Gamma = gamma * sum(s)  # Total circulation
    CL = 2 * Gamma           # Lift coefficient

    return sigma, gamma, CL

if __name__ == "__main__":
    sigma, gamma, CL = solve_system(A, b, s)
    print("CL a 10°:", CL)