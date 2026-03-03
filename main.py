from octagon import Octagon

octagon = Octagon(10)

print("Радиус описанной окружности:", octagon.opisokr_radius())
print("Площадь описанной окружности:", octagon.opisokr_square())
print("Радиус вписанной окружности:", octagon.vpisokr_radius())
print("Площадь вписанной окружности:", octagon.vpisokr_square())
print("Площадь октогона:", octagon.square())
print("Периметр октогона:", octagon.perimetr())
