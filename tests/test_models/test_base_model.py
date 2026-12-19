#!/usr/bin/python3
"""Unittests for the BaseModel class"""
import os
import unittest
from datetime import datetime
from models import storage
from models.base_model import BaseModel


class TestBaseModel(unittest.TestCase):
    """Tests for BaseModel"""

    def setUp(self):
        """Create a fresh BaseModel before each test"""
        self.model = BaseModel()

    def tearDown(self):
        """Remove the JSON file created by save()"""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_docstrings(self):
        """Module, class and methods are documented"""
        import models.base_model as module
        self.assertTrue(len(module.__doc__) > 0)
        self.assertTrue(len(BaseModel.__doc__) > 0)
        for method in (BaseModel.__init__, BaseModel.__str__,
                       BaseModel.save, BaseModel.to_dict):
            self.assertTrue(len(method.__doc__) > 0)

    def test_id_is_unique_string(self):
        """id is a string and is different for each instance"""
        other = BaseModel()
        self.assertIsInstance(self.model.id, str)
        self.assertNotEqual(self.model.id, other.id)

    def test_dates_are_datetime(self):
        """created_at and updated_at are datetime objects"""
        self.assertIsInstance(self.model.created_at, datetime)
        self.assertIsInstance(self.model.updated_at, datetime)

    def test_str(self):
        """__str__ has the right format"""
        expected = "[BaseModel] ({}) {}".format(
            self.model.id, self.model.__dict__)
        self.assertEqual(str(self.model), expected)

    def test_save_updates_updated_at(self):
        """save() changes updated_at but not created_at"""
        old_updated = self.model.updated_at
        old_created = self.model.created_at
        self.model.save()
        self.assertGreater(self.model.updated_at, old_updated)
        self.assertEqual(self.model.created_at, old_created)

    def test_save_writes_file(self):
        """save() writes the object to file.json"""
        self.model.save()
        self.assertTrue(os.path.exists("file.json"))
        with open("file.json") as f:
            self.assertIn("BaseModel." + self.model.id, f.read())

    def test_new_instance_is_stored(self):
        """A new instance is added to storage"""
        key = "BaseModel." + self.model.id
        self.assertIn(key, storage.all())

    def test_to_dict(self):
        """to_dict() returns the right keys and value types"""
        self.model.name = "My Model"
        self.model.my_number = 89
        d = self.model.to_dict()
        self.assertEqual(d["__class__"], "BaseModel")
        self.assertEqual(d["id"], self.model.id)
        self.assertEqual(d["name"], "My Model")
        self.assertEqual(d["my_number"], 89)
        self.assertEqual(d["created_at"], self.model.created_at.isoformat())
        self.assertEqual(d["updated_at"], self.model.updated_at.isoformat())

    def test_to_dict_keeps_object_unchanged(self):
        """to_dict() does not change the object's own dates"""
        self.model.to_dict()
        self.assertIsInstance(self.model.created_at, datetime)
        self.assertNotIn("__class__", self.model.__dict__)

    def test_init_from_dict(self):
        """An instance can be rebuilt from to_dict()"""
        self.model.name = "My Model"
        new = BaseModel(**self.model.to_dict())
        self.assertEqual(new.id, self.model.id)
        self.assertEqual(new.name, "My Model")
        self.assertIsInstance(new.created_at, datetime)
        self.assertIsInstance(new.updated_at, datetime)
        self.assertEqual(new.created_at, self.model.created_at)
        self.assertNotIn("__class__", new.__dict__)
        self.assertIsNot(new, self.model)

    def test_args_are_ignored(self):
        """*args is not used"""
        model = BaseModel("a", 1)
        self.assertNotIn("a", model.__dict__.values())


if __name__ == "__main__":
    unittest.main()
