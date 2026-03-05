import math
import matplotlib.pyplot as plt
import numpy as np

    
class Octagon:
    def __init__(self, length):
        self.side = length
        self.angle = 135  
        self.k = 1 + math.sqrt(2) 

    def opisokr_radius(self):  #радиус описанной окружности
        return self.side/ (2 * math.sin(math.pi / 8))  
    
    def opisokr_square(self):  #площадь описанной окружности
        r = self.opisokr_radius()
        return math.pi * r ** 2
    
    def vpisokr_radius(self):  #радиус вписанной окружности
        return self.side/(2 * math.tan(math.pi / 8))  
    
    def vpisokr_square(self):  #площадь вписанной окружности
        r = self.vpisokr_radius()
        return math.pi * r ** 2
    
    def square(self):          #площадь октагона
        return 2 * self.side ** 2 * (1 + math.sqrt(2))
    
    def perimetr(self):        #периметр октагона
        return self.side * 8
 
    
    def grafik(self):
        r = self.side/2 * (1 + (2) ** 0.5)
        circle_angles = np.linspace(0, 2 * math.pi, 100)
        R = self.side/2 * (4 + 2 * (2) ** 0.5) ** 0.5
        angles = np.linspace(0, 2 * math.pi, 9) + math.pi/8

        x = R * np.cos(angles)
        y = R * np.sin(angles)

        plt.plot(r * np.cos(circle_angles), r * np.sin(circle_angles), 'g--', lw=1)
        
        plt.plot(R * np.cos(circle_angles), R * np.sin(circle_angles), 'r--', lw=1)
            
        plt.plot(x, y, 'b-o', lw=2) 

        plt.figure(figsize=(8, 8))

        plt.show()
