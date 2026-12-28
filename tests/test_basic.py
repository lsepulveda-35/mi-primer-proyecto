from mi_primer_proyecto import saludar

def test_basic():
    assert 1 + 1 == 2

def test_saludar():
    assert saludar("Luisa") == "Hola, Luisa!"