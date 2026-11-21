import numpy as np

def panel_influence (x, y, xj, yj, sj, thetaj):

    """Velocidade (u, v) no ponto (x, y) criada pelo painel j,
       com fonte de intensidade 1 e com vórtice de intensidade 1."""

    # Transform coordinates to the local panel coordinate system

    xp = (x-xj)*np.cos(thetaj) + (y-yj)*np.sin(thetaj)
    yp = -(x-xj)*np.sin(thetaj) + (y-yj)*np.cos(thetaj)


    # Distance from the point to the beginning and end of the panel

    r1 = np.sqrt(xp**2 + yp**2)
    r2 = np.sqrt((xp-sj)**2 + yp**2)
    beta = np.arctan2(yp, xp-sj) - np.arctan2(yp, xp)


    #Velocity components in the local panel coordinate system

    #Source
    up_src =np.log(r1/r2)/(2*np.pi)
    
    vp_src = beta/(2*np.pi)

    #Vortex
    up_vor = beta/(2*np.pi)
    
    vp_vor = np.log(r2/r1)/(2*np.pi)

    #Transform velocity components back to the global coordinate system

    #Source

    u_src = up_src*np.cos(thetaj) - vp_src*np.sin(thetaj)
    v_src = up_src*np.sin(thetaj) + vp_src*np.cos(thetaj)

    #Vortex

    u_vor = up_vor*np.cos(thetaj) - vp_vor*np.sin(thetaj)
    v_vor = up_vor*np.sin(thetaj) + vp_vor*np.cos(thetaj)

    return u_src, v_src, u_vor, v_vor

#Test the function with some example inputs

if __name__ == "__main__":
    # Painel deitado de (0,0) a (1,0); ponto por cima do meio
    print("Por cima:", panel_influence(0.5, 0.1, 0, 0, 1.0, 0.0))

    # Mesmo painel; ponto por baixo do meio
    print("Por baixo:", panel_influence(0.5, -0.1, 0, 0, 1.0, 0.0))