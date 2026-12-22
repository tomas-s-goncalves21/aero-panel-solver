import numpy as np
import matplotlib.pyplot as plt
from panel_method.airfoil import naca4

#Define the geometry of the panel
 
def panel_geometry(X, Y):

    #Calculate the middle point of the panel

    X_c = 1/2* (X[1:] + X[:-1])
    Y_c = 1/2* (Y[1:] + Y[:-1])

    #Calculate the length of the panel

    s = np.hypot(X[1:] - X[:-1], Y[1:] - Y[:-1])


    #Calculate the angle of the panel with respect to the x-axis

    theta = np.arctan2(Y[1:] - Y[:-1], X[1:] - X[:-1])

    #Calculate the normal vector of the panel

    nx = -np.sin(theta)
    ny = np.cos(theta)

    #Calculate the tangential vector of the panel

    tx = np.cos(theta)
    ty = np.sin(theta)

    return X_c, Y_c, s, theta, nx, ny, tx, ty

#Plot the geometry of the panel

if __name__ == "__main__":
    X, Y = naca4(0, 0, 0.12, 100)
    X_c, Y_c, s, theta, nx, ny, tx, ty = panel_geometry(X, Y)

    print("Número de painéis:", len(s))   # 29
    print("Perímetro:", s.sum())          # ~2.03

    plt.plot(X, Y, 'k-')
    plt.plot(X_c, Y_c, 'o', color='orange')
    plt.quiver(X_c, Y_c, nx, ny, color='orange', scale=15)
    plt.axis('equal')
    plt.show()