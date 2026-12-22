import numpy as np
import matplotlib.pyplot as plt

def naca4(m, p, t, N): 

    # Coding of the drawing of the NACA 0012 airfoil 

    #Meaning of the "0012\" in the NACA 0012 airfoil:

    # m: Maximum camber = 0% of the chord length                    

    # p: Position of maximum camber = 0% of the chord length        

    # t: Maximum thickness = 12% of the chord length               


    # Create an array of x values from 0 to 1 (chord length) with small gaps between them to create the leading edge and trailing edge of the airfoil

    beta = np.linspace(0, np.pi, N)
    x = (1-np.cos(beta))/2 # x values from 0 to 1

    # Calculate the thickness distribution using the NACA 4-digit airfoil formula

    yt = 5*t*(0.2969*np.sqrt(x) - 0.1260*x - 0.3516*x**2 + 0.2843*x**3 - 0.1036*x**4)

    # Calculate the camber line and its slope - zero for the NACA 0012 airfoil or other NACA airfoils with non-zero camber

    if m == 0:

        yc = np.zeros_like(x)  # Camber line is zero for NACA 0012
        dyc = np.zeros_like(x)  # Slope of the camber line is also zero for NACA 0012

    else: 
        yc = np.where(x < p, m/p**2 * (2*p*x - x**2), m/(1-p)**2 * ((1-2*p) + 2*p*x - x**2))
        dyc = np.where(x < p, 2*m/p**2 * (p - x), 2*m/(1-p)**2 * (p - x))   

    # Calculate the angle of the camber line at each point

    tetha = np.arctan(dyc)

    # Calculate the coordinates of the upper and lower surfaces of the airfoil

    yu = yc + yt*np.cos(tetha)
    yd = yc - yt*np.cos(tetha)

    # Defining the upper and lower surfaces of the airfoil

    xu = x - yt*np.sin(tetha)
    xl = x + yt*np.sin(tetha)

    X = np.concatenate([np.flip(xl), xu[1:]])
    Y = np.concatenate([np.flip(yd), yu[1:]])

    return X, Y

if __name__ == "__main__":

    X, Y = naca4(0.02, 0.4, 0.12, 100)

        #Plotting the airfoil
    plt.figure(figsize=(10, 5))
    plt.plot(X, Y, 'r--', label='Airfoil Surface')
    plt.plot(X[0], Y[0], 'gs', label='Trailing Edge')
    plt.xlabel('x/c')
    plt.ylabel('y/c')
    plt.title('NACA 0012 Airfoil')
    plt.legend()
    plt.axis('equal')
    plt.show()


