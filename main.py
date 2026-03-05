import octagon

def main():
    oct= octagon.Octagon(float(input('введите длину стороны октагона: ')))
    print("Радиус описанной окружности:", oct.opisokr_radius())
    print("Площадь описанной окружности:", oct.opisokr_square())
    print("Радиус вписанной окружности:", oct.vpisokr_radius())
    print("Площадь вписанной окружности:", oct.vpisokr_square())
    print("Площадь октогона:", oct.square())
    print("Периметр октогона:", oct.perimetr())
    oct.grafik()

if __name__ == '__main__':
    main()

