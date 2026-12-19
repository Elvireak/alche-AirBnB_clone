#!/usr/bin/python3
"""Unittests for the State class"""
import unittest
from models.base_model import BaseModel
from models.state import State


class TestState(unittest.TestCase):
    """Tests for State"""

    def test_docstrings(self):
        """Module and class are documented"""
        import models.state as module
        self.assertTrue(len(module.__doc__) > 0)
        self.assertTrue(len(State.__doc__) > 0)

    def test_inherits_from_basemodel(self):
        """State is a BaseModel"""
        self.assertIsInstance(State(), BaseModel)

    def test_default_attributes(self):
        """name is an empty string by default"""
        self.assertEqual(State().name, "")

    def test_to_dict_class_name(self):
        """to_dict() has the class name State"""
        self.assertEqual(State().to_dict()["__class__"], "State")


if __name__ == "__main__":
    unittest.main()
