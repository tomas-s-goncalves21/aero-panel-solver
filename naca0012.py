import numpy as np
import matplotlib.pyplot as plt

# Coding of the drawing of the NACA 0012 airfoil 

#Meaning of the "0012\" in the NACA 0012 airfoil:

# 0: Maximum camber = 0% of the chord length                    (m=0.00)

# 0: Position of maximum camber = 0% of the chord length        (p=0.00)

# 12: Maximum thickness = 12% of the chord length               (t=0.12)

m = 0
p = 0
t = 0.12
N = 100         #Number of points to be calculated

# Create an array of x values from 0 to 1 (chord length) with small gaps between them to create the leading edge and trailing edge of the airfoil

beta = np.linspace(0, np.pi, N)
x = (1-np.cos(beta))/2 # x values from 0 to 1

# Calculate the thickness distribution using the NACA 4-digit airfoil formula

yt = 5*t*(0.2969*np.sqrt(x) - 0.1260*x - 0.3516*x**2 + 0.2843*x**3 - 0.1015*x**4)

# Calculate the camber line and its slope - zero for the NACA 0012 airfoil

yc = np.zeros_like(x)  # Camber line is zero for NACA 0012
dyc = np.zeros_like(x)  # Slope of the camber line is also zero for NACA 0012

yu = yt
yd = -yt

# Defining the upper and lower surfaces of the airfoil

xu = x
xl = x

#Plotting the airfoil
plt.figure(figsize=(10, 5))
plt.plot(xu, yu, 'b-', label='Upper Surface')
plt.plot(xl, yd, 'r-', label='Lower Surface')
plt.xlabel('x/c')
plt.ylabel('y/c')
plt.title('NACA 0012 Airfoil')
plt.legend()
plt.axis('equal')
plt.show()