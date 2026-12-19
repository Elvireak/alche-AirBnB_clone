#!/usr/bin/python3
"""Unittests for the FileStorage class"""
import os
import unittest
from models import storage
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage
from models.user import User


class TestFileStorage(unittest.TestCase):
    """Tests for FileStorage"""

    def setUp(self):
        """Back up any real file.json and start with empty storage"""
        if os.path.exists("file.json"):
            os.rename("file.json", "backup_file.json")
        FileStorage._FileStorage__objects = {}

    def tearDown(self):
        """Remove test file and restore the backup"""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")
        if os.path.exists("backup_file.json"):
            os.rename("backup_file.json", "file.json")

    def test_docstrings(self):
        """Module, class and methods are documented"""
        import models.engine.file_storage as module
        self.assertTrue(len(module.__doc__) > 0)
        self.assertTrue(len(FileStorage.__doc__) > 0)
        for method in (FileStorage.all, FileStorage.new,
                       FileStorage.save, FileStorage.reload):
            self.assertTrue(len(method.__doc__) > 0)

    def test_storage_is_filestorage(self):
        """storage is an instance of FileStorage"""
        self.assertIsInstance(storage, FileStorage)

    def test_all_returns_dict(self):
        """all() returns the __objects dictionary"""
        self.assertIsInstance(storage.all(), dict)
        self.assertIs(storage.all(), FileStorage._FileStorage__objects)

    def test_new_adds_object(self):
        """new() stores the object under <class name>.<id>"""
        obj = BaseModel()
        key = "BaseModel." + obj.id
        self.assertIn(key, storage.all())
        self.assertIs(storage.all()[key], obj)

    def test_save_creates_json_file(self):
        """save() writes the objects to file.json"""
        obj = User()
        storage.save()
        self.assertTrue(os.path.exists("file.json"))
        with open("file.json") as f:
            content = f.read()
        self.assertIn("User." + obj.id, content)

    def test_reload_restores_objects(self):
        """reload() loads objects back from file.json"""
        obj = User()
        obj.first_name = "Betty"
        obj.save()
        FileStorage._FileStorage__objects = {}
        storage.reload()
        key = "User." + obj.id
        self.assertIn(key, storage.all())
        self.assertIsInstance(storage.all()[key], User)
        self.assertEqual(storage.all()[key].first_name, "Betty")

    def test_reload_without_file(self):
        """reload() does nothing if file.json does not exist"""
        storage.reload()
        self.assertEqual(storage.all(), {})


if __name__ == "__main__":
    unittest.main()
