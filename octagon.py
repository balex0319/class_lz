import math
import matplotlib.pyplot as plt
import numpy as np

length = 10 

class Octagon:
    def __init__(self, length):
        self.side = length
        self.angle = 135  
        self.k = 1 + math.sqrt(2) 

    def opisokr_radius(self):
        "Радиус описанной окружности"
        return self.side/ (2 * math.sin(math.pi / 8))  
    
    def opisokr_square(self):
        "Площадь описанной окружности"
        r = self.opisokr_radius()
        return math.pi * r ** 2
    
    def vpisokr_radius(self):
        "Радиус вписанной окружности"
        return self.side/(2 * math.tan(math.pi / 8))  
    
    def vpisokr_square(self):
        "Площадь вписанной окружности"
        r = self.vpisokr_radius()
        return math.pi * r ** 2
    
    def square(self):
        "Площадь октогона"
        return 2 * self.side ** 2 * (1 + math.sqrt(2))
    
    def perimetr(self):
        "Периметр октогона"
        return self.side * 8
 
def grafik(length):
    R = length/2 * (4 + 2 * (2) ** 0.5) ** 0.5
    angles = np.linspace(0, 2 * math.pi, 9) + math.pi/8
    r = length/2 * (1 + (2) ** 0.5)
    circle_angles = np.linspace(0, 2 * math.pi, 100)

    x = R * np.cos(angles)
    y = R * np.sin(angles)

    plt.figure(figsize=(8, 8))

    plt.plot(R * np.cos(circle_angles), R * np.sin(circle_angles), 
        'r--', lw=1)
        
    plt.plot(r * np.cos(circle_angles), r * np.sin(circle_angles), 
        'g--', lw=1)
    plt.plot(x, y, 'b-o', lw=2) 

    plt.show()

grafik(length)
