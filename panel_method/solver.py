import numpy as np
from panel_method.airfoil import naca4
from panel_method.panels import panel_geometry
from panel_method.panel_influence_function import panel_influence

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

def solve_system(A, b, s):
    N = len(s)
    sol = np.linalg.solve(A, b)                   # Solving the linear System Ax = b

    sigma = sol[:N]
    gamma = sol[N]

    Gamma = gamma * sum(s)  # Total circulation
    CL = 2 * Gamma           # Lift coefficient

    return sigma, gamma, CL

def compute_Cp (At, Bt, sigma, gamma, s, nx, ny, tx, ty, alpha_deg):
    alpha = np.radians(alpha_deg)  # Convert angle of attack to radians

    Vt = At @ sigma + Bt * gamma + np.cos(alpha) * tx + np.sin(alpha) * ty
    Cp = 1 - Vt**2  # Pressure coefficient

    Fx = -np.sum(Cp * s * nx)  # Force in x-direction
    Fy = -np.sum(Cp * s * ny)  # Force in y-direction

    Cl_p = Fy * np.cos (alpha) - Fx * np.sin(alpha)  # Lift coefficient from pressure distribution

    return Vt, Cp, Cl_p

if __name__ == "__main__": #Testing the solver and Cp computation
    import matplotlib.pyplot as plt

    
    X, Y = naca4(0, 0, 0.12, 50)
    X_c, Y_c, s, theta, nx, ny, tx, ty = panel_geometry(X, Y)

    
    for a in [0, 5, 10]:
        A, b, At, Bt = build_system(X, Y, X_c, Y_c, s, theta, nx, ny, tx, ty, a)
        sigma, gamma, CL = solve_system(A, b, s)
        print(f"CL a {a}°: {CL:.3f}")

    
    alpha = 5
    A, b, At, Bt = build_system(X, Y, X_c, Y_c, s, theta, nx, ny, tx, ty, alpha)
    sigma, gamma, CL = solve_system(A, b, s)
    Vt, Cp, CL_p = compute_Cp(At, Bt, sigma, gamma, s, nx, ny, tx, ty, alpha)
    print("CL (circulação):", round(CL, 3))
    print("CL (pressão):   ", round(CL_p, 3))

    N = len(s)
    plt.plot(X_c[N//2:], Cp[N//2:], 'b-', label='Upper surface')
    plt.plot(X_c[:N//2], Cp[:N//2], 'r-', label='Lower surface')
    plt.gca().invert_yaxis()
    plt.xlabel('x/c'); plt.ylabel('Cp')
    plt.title(f'NACA 0012, α = {alpha}°')
    plt.legend(); plt.grid(True)
    plt.show()