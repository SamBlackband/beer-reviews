from src.models.beer import Beer


def test_beer_repr():
    beer = Beer(name="Punk IPA", brewery="BrewDog", rating=4.5)
    assert "Punk IPA" in repr(beer)
    assert "BrewDog" in repr(beer)


def test_beer_optional_fields():
    beer = Beer(name="Test Lager", brewery="ACME", rating=3.0)
    assert beer.style is None
    assert beer.notes is None


def test_beer_required_fields():
    beer = Beer(name="Guinness", brewery="Diageo", rating=5.0, style="Stout", notes="Classic.")
    assert beer.name == "Guinness"
    assert beer.brewery == "Diageo"
    assert beer.rating == 5.0
    assert beer.style == "Stout"
    assert beer.notes == "Classic."
