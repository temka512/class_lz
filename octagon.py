import numpy as np
import matplotlib.pyplot as plt

class Octagon:
    
    def __init__(self, storona):
        self.storona = storona
        self.ugol = 2.356  # 135 градусов в радианах
        self.k = 1 + 2 ** 0.5  
        
    def r_opis_okr(self):
        r = self.storona / (2 - 2 ** 0.5) ** 0.5
        return r
    
    def pl_opis(self):
        r = self.r_opis_okr()
        return r * r * 3.14
    
    def r_vpis_okr(self):
        r = (self.storona * self.k) / 2
        return r
    
    def pl_vpis(self):
        r = self.r_vpis_okr()
        return r * r * 3.14
    
    def pl_octagona(self):
        s = 2 * (self.storona ** 2) * self.k
        return s
    
    def per_octagona(self):
        p = 8 * self.storona
        return p
    
    def graf(self):

        R = self.storona/2 * (4 + 2 * (2)**0.5)**0.5
        angles = np.linspace(0, 2 * 3.14, 9) + 3.14/8
        r = self.storona/2 * (1 + (2)**0.5)
        circle_angles = np.linspace(0, 2 * 3.14, 100)

        x = R * np.cos(angles)
        y = R * np.sin(angles)

        plt.figure(figsize=(6, 6))

        plt.plot(R * np.cos(circle_angles), R * np.sin(circle_angles), 
                'r', lw=1.5)
        
        plt.plot(r * np.cos(circle_angles), r * np.sin(circle_angles), 
                'b', lw=1.5)
        plt.plot(x, y, 'g-o', lw=5) 

        plt.show()

    

