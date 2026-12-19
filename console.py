#!/usr/bin/python3
"""Console module that contains the entry point of the command interpreter"""
import cmd
import shlex
import models
from models.base_model import BaseModel
from models.user import User
from models.state import State
from models.city import City
from models.amenity import Amenity
from models.place import Place
from models.review import Review


class HBNBCommand(cmd.Cmd):
    """Command interpreter to manage the AirBnB objects"""

    prompt = "(hbnb) "
    classes = {
        "BaseModel": BaseModel, "User": User, "State": State,
        "City": City, "Amenity": Amenity, "Place": Place,
        "Review": Review,
    }

    def do_quit(self, arg):
        """Quit command to exit the program
        """
        return True

    def do_EOF(self, arg):
        """EOF command (Ctrl+D) to exit the program
        """
        print()
        return True

    def emptyline(self):
        """Does nothing when an empty line is entered"""
        pass

    def _parse(self, arg):
        """Splits the arguments and keeps quoted text together"""
        try:
            return shlex.split(arg)
        except ValueError:
            return arg.split()

    def _get_key(self, args, need_id=True):
        """Checks the class name and id and returns the storage key.

        Prints the right error message and returns None if
        something is wrong.
        """
        if len(args) == 0:
            print("** class name missing **")
            return None
        if args[0] not in self.classes:
            print("** class doesn't exist **")
            return None
        if not need_id:
            return args[0]
        if len(args) < 2:
            print("** instance id missing **")
            return None
        key = "{}.{}".format(args[0], args[1])
        if key not in models.storage.all():
            print("** no instance found **")
            return None
        return key

    def do_create(self, arg):
        """Creates a new instance, saves it and prints its id
        Usage: create <class name>
        """
        args = self._parse(arg)
        if self._get_key(args, need_id=False) is None:
            return
        obj = self.classes[args[0]]()
        obj.save()
        print(obj.id)

    def do_show(self, arg):
        """Prints the string representation of an instance
        Usage: show <class name> <id>
        """
        args = self._parse(arg)
        key = self._get_key(args)
        if key is not None:
            print(models.storage.all()[key])

    def do_destroy(self, arg):
        """Deletes an instance based on the class name and id
        Usage: destroy <class name> <id>
        """
        args = self._parse(arg)
        key = self._get_key(args)
        if key is not None:
            del models.storage.all()[key]
            models.storage.save()

    def do_all(self, arg):
        """Prints all instances, or all instances of one class
        Usage: all or all <class name>
        """
        args = self._parse(arg)
        if len(args) > 0 and args[0] not in self.classes:
            print("** class doesn't exist **")
            return
        result = []
        for key, obj in models.storage.all().items():
            if len(args) == 0 or key.split(".")[0] == args[0]:
                result.append(str(obj))
        print(result)

    def _cast(self, obj, name, value):
        """Casts the value to the type of the attribute"""
        current = getattr(obj, name, None)
        if type(current) in (int, float, str):
            try:
                return type(current)(value)
            except ValueError:
                return value
        for kind in (int, float):
            try:
                return kind(value)
            except ValueError:
                pass
        return value

    def do_update(self, arg):
        """Updates an instance by adding or updating one attribute
        Usage: update <class name> <id> <attribute name> "<attribute value>"
        """
        args = self._parse(arg)
        key = self._get_key(args)
        if key is None:
            return
        if len(args) < 3:
            print("** attribute name missing **")
            return
        if len(args) < 4:
            print("** value missing **")
            return
        obj = models.storage.all()[key]
        setattr(obj, args[2], self._cast(obj, args[2], args[3]))
        obj.save()


if __name__ == '__main__':
    HBNBCommand().cmdloop()
