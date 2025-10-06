from Library import Library

def test_math():
    library1 = Library("Школьная", "Шафиева 15", 500)

    result = library1.__add__(20)
    assert result == 520

    # print(library1.__sub__(20))
    assert library1.__sub__(20) == 480

    library1 += 25
    assert library1.__lt__(600)

    library1 -= 30
    # print(library1.count_book)
    assert library1.count_book == 495

def test_compare():
    library_center = Library("Центральная", "Энтузиастов 11", 1000)
    library_area = Library("Окружная", "Советская 150", 15000)

    assert (library_center == library_area) == False
    assert (library_center != library_area) == True
    assert (library_center < library_area) == True
    assert (library_center <= library_area) == True
    assert (library_area > library_center) == True
    assert (library_area >= library_center) == True

test_math()
test_compare()

