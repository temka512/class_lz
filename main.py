from octagon import Octagon

def main():

    dlina = int(input('Введите длину стороны октагона (целое число): '))
    octagon = Octagon(dlina)
    print(f"Сторона октагона: {octagon.storona}")
    print(f"Угол октагона: {octagon.ugol} радиан")
    print(f"Константа k: {octagon.k}")
    print(f"Радиус описанной окружности: {octagon.r_opis_okr()}")
    print(f"Площадь описанной окружности: {octagon.pl_opis()}")
    print(f"Радиус вписанной окружности: {octagon.r_vpis_okr()}")
    print(f"Площадь вписанной окружности: {octagon.pl_vpis()}")
    print(f"Площадь октагона: {octagon.pl_octagona()}")
    print(f"Периметр октагона: {octagon.per_octagona()}")
    
    octagon.graf()

if __name__ == "__main__":
    main()