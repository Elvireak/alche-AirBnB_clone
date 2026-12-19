#!/usr/bin/python3
"""Unittests for the Review class"""
import unittest
from models.base_model import BaseModel
from models.review import Review


class TestReview(unittest.TestCase):
    """Tests for Review"""

    def test_docstrings(self):
        """Module and class are documented"""
        import models.review as module
        self.assertTrue(len(module.__doc__) > 0)
        self.assertTrue(len(Review.__doc__) > 0)

    def test_inherits_from_basemodel(self):
        """Review is a BaseModel"""
        self.assertIsInstance(Review(), BaseModel)

    def test_default_attributes(self):
        """place_id, user_id and text are empty strings by default"""
        review = Review()
        self.assertEqual(review.place_id, "")
        self.assertEqual(review.user_id, "")
        self.assertEqual(review.text, "")

    def test_to_dict_class_name(self):
        """to_dict() has the class name Review"""
        self.assertEqual(Review().to_dict()["__class__"], "Review")

    def test_from_dict(self):
        """A Review can be rebuilt from a dictionary"""
        review = Review()
        review.text = "Great place"
        new = Review(**review.to_dict())
        self.assertEqual(new.id, review.id)
        self.assertEqual(new.text, "Great place")


if __name__ == "__main__":
    unittest.main()
