import unittest


class City:
    def __init__(self, city, country, population=0):
        self.city = city
        self.country = country
        self.population = population

    def describe_city(self):
        if self.population == 0:
            return f"{self.city}, {self.country}"
        else:
            return f"{self.city}, {self.country} - population {self.population}"


class TestCity(unittest.TestCase):

    def test_city_country(self):
        my_city = City("Accra", "Ghana")
        self.assertEqual(my_city.describe_city(), "Accra, Ghana")

    def test_city_country_population(self):
        my_city = City("Accra", "Ghana", 3100000)
        self.assertEqual(my_city.describe_city(), "Accra, Ghana - population 3100000")


if __name__ == "__main__":
    unittest.main()