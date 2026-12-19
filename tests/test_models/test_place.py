#!/usr/bin/python3
"""Unittests for the Place class"""
import unittest
from models.base_model import BaseModel
from models.place import Place


class TestPlace(unittest.TestCase):
    """Tests for Place"""

    def test_docstrings(self):
        """Module and class are documented"""
        import models.place as module
        self.assertTrue(len(module.__doc__) > 0)
        self.assertTrue(len(Place.__doc__) > 0)

    def test_inherits_from_basemodel(self):
        """Place is a BaseModel"""
        self.assertIsInstance(Place(), BaseModel)

    def test_default_attributes(self):
        """Attributes have the right default values"""
        place = Place()
        for attr in ("city_id", "user_id", "name", "description"):
            self.assertEqual(getattr(place, attr), "")
        for attr in ("number_rooms", "number_bathrooms",
                     "max_guest", "price_by_night"):
            self.assertEqual(getattr(place, attr), 0)
        self.assertEqual(place.latitude, 0.0)
        self.assertEqual(place.longitude, 0.0)
        self.assertEqual(place.amenity_ids, [])

    def test_attribute_types(self):
        """Attributes have the right types"""
        place = Place()
        self.assertIsInstance(place.number_rooms, int)
        self.assertIsInstance(place.price_by_night, int)
        self.assertIsInstance(place.latitude, float)
        self.assertIsInstance(place.longitude, float)
        self.assertIsInstance(place.amenity_ids, list)

    def test_to_dict_class_name(self):
        """to_dict() has the class name Place"""
        self.assertEqual(Place().to_dict()["__class__"], "Place")

    def test_from_dict(self):
        """A Place can be rebuilt from a dictionary"""
        place = Place()
        place.name = "Beach House"
        place.max_guest = 4
        new = Place(**place.to_dict())
        self.assertEqual(new.id, place.id)
        self.assertEqual(new.name, "Beach House")
        self.assertEqual(new.max_guest, 4)


if __name__ == "__main__":
    unittest.main()
