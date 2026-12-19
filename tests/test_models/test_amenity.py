#!/usr/bin/python3
"""Unittests for the Amenity class"""
import unittest
from models.base_model import BaseModel
from models.amenity import Amenity


class TestAmenity(unittest.TestCase):
    """Tests for Amenity"""

    def test_docstrings(self):
        """Module and class are documented"""
        import models.amenity as module
        self.assertTrue(len(module.__doc__) > 0)
        self.assertTrue(len(Amenity.__doc__) > 0)

    def test_inherits_from_basemodel(self):
        """Amenity is a BaseModel"""
        self.assertIsInstance(Amenity(), BaseModel)

    def test_default_attributes(self):
        """name is an empty string by default"""
        self.assertEqual(Amenity().name, "")

    def test_to_dict_class_name(self):
        """to_dict() has the class name Amenity"""
        self.assertEqual(Amenity().to_dict()["__class__"], "Amenity")

    def test_from_dict(self):
        """An Amenity can be rebuilt from a dictionary"""
        amenity = Amenity()
        amenity.name = "Wifi"
        new = Amenity(**amenity.to_dict())
        self.assertEqual(new.id, amenity.id)
        self.assertEqual(new.name, "Wifi")


if __name__ == "__main__":
    unittest.main()
