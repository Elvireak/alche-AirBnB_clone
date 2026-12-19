#!/usr/bin/python3
"""Unittests for the User class"""
import unittest
from models.base_model import BaseModel
from models.user import User


class TestUser(unittest.TestCase):
    """Tests for User"""

    def test_docstrings(self):
        """Module and class are documented"""
        import models.user as module
        self.assertTrue(len(module.__doc__) > 0)
        self.assertTrue(len(User.__doc__) > 0)

    def test_inherits_from_basemodel(self):
        """User is a BaseModel"""
        self.assertIsInstance(User(), BaseModel)

    def test_default_attributes(self):
        """Attributes are empty strings by default"""
        user = User()
        self.assertEqual(user.email, "")
        self.assertEqual(user.password, "")
        self.assertEqual(user.first_name, "")
        self.assertEqual(user.last_name, "")

    def test_to_dict_class_name(self):
        """to_dict() has the class name User"""
        self.assertEqual(User().to_dict()["__class__"], "User")

    def test_from_dict(self):
        """A User can be rebuilt from a dictionary"""
        user = User()
        user.first_name = "Betty"
        new = User(**user.to_dict())
        self.assertEqual(new.id, user.id)
        self.assertEqual(new.first_name, "Betty")


if __name__ == "__main__":
    unittest.main()
