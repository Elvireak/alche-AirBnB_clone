#!/usr/bin/python3
"""Unittests for the City class"""
import unittest
from models.base_model import BaseModel
from models.city import City


class TestCity(unittest.TestCase):
    """Tests for City"""

    def test_docstrings(self):
        """Module and class are documented"""
        import models.city as module
        self.assertTrue(len(module.__doc__) > 0)
        self.assertTrue(len(City.__doc__) > 0)

    def test_inherits_from_basemodel(self):
        """City is a BaseModel"""
        self.assertIsInstance(City(), BaseModel)

    def test_default_attributes(self):
        """state_id and name are empty strings by default"""
        city = City()
        self.assertEqual(city.state_id, "")
        self.assertEqual(city.name, "")

    def test_to_dict_class_name(self):
        """to_dict() has the class name City"""
        self.assertEqual(City().to_dict()["__class__"], "City")

    def test_from_dict(self):
        """A City can be rebuilt from a dictionary"""
        city = City()
        city.name = "Port Louis"
        new = City(**city.to_dict())
        self.assertEqual(new.id, city.id)
        self.assertEqual(new.name, "Port Louis")


if __name__ == "__main__":
    unittest.main()
