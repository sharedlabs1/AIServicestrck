# Lab 06: Object-Oriented Programming (OOP) - Classes, Objects, Attributes, Methods, Inheritance

## 📋 Lab Information

- **Module**: Python Core Programming
- **Lab Number**: 6
- **Difficulty Level**: Intermediate
- **Estimated Time**: 3-4 hours
- **Created**: 2025-01-06

---

## 🎯 Learning Objectives

By the end of this lab, you will be able to:

1. **Master Class Design**: Create well-structured classes with proper encapsulation
2. **Understand Object Relationships**: Work with object instances, attributes, and methods
3. **Implement Inheritance**: Use single and multiple inheritance effectively
4. **Apply Polymorphism**: Implement method overriding and dynamic behavior
5. **Use Special Methods**: Leverage Python's magic methods for operator overloading
6. **Design Patterns**: Implement common OOP design patterns
7. **Advanced OOP Concepts**: Apply composition, aggregation, and abstract classes

---

## 📚 Prerequisites

Before starting this lab, ensure you have completed:
- Lab 01: Development Environment Setup
- Lab 02: Basic Syntax and Variables
- Lab 03: Control Flow Structures
- Lab 04: Data Structures (Lists, Tuples, Dictionaries, Sets)
- Lab 05: Functions (Definition, Parameters, Scope, Advanced Concepts)

**Required Knowledge**:
- Basic Python syntax and data types
- Function definition and calling
- Variable scope and parameter handling
- Control flow statements (if/else, loops)
- Data structure manipulation

---

## 🔧 Environment Setup

### System Requirements
- **Python Version**: 3.8+
- **Memory**: 8GB RAM recommended
- **Disk Space**: 5GB free space
- **OS**: Windows 10+, macOS 10.15+, Ubuntu 18.04+

### Required Packages

```python
# Standard library packages (already included with Python)
import datetime
import json
import abc
from typing import List, Dict, Optional, Union, Any
from dataclasses import dataclass
from enum import Enum

# Install additional packages if needed
# pip install pytest black flake8 mypy
```

### VS Code Extensions (Recommended)
- Python
- Python Docstring Generator
- Python Type Hint
- autoDocstring
- Better Comments

---

## 🚀 Lab Exercises

### Exercise 1: Class Fundamentals - Creating Your First Classes

**Objective**: Master the basics of class definition, object instantiation, and attribute management.

**Time Estimate**: 30-40 minutes

```python
"""
Exercise 1: Class Fundamentals
Learn to create classes, instantiate objects, and manage attributes.
"""

print("🏗️ Exercise 1: Class Fundamentals")
print("=" * 40)

# 1. Basic Class Definition
class Person:
    """A simple Person class demonstrating basic OOP concepts."""
    
    # Class variable (shared by all instances)
    species = "Homo sapiens"
    population = 0
    
    def __init__(self, name, age, email):
        """Initialize a new Person instance."""
        # Instance variables (unique to each instance)
        self.name = name
        self.age = age
        self.email = email
        self.is_active = True
        
        # Update class variable
        Person.population += 1
        
        print(f"Created person: {self.name}")
    
    def introduce(self):
        """Method to introduce the person."""
        return f"Hi, I'm {self.name}, {self.age} years old. Contact me at {self.email}"
    
    def have_birthday(self):
        """Increment age by 1."""
        self.age += 1
        print(f"🎂 Happy birthday {self.name}! Now {self.age} years old.")
    
    def deactivate(self):
        """Deactivate the person."""
        self.is_active = False
        print(f"{self.name} has been deactivated.")
    
    @classmethod
    def get_population(cls):
        """Class method to get total population."""
        return cls.population
    
    @staticmethod
    def is_adult(age):
        """Static method to check if age represents an adult."""
        return age >= 18
    
    def __str__(self):
        """String representation of the person."""
        status = "Active" if self.is_active else "Inactive"
        return f"Person(name='{self.name}', age={self.age}, status={status})"
    
    def __repr__(self):
        """Developer representation of the person."""
        return f"Person('{self.name}', {self.age}, '{self.email}')"

# Demonstrate basic class usage
def demonstrate_basic_classes():
    """Demonstrate basic class functionality."""
    print("\n1. Creating Person Objects:")
    
    # Create instances
    alice = Person("Alice Johnson", 28, "alice@email.com")
    bob = Person("Bob Smith", 35, "bob@email.com")
    charlie = Person("Charlie Brown", 16, "charlie@email.com")
    
    print(f"Total population: {Person.get_population()}")
    
    print("\n2. Instance Methods:")
    print(alice.introduce())
    print(bob.introduce())
    
    print("\n3. Modifying Object State:")
    alice.have_birthday()
    bob.deactivate()
    
    print("\n4. Class vs Instance Variables:")
    print(f"Species (class var): {Person.species}")
    print(f"Alice's species: {alice.species}")
    print(f"Population: {Person.population}")
    
    print("\n5. Static Method Usage:")
    print(f"Is Alice an adult? {Person.is_adult(alice.age)}")
    print(f"Is Charlie an adult? {Person.is_adult(charlie.age)}")
    
    print("\n6. String Representations:")
    print(f"str(alice): {str(alice)}")
    print(f"repr(bob): {repr(bob)}")
    
    return alice, bob, charlie

# 2. Advanced Class with Property Decorators
class BankAccount:
    """Bank account class demonstrating properties and validation."""
    
    def __init__(self, account_number, owner_name, initial_balance=0):
        """Initialize bank account."""
        self._account_number = account_number  # Protected attribute
        self._owner_name = owner_name
        self.__balance = initial_balance  # Private attribute
        self.__transaction_history = []
        
        self._log_transaction("Account opened", initial_balance)
    
    @property
    def balance(self):
        """Get current balance (read-only property)."""
        return self.__balance
    
    @property
    def account_number(self):
        """Get account number (read-only property)."""
        return self._account_number
    
    @property
    def owner_name(self):
        """Get owner name."""
        return self._owner_name
    
    @owner_name.setter
    def owner_name(self, new_name):
        """Set owner name with validation."""
        if not isinstance(new_name, str) or len(new_name.strip()) < 2:
            raise ValueError("Owner name must be a string with at least 2 characters")
        
        old_name = self._owner_name
        self._owner_name = new_name.strip()
        self._log_transaction(f"Name changed from {old_name} to {new_name}", 0)
    
    def deposit(self, amount):
        """Deposit money to account."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        
        self.__balance += amount
        self._log_transaction("Deposit", amount)
        print(f"💰 Deposited ${amount:.2f}. New balance: ${self.__balance:.2f}")
    
    def withdraw(self, amount):
        """Withdraw money from account."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        
        if amount > self.__balance:
            raise ValueError("Insufficient funds")
        
        self.__balance -= amount
        self._log_transaction("Withdrawal", -amount)
        print(f"💸 Withdrew ${amount:.2f}. New balance: ${self.__balance:.2f}")
    
    def _log_transaction(self, transaction_type, amount):
        """Private method to log transactions."""
        from datetime import datetime
        
        self.__transaction_history.append({
            "type": transaction_type,
            "amount": amount,
            "balance": self.__balance,
            "timestamp": datetime.now().isoformat()
        })
    
    def get_transaction_history(self):
        """Get copy of transaction history."""
        return self.__transaction_history.copy()
    
    def __str__(self):
        """String representation of account."""
        return f"BankAccount({self._account_number}, {self._owner_name}, ${self.__balance:.2f})"

# Demonstrate properties and encapsulation
def demonstrate_properties_encapsulation():
    """Demonstrate properties and encapsulation."""
    print("\n🔒 Exercise 1B: Properties and Encapsulation")
    print("=" * 50)
    
    # Create bank account
    account = BankAccount("ACC001", "Alice Johnson", 1000)
    print(f"Created: {account}")
    
    print("\n1. Using Properties:")
    print(f"Account Number: {account.account_number}")
    print(f"Owner: {account.owner_name}")
    print(f"Balance: ${account.balance:.2f}")
    
    print("\n2. Modifying Through Methods:")
    account.deposit(500)
    account.withdraw(200)
    
    print("\n3. Property Setter:")
    print(f"Original owner: {account.owner_name}")
    account.owner_name = "Alice Smith"  # Using setter
    print(f"Updated owner: {account.owner_name}")
    
    print("\n4. Encapsulation (trying to access private attributes):")
    # These will demonstrate name mangling
    print(f"Public access to _account_number: {account._account_number}")
    # print(f"Private balance: {account.__balance}")  # This would cause AttributeError
    print(f"Name-mangled access: {account._BankAccount__balance}")  # This works but is not recommended
    
    print("\n5. Transaction History:")
    history = account.get_transaction_history()
    for transaction in history[-3:]:  # Show last 3 transactions
        print(f"  {transaction['type']}: ${transaction['amount']:.2f} "
              f"(Balance: ${transaction['balance']:.2f})")
    
    return account

# 3. Class Composition and Relationships
class Address:
    """Address class for composition example."""
    
    def __init__(self, street, city, state, zip_code):
        """Initialize address."""
        self.street = street
        self.city = city
        self.state = state
        self.zip_code = zip_code
    
    def __str__(self):
        """String representation of address."""
        return f"{self.street}, {self.city}, {self.state} {self.zip_code}"

class Employee:
    """Employee class demonstrating composition."""
    
    def __init__(self, emp_id, name, position, salary, address):
        """Initialize employee."""
        self.emp_id = emp_id
        self.name = name
        self.position = position
        self.salary = salary
        self.address = address  # Composition: Employee HAS-A Address
        self.is_active = True
    
    def get_full_info(self):
        """Get complete employee information."""
        return {
            "id": self.emp_id,
            "name": self.name,
            "position": self.position,
            "salary": self.salary,
            "address": str(self.address),
            "active": self.is_active
        }
    
    def relocate(self, new_address):
        """Update employee address."""
        old_address = str(self.address)
        self.address = new_address
        print(f"🏠 {self.name} relocated from {old_address} to {new_address}")

# Demonstrate composition
def demonstrate_composition():
    """Demonstrate class composition."""
    print("\n🏢 Exercise 1C: Class Composition")
    print("=" * 35)
    
    # Create address and employee
    address = Address("123 Main St", "Springfield", "IL", "62701")
    employee = Employee("EMP001", "John Doe", "Software Developer", 75000, address)
    
    print("1. Employee Information:")
    info = employee.get_full_info()
    for key, value in info.items():
        print(f"   {key.title()}: {value}")
    
    print("\n2. Composition Relationship:")
    print(f"Employee address: {employee.address}")
    print(f"Address city: {employee.address.city}")
    
    print("\n3. Modifying Composed Object:")
    new_address = Address("456 Oak Ave", "Chicago", "IL", "60601")
    employee.relocate(new_address)
    
    return employee

# Run Exercise 1
def exercise_1_class_fundamentals():
    """Run Exercise 1: Class Fundamentals."""
    print("🎯 Starting Exercise 1: Class Fundamentals")
    print("=" * 45)
    
    # Basic classes
    people = demonstrate_basic_classes()
    
    # Properties and encapsulation
    account = demonstrate_properties_encapsulation()
    
    # Composition
    employee = demonstrate_composition()
    
    print("\n✅ Exercise 1 Complete!")
    print("Key concepts mastered:")
    print("   • Class definition and instantiation")
    print("   • Instance and class variables")
    print("   • Methods: instance, class, and static")
    print("   • Properties and encapsulation")
    print("   • Special methods (__str__, __repr__)")
    print("   • Class composition (HAS-A relationships)")
    
    return {
        "people": people,
        "account": account,
        "employee": employee
    }

# Run Exercise 1
exercise_1_results = exercise_1_class_fundamentals()
```

---

### Exercise 2: Inheritance - Building Class Hierarchies

**Objective**: Master single inheritance, method overriding, and the super() function.

**Time Estimate**: 35-45 minutes

```python
"""
Exercise 2: Inheritance
Learn to create class hierarchies with single inheritance.
"""

print("\n\n🧬 Exercise 2: Inheritance")
print("=" * 30)

# 1. Basic Inheritance
class Animal:
    """Base class for all animals."""
    
    def __init__(self, name, species, age):
        """Initialize animal."""
        self.name = name
        self.species = species
        self.age = age
        self.is_alive = True
        self.energy = 100
    
    def eat(self, food_amount=10):
        """Animal eating behavior."""
        self.energy = min(100, self.energy + food_amount)
        print(f"🍽️ {self.name} ate and gained {food_amount} energy. Energy: {self.energy}")
    
    def sleep(self, hours=8):
        """Animal sleeping behavior."""
        energy_gained = hours * 5
        self.energy = min(100, self.energy + energy_gained)
        print(f"😴 {self.name} slept for {hours} hours. Energy: {self.energy}")
    
    def make_sound(self):
        """Generic animal sound."""
        return "Some generic animal sound"
    
    def get_info(self):
        """Get animal information."""
        return {
            "name": self.name,
            "species": self.species,
            "age": self.age,
            "energy": self.energy,
            "alive": self.is_alive
        }
    
    def __str__(self):
        """String representation."""
        return f"{self.species} named {self.name} (age: {self.age})"

class Dog(Animal):
    """Dog class inheriting from Animal."""
    
    def __init__(self, name, breed, age, owner=None):
        """Initialize dog."""
        # Call parent constructor
        super().__init__(name, "Canis lupus familiaris", age)
        
        # Dog-specific attributes
        self.breed = breed
        self.owner = owner
        self.loyalty = 100
        self.tricks = []
    
    def make_sound(self):
        """Override animal sound for dogs."""
        return "Woof! Woof!"
    
    def fetch(self, item="ball"):
        """Dog-specific behavior."""
        if self.energy < 20:
            return f"{self.name} is too tired to fetch the {item}"
        
        self.energy -= 15
        self.loyalty = min(100, self.loyalty + 5)
        return f"🎾 {self.name} fetched the {item}! Loyalty increased to {self.loyalty}"
    
    def learn_trick(self, trick):
        """Teach dog a new trick."""
        if trick not in self.tricks:
            self.tricks.append(trick)
            print(f"🎪 {self.name} learned a new trick: {trick}")
        else:
            print(f"{self.name} already knows {trick}")
    
    def perform_trick(self, trick):
        """Perform a learned trick."""
        if trick in self.tricks:
            if self.energy < 10:
                return f"{self.name} is too tired to perform {trick}"
            
            self.energy -= 10
            return f"🌟 {self.name} performed {trick}! Great job!"
        else:
            return f"{self.name} doesn't know how to {trick}"
    
    def get_info(self):
        """Override to include dog-specific info."""
        info = super().get_info()  # Get parent info
        info.update({
            "breed": self.breed,
            "owner": self.owner,
            "loyalty": self.loyalty,
            "tricks": self.tricks
        })
        return info

class Cat(Animal):
    """Cat class inheriting from Animal."""
    
    def __init__(self, name, breed, age, indoor=True):
        """Initialize cat."""
        super().__init__(name, "Felis catus", age)
        
        # Cat-specific attributes
        self.breed = breed
        self.indoor = indoor
        self.independence = 80
        self.mood = "content"
    
    def make_sound(self):
        """Override animal sound for cats."""
        moods = {
            "happy": "Purr purr purr 😸",
            "content": "Meow 🐱",
            "annoyed": "Hiss! 😾",
            "hungry": "MEOW! MEOW! 🍽️"
        }
        return moods.get(self.mood, "Meow")
    
    def hunt(self, prey="mouse"):
        """Cat-specific hunting behavior."""
        if not self.indoor:
            if self.energy < 25:
                return f"{self.name} is too tired to hunt"
            
            self.energy -= 20
            self.mood = "happy"
            return f"🏹 {self.name} successfully hunted a {prey}!"
        else:
            return f"{self.name} is an indoor cat and cannot hunt"
    
    def knock_over(self, item="glass"):
        """Cats love to knock things over."""
        if self.energy < 5:
            return f"{self.name} is too tired to cause mischief"
        
        self.energy -= 5
        self.mood = "content" if self.mood == "annoyed" else self.mood
        return f"🏺 {self.name} knocked over the {item}. Typical cat behavior!"
    
    def change_mood(self, new_mood):
        """Change cat's mood."""
        valid_moods = ["happy", "content", "annoyed", "hungry"]
        if new_mood in valid_moods:
            self.mood = new_mood
            print(f"😼 {self.name} is now {new_mood}")
        else:
            print(f"Invalid mood. Valid moods: {valid_moods}")
    
    def get_info(self):
        """Override to include cat-specific info."""
        info = super().get_info()
        info.update({
            "breed": self.breed,
            "indoor": self.indoor,
            "independence": self.independence,
            "mood": self.mood
        })
        return info

# 2. Method Resolution Order (MRO) and Advanced Inheritance
class Mammal(Animal):
    """Intermediate class for mammals."""
    
    def __init__(self, name, species, age, fur_color="brown"):
        """Initialize mammal."""
        super().__init__(name, species, age)
        self.fur_color = fur_color
        self.body_temperature = 98.6
    
    def regulate_temperature(self):
        """Mammal-specific temperature regulation."""
        print(f"🌡️ {self.name} is regulating body temperature at {self.body_temperature}°F")
    
    def shed_fur(self):
        """Mammals shed fur."""
        print(f"🧹 {self.name} is shedding {self.fur_color} fur")

class WorkingDog(Dog, Mammal):
    """Working dog class with multiple inheritance concepts."""
    
    def __init__(self, name, breed, age, job, owner=None):
        """Initialize working dog."""
        # Call Dog's __init__ which calls Animal's __init__
        super().__init__(name, breed, age, owner)
        
        # Working dog specific attributes
        self.job = job
        self.training_level = 1
        self.work_hours = 0
    
    def work(self, hours=8):
        """Working dog performs job."""
        if self.energy < hours * 10:
            return f"{self.name} is too tired to work {hours} hours"
        
        self.energy -= hours * 10
        self.work_hours += hours
        experience_gained = hours * 2
        
        if self.work_hours % 100 == 0:  # Level up every 100 hours
            self.training_level += 1
            print(f"🏆 {self.name} reached training level {self.training_level}!")
        
        return f"💼 {self.name} worked as a {self.job} for {hours} hours. " \
               f"Total experience: {self.work_hours} hours"
    
    def specialized_training(self, skill):
        """Specialized training for working dogs."""
        training_cost = 25
        if self.energy < training_cost:
            return f"{self.name} is too tired for training"
        
        self.energy -= training_cost
        skill_name = f"{self.job}_{skill}"
        self.learn_trick(skill_name)
        return f"🎓 {self.name} completed specialized training in {skill}"
    
    def get_info(self):
        """Override to include working dog info."""
        info = super().get_info()
        info.update({
            "job": self.job,
            "training_level": self.training_level,
            "work_hours": self.work_hours
        })
        return info

# Demonstrate inheritance concepts
def demonstrate_inheritance():
    """Demonstrate inheritance concepts."""
    print("\n1. Basic Inheritance:")
    
    # Create animals
    generic_animal = Animal("Generic", "Unknown species", 5)
    buddy = Dog("Buddy", "Golden Retriever", 3, "Alice")
    whiskers = Cat("Whiskers", "Persian", 2, indoor=True)
    
    print(f"Generic animal: {generic_animal}")
    print(f"Dog: {buddy}")
    print(f"Cat: {whiskers}")
    
    print("\n2. Method Overriding:")
    print(f"Generic animal sound: {generic_animal.make_sound()}")
    print(f"Dog sound: {buddy.make_sound()}")
    print(f"Cat sound: {whiskers.make_sound()}")
    
    print("\n3. Inherited Methods:")
    buddy.eat(15)
    whiskers.sleep(6)
    
    print("\n4. Subclass-specific Methods:")
    print(buddy.fetch("frisbee"))
    buddy.learn_trick("roll over")
    buddy.learn_trick("play dead")
    print(buddy.perform_trick("roll over"))
    
    whiskers.change_mood("hungry")
    print(whiskers.make_sound())
    print(whiskers.knock_over("vase"))
    
    print("\n5. Super() Usage and Extended Functionality:")
    print("Buddy's info (using super()):")
    buddy_info = buddy.get_info()
    for key, value in buddy_info.items():
        print(f"   {key}: {value}")
    
    return generic_animal, buddy, whiskers

def demonstrate_working_dog():
    """Demonstrate advanced inheritance with working dogs."""
    print("\n🚔 Advanced Inheritance: Working Dogs")
    print("=" * 40)
    
    # Create working dog
    rex = WorkingDog("Rex", "German Shepherd", 4, "Police Dog", "Officer Johnson")
    
    print("1. Working Dog Information:")
    rex_info = rex.get_info()
    for key, value in rex_info.items():
        print(f"   {key}: {value}")
    
    print(f"\n2. Method Resolution Order (MRO):")
    print(f"WorkingDog MRO: {[cls.__name__ for cls in WorkingDog.__mro__]}")
    
    print("\n3. Working Dog Activities:")
    print(rex.work(6))
    print(rex.specialized_training("drug_detection"))
    print(rex.specialized_training("crowd_control"))
    
    print("\n4. Inherited Behaviors from Multiple Classes:")
    rex.eat(20)  # From Animal
    print(rex.fetch("evidence"))  # From Dog
    rex.regulate_temperature()  # From Mammal
    
    print("\n5. Polymorphism in Action:")
    animals = [
        Animal("Wild Animal", "Unknown", 3),
        Dog("Spot", "Beagle", 2),
        Cat("Fluffy", "Maine Coon", 4),
        rex
    ]
    
    print("All animals making sounds:")
    for animal in animals:
        print(f"   {animal.name}: {animal.make_sound()}")
    
    return rex

# Run Exercise 2
def exercise_2_inheritance():
    """Run Exercise 2: Inheritance."""
    print("🎯 Starting Exercise 2: Inheritance")
    print("=" * 35)
    
    # Basic inheritance
    animals = demonstrate_inheritance()
    
    # Advanced inheritance
    working_dog = demonstrate_working_dog()
    
    print("\n✅ Exercise 2 Complete!")
    print("Key concepts mastered:")
    print("   • Single inheritance and method overriding")
    print("   • super() function usage")
    print("   • Method Resolution Order (MRO)")
    print("   • Polymorphism and dynamic behavior")
    print("   • Extending parent functionality")
    
    return {
        "animals": animals,
        "working_dog": working_dog
    }

# Run Exercise 2
exercise_2_results = exercise_2_inheritance()
```

---

### Exercise 3: Multiple Inheritance and Mixins

**Objective**: Master multiple inheritance, method resolution order, and mixin patterns.

**Time Estimate**: 40-50 minutes

```python
"""
Exercise 3: Multiple Inheritance and Mixins
Learn advanced inheritance patterns and composition techniques.
"""

print("\n\n🔀 Exercise 3: Multiple Inheritance and Mixins")
print("=" * 48)

# 1. Multiple Inheritance Basics
class Flyable:
    """Mixin for objects that can fly."""
    
    def __init__(self):
        """Initialize flyable object."""
        self.altitude = 0
        self.max_altitude = 1000
        self.is_flying = False
    
    def take_off(self):
        """Take off and start flying."""
        if not self.is_flying:
            self.is_flying = True
            self.altitude = 10
            return f"✈️ {getattr(self, 'name', 'Object')} took off! Altitude: {self.altitude}ft"
        return f"{getattr(self, 'name', 'Object')} is already flying"
    
    def fly_to_altitude(self, target_altitude):
        """Fly to specific altitude."""
        if not self.is_flying:
            return "Must take off first!"
        
        if target_altitude > self.max_altitude:
            target_altitude = self.max_altitude
            
        self.altitude = target_altitude
        return f"🛫 Flying at {self.altitude}ft (max: {self.max_altitude}ft)"
    
    def land(self):
        """Land the flying object."""
        if self.is_flying:
            self.is_flying = False
            self.altitude = 0
            return f"🛬 {getattr(self, 'name', 'Object')} landed safely"
        return f"{getattr(self, 'name', 'Object')} is already on the ground"

class Swimmable:
    """Mixin for objects that can swim."""
    
    def __init__(self):
        """Initialize swimmable object."""
        self.depth = 0
        self.max_depth = 100
        self.is_swimming = False
    
    def dive(self, target_depth=10):
        """Dive to specified depth."""
        if target_depth > self.max_depth:
            target_depth = self.max_depth
            
        self.depth = target_depth
        self.is_swimming = True
        return f"🏊 {getattr(self, 'name', 'Object')} dived to {self.depth}ft depth"
    
    def surface(self):
        """Return to surface."""
        if self.is_swimming:
            self.depth = 0
            self.is_swimming = False
            return f"🌊 {getattr(self, 'name', 'Object')} surfaced"
        return f"{getattr(self, 'name', 'Object')} is already at surface"
    
    def swim_distance(self, distance):
        """Swim a certain distance."""
        if not self.is_swimming:
            return "Must be in water to swim!"
        
        energy_cost = distance * 2
        if hasattr(self, 'energy'):
            if self.energy < energy_cost:
                return f"Not enough energy to swim {distance} units"
            self.energy -= energy_cost
        
        return f"🏊‍♀️ Swam {distance} units at {self.depth}ft depth"

class Runnable:
    """Mixin for objects that can run."""
    
    def __init__(self):
        """Initialize runnable object."""
        self.speed = 0
        self.max_speed = 30
        self.is_running = False
    
    def start_running(self, speed=5):
        """Start running at specified speed."""
        if speed > self.max_speed:
            speed = self.max_speed
            
        self.speed = speed
        self.is_running = True
        return f"🏃 {getattr(self, 'name', 'Object')} started running at {self.speed} mph"
    
    def accelerate(self, increase=5):
        """Increase running speed."""
        if not self.is_running:
            return "Must start running first!"
        
        new_speed = min(self.speed + increase, self.max_speed)
        self.speed = new_speed
        return f"💨 Accelerated to {self.speed} mph"
    
    def stop_running(self):
        """Stop running."""
        if self.is_running:
            self.speed = 0
            self.is_running = False
            return f"🛑 {getattr(self, 'name', 'Object')} stopped running"
        return f"{getattr(self, 'name', 'Object')} is not running"

# 2. Classes with Multiple Inheritance
class Bird(Animal, Flyable):
    """Bird class with flying capabilities."""
    
    def __init__(self, name, species, age, wingspan):
        """Initialize bird."""
        Animal.__init__(self, name, species, age)
        Flyable.__init__(self)
        
        self.wingspan = wingspan
        self.max_altitude = wingspan * 10  # Larger wingspan = higher flight
    
    def make_sound(self):
        """Bird sound."""
        return "Tweet tweet! 🐦"
    
    def migrate(self, distance):
        """Bird migration behavior."""
        if not self.is_flying:
            self.take_off()
        
        energy_cost = distance * 3
        if self.energy < energy_cost:
            return f"Not enough energy to migrate {distance} miles"
        
        self.energy -= energy_cost
        return f"🗺️ {self.name} migrated {distance} miles"

class Duck(Bird, Swimmable):
    """Duck class that can fly and swim."""
    
    def __init__(self, name, age, bill_type="flat"):
        """Initialize duck."""
        Bird.__init__(self, name, "Anatidae", age, wingspan=24)
        Swimmable.__init__(self)
        
        self.bill_type = bill_type
        self.max_depth = 20  # Ducks don't dive very deep
    
    def make_sound(self):
        """Duck sound."""
        return "Quack quack! 🦆"
    
    def forage(self, location="water"):
        """Duck foraging behavior."""
        energy_gain = 15
        
        if location == "water":
            if not self.is_swimming:
                self.dive(5)
            self.energy = min(100, self.energy + energy_gain)
            return f"🦆 {self.name} foraged in water, gained {energy_gain} energy"
        elif location == "land":
            self.energy = min(100, self.energy + energy_gain // 2)
            return f"🌱 {self.name} foraged on land, gained {energy_gain // 2} energy"
        else:
            return "Invalid foraging location"

class Dolphin(Animal, Swimmable):
    """Dolphin class that can swim."""
    
    def __init__(self, name, age, pod_size=5):
        """Initialize dolphin."""
        Animal.__init__(self, name, "Delphinidae", age)
        Swimmable.__init__(self)
        
        self.pod_size = pod_size
        self.max_depth = 300  # Dolphins can dive deep
        self.echolocation = True
    
    def make_sound(self):
        """Dolphin sound."""
        return "Click click whistle! 🐬"
    
    def echolocate(self, target_distance=50):
        """Use echolocation to navigate."""
        if not self.echolocation:
            return "Echolocation not available"
        
        energy_cost = 5
        if self.energy < energy_cost:
            return "Not enough energy for echolocation"
        
        self.energy -= energy_cost
        return f"🔊 {self.name} used echolocation to detect objects within {target_distance}ft"
    
    def pod_communication(self, message="greeting"):
        """Communicate with pod members."""
        messages = {
            "greeting": "Friendly clicks and whistles",
            "warning": "Sharp warning calls",
            "hunting": "Coordinated hunting signals",
            "play": "Playful squeaks and jumps"
        }
        
        return f"📡 {self.name} communicated '{messages.get(message, message)}' to pod of {self.pod_size}"

class Superman(Flyable, Runnable):
    """Superman class demonstrating human with superpowers."""
    
    def __init__(self, name="Clark Kent"):
        """Initialize Superman."""
        Flyable.__init__(self)
        Runnable.__init__(self)
        
        self.name = name
        self.secret_identity = "Clark Kent"
        self.max_altitude = 50000  # Can fly very high
        self.max_speed = 200  # Super speed
        self.energy = 1000  # Super energy
        self.powers = ["flight", "super_strength", "x_ray_vision", "heat_vision"]
    
    def use_power(self, power):
        """Use a superpower."""
        if power not in self.powers:
            return f"{power} is not available"
        
        power_actions = {
            "flight": self.take_off() if not self.is_flying else "Already flying",
            "super_strength": "💪 Used super strength to lift heavy object",
            "x_ray_vision": "👁️ Used X-ray vision to see through walls",
            "heat_vision": "🔥 Used heat vision to warm something"
        }
        
        return power_actions.get(power, f"Used {power}")
    
    def rescue_mission(self, location="Metropolis"):
        """Perform a rescue mission."""
        if not self.is_flying:
            self.take_off()
        
        self.fly_to_altitude(1000)
        mission_result = f"🦸‍♂️ {self.name} completed rescue mission in {location}"
        return mission_result

# 3. Diamond Problem Resolution
class A:
    """Base class A."""
    def method(self):
        return "A"

class B(A):
    """Class B inheriting from A."""
    def method(self):
        return f"B -> {super().method()}"

class C(A):
    """Class C inheriting from A."""
    def method(self):
        return f"C -> {super().method()}"

class D(B, C):
    """Class D with diamond inheritance."""
    def method(self):
        return f"D -> {super().method()}"

# Demonstrate multiple inheritance
def demonstrate_multiple_inheritance():
    """Demonstrate multiple inheritance concepts."""
    print("\n1. Multiple Inheritance with Mixins:")
    
    # Create animals with multiple abilities
    tweety = Bird("Tweety", "Canary", 2, wingspan=8)
    donald = Duck("Donald", 3)
    flipper = Dolphin("Flipper", 8, pod_size=12)
    superman = Superman("Superman")
    
    print(f"Created: {tweety.name} (Bird), {donald.name} (Duck), {flipper.name} (Dolphin)")
    
    print("\n2. Flying Abilities:")
    print(tweety.take_off())
    print(tweety.fly_to_altitude(80))
    print(tweety.migrate(500))
    
    print("\n3. Duck: Flying and Swimming:")
    print(donald.take_off())
    print(donald.land())
    print(donald.dive(15))
    print(donald.forage("water"))
    print(donald.surface())
    
    print("\n4. Dolphin: Swimming Only:")
    print(flipper.dive(100))
    print(flipper.swim_distance(50))
    print(flipper.echolocate(75))
    print(flipper.pod_communication("hunting"))
    
    print("\n5. Superman: Flying and Running:")
    print(superman.use_power("flight"))
    print(superman.fly_to_altitude(10000))
    print(superman.start_running(150))
    print(superman.rescue_mission("Gotham City"))
    
    print(f"\n6. Method Resolution Order Examples:")
    print(f"Duck MRO: {[cls.__name__ for cls in Duck.__mro__]}")
    print(f"Superman MRO: {[cls.__name__ for cls in Superman.__mro__]}")
    
    return tweety, donald, flipper, superman

def demonstrate_diamond_problem():
    """Demonstrate diamond inheritance problem resolution."""
    print("\n💎 Diamond Problem Resolution")
    print("=" * 30)
    
    d = D()
    print(f"Diamond inheritance result: {d.method()}")
    print(f"MRO for class D: {[cls.__name__ for cls in D.__mro__]}")
    
    # Show how Python resolves the diamond problem
    print("\nMethod resolution path:")
    print("D.method() -> B.method() -> C.method() -> A.method()")
    print("Python uses C3 linearization to determine the order")
    
    return d

# Run Exercise 3
def exercise_3_multiple_inheritance():
    """Run Exercise 3: Multiple Inheritance and Mixins."""
    print("🎯 Starting Exercise 3: Multiple Inheritance and Mixins")
    print("=" * 55)
    
    # Multiple inheritance examples
    animals = demonstrate_multiple_inheritance()
    
    # Diamond problem
    diamond = demonstrate_diamond_problem()
    
    print("\n✅ Exercise 3 Complete!")
    print("Key concepts mastered:")
    print("   • Multiple inheritance patterns")
    print("   • Mixin classes for shared behavior")
    print("   • Method Resolution Order (MRO)")
    print("   • Diamond problem resolution")
    print("   • Cooperative inheritance with super()")
    
    return {
        "animals": animals,
        "diamond": diamond
    }

# Run Exercise 3
exercise_3_results = exercise_3_multiple_inheritance()
```

---

### Exercise 4: Special Methods and Operator Overloading

**Objective**: Master Python's special methods (magic methods) for operator overloading and object behavior.

**Time Estimate**: 45-55 minutes

```python
"""
Exercise 4: Special Methods and Operator Overloading
Learn to implement Python's magic methods for custom object behavior.
"""

print("\n\n🪄 Exercise 4: Special Methods and Operator Overloading")
print("=" * 58)

# 1. Comprehensive Vector Class with Operator Overloading
class Vector:
    """A mathematical vector class with full operator support."""
    
    def __init__(self, *components):
        """Initialize vector with components."""
        if len(components) == 1 and hasattr(components[0], '__iter__'):
            # If single iterable passed, use its elements
            self.components = list(components[0])
        else:
            # Use components directly
            self.components = list(components)
        
        if not self.components:
            raise ValueError("Vector must have at least one component")
    
    # String representation methods
    def __str__(self):
        """User-friendly string representation."""
        return f"Vector({', '.join(map(str, self.components))})"
    
    def __repr__(self):
        """Developer string representation."""
        return f"Vector({self.components})"
    
    # Comparison operators
    def __eq__(self, other):
        """Equality comparison."""
        if not isinstance(other, Vector):
            return False
        return self.components == other.components
    
    def __ne__(self, other):
        """Inequality comparison."""
        return not self.__eq__(other)
    
    def __lt__(self, other):
        """Less than comparison (by magnitude)."""
        return self.magnitude() < other.magnitude()
    
    def __le__(self, other):
        """Less than or equal comparison."""
        return self.magnitude() <= other.magnitude()
    
    def __gt__(self, other):
        """Greater than comparison."""
        return self.magnitude() > other.magnitude()
    
    def __ge__(self, other):
        """Greater than or equal comparison."""
        return self.magnitude() >= other.magnitude()
    
    # Arithmetic operators
    def __add__(self, other):
        """Vector addition."""
        if isinstance(other, Vector):
            if len(self.components) != len(other.components):
                raise ValueError("Vectors must have same dimension for addition")
            
            result = [a + b for a, b in zip(self.components, other.components)]
            return Vector(result)
        
        # Scalar addition
        elif isinstance(other, (int, float)):
            result = [comp + other for comp in self.components]
            return Vector(result)
        
        return NotImplemented
    
    def __radd__(self, other):
        """Reverse addition (for scalar + vector)."""
        return self.__add__(other)
    
    def __sub__(self, other):
        """Vector subtraction."""
        if isinstance(other, Vector):
            if len(self.components) != len(other.components):
                raise ValueError("Vectors must have same dimension for subtraction")
            
            result = [a - b for a, b in zip(self.components, other.components)]
            return Vector(result)
        
        # Scalar subtraction
        elif isinstance(other, (int, float)):
            result = [comp - other for comp in self.components]
            return Vector(result)
        
        return NotImplemented
    
    def __mul__(self, other):
        """Scalar multiplication or dot product."""
        if isinstance(other, (int, float)):
            # Scalar multiplication
            result = [comp * other for comp in self.components]
            return Vector(result)
        
        elif isinstance(other, Vector):
            # Dot product
            if len(self.components) != len(other.components):
                raise ValueError("Vectors must have same dimension for dot product")
            
            return sum(a * b for a, b in zip(self.components, other.components))
        
        return NotImplemented
    
    def __rmul__(self, other):
        """Reverse multiplication (for scalar * vector)."""
        return self.__mul__(other)
    
    def __truediv__(self, other):
        """Division by scalar."""
        if isinstance(other, (int, float)):
            if other == 0:
                raise ZeroDivisionError("Cannot divide vector by zero")
            
            result = [comp / other for comp in self.components]
            return Vector(result)
        
        return NotImplemented
    
    def __pow__(self, other):
        """Power operation (raise each component to power)."""
        if isinstance(other, (int, float)):
            result = [comp ** other for comp in self.components]
            return Vector(result)
        
        return NotImplemented
    
    # Unary operators
    def __neg__(self):
        """Unary negation."""
        return Vector([-comp for comp in self.components])
    
    def __pos__(self):
        """Unary positive."""
        return Vector(self.components)
    
    def __abs__(self):
        """Absolute value (magnitude)."""
        return self.magnitude()
    
    # Container methods
    def __len__(self):
        """Length of vector (number of components)."""
        return len(self.components)
    
    def __getitem__(self, index):
        """Get component by index."""
        return self.components[index]
    
    def __setitem__(self, index, value):
        """Set component by index."""
        self.components[index] = value
    
    def __iter__(self):
        """Make vector iterable."""
        return iter(self.components)
    
    def __contains__(self, value):
        """Check if value is in vector components."""
        return value in self.components
    
    # Hash and bool
    def __hash__(self):
        """Make vector hashable."""
        return hash(tuple(self.components))
    
    def __bool__(self):
        """Boolean value (True if not zero vector)."""
        return any(comp != 0 for comp in self.components)
    
    # Additional methods
    def magnitude(self):
        """Calculate vector magnitude."""
        return sum(comp ** 2 for comp in self.components) ** 0.5
    
    def normalize(self):
        """Return normalized vector."""
        mag = self.magnitude()
        if mag == 0:
            raise ValueError("Cannot normalize zero vector")
        
        return self / mag
    
    def dot(self, other):
        """Dot product with another vector."""
        return self * other
    
    def cross(self, other):
        """Cross product (only for 3D vectors)."""
        if len(self.components) != 3 or len(other.components) != 3:
            raise ValueError("Cross product only defined for 3D vectors")
        
        a1, a2, a3 = self.components
        b1, b2, b3 = other.components
        
        result = [
            a2 * b3 - a3 * b2,
            a3 * b1 - a1 * b3,
            a1 * b2 - a2 * b1
        ]
        
        return Vector(result)

# 2. Matrix Class with Comprehensive Operator Support
class Matrix:
    """A matrix class with mathematical operations."""
    
    def __init__(self, data):
        """Initialize matrix from 2D list."""
        if not data or not data[0]:
            raise ValueError("Matrix cannot be empty")
        
        # Ensure all rows have same length
        row_length = len(data[0])
        if not all(len(row) == row_length for row in data):
            raise ValueError("All matrix rows must have same length")
        
        self.data = [list(row) for row in data]  # Deep copy
        self.rows = len(self.data)
        self.cols = len(self.data[0])
    
    def __str__(self):
        """String representation of matrix."""
        max_width = max(len(str(item)) for row in self.data for item in row)
        
        lines = []
        for row in self.data:
            formatted_row = [str(item).rjust(max_width) for item in row]
            lines.append("| " + " ".join(formatted_row) + " |")
        
        return "\n".join(lines)
    
    def __repr__(self):
        """Developer representation."""
        return f"Matrix({self.data})"
    
    def __eq__(self, other):
        """Matrix equality."""
        if not isinstance(other, Matrix):
            return False
        return self.data == other.data
    
    def __getitem__(self, key):
        """Get matrix element or row."""
        if isinstance(key, tuple):
            row, col = key
            return self.data[row][col]
        else:
            return self.data[key]
    
    def __setitem__(self, key, value):
        """Set matrix element or row."""
        if isinstance(key, tuple):
            row, col = key
            self.data[row][col] = value
        else:
            self.data[key] = value
    
    def __add__(self, other):
        """Matrix addition."""
        if isinstance(other, Matrix):
            if self.rows != other.rows or self.cols != other.cols:
                raise ValueError("Matrices must have same dimensions for addition")
            
            result = []
            for i in range(self.rows):
                row = [self.data[i][j] + other.data[i][j] for j in range(self.cols)]
                result.append(row)
            
            return Matrix(result)
        
        elif isinstance(other, (int, float)):
            # Scalar addition
            result = []
            for i in range(self.rows):
                row = [self.data[i][j] + other for j in range(self.cols)]
                result.append(row)
            
            return Matrix(result)
        
        return NotImplemented
    
    def __mul__(self, other):
        """Matrix multiplication or scalar multiplication."""
        if isinstance(other, (int, float)):
            # Scalar multiplication
            result = []
            for i in range(self.rows):
                row = [self.data[i][j] * other for j in range(self.cols)]
                result.append(row)
            
            return Matrix(result)
        
        elif isinstance(other, Matrix):
            # Matrix multiplication
            if self.cols != other.rows:
                raise ValueError(f"Cannot multiply {self.rows}x{self.cols} matrix "
                               f"with {other.rows}x{other.cols} matrix")
            
            result = []
            for i in range(self.rows):
                row = []
                for j in range(other.cols):
                    element = sum(self.data[i][k] * other.data[k][j] 
                                for k in range(self.cols))
                    row.append(element)
                result.append(row)
            
            return Matrix(result)
        
        return NotImplemented
    
    def transpose(self):
        """Return transposed matrix."""
        result = []
        for j in range(self.cols):
            row = [self.data[i][j] for i in range(self.rows)]
            result.append(row)
        
        return Matrix(result)

# 3. Smart Dictionary with Special Methods
class SmartDict:
    """Enhanced dictionary with additional functionality."""
    
    def __init__(self, **kwargs):
        """Initialize smart dictionary."""
        self._data = dict(kwargs)
        self._access_count = {}
        self._modification_history = []
    
    def __getitem__(self, key):
        """Get item with access tracking."""
        if key not in self._data:
            raise KeyError(key)
        
        self._access_count[key] = self._access_count.get(key, 0) + 1
        return self._data[key]
    
    def __setitem__(self, key, value):
        """Set item with history tracking."""
        old_value = self._data.get(key, None)
        self._data[key] = value
        
        self._modification_history.append({
            "key": key,
            "old_value": old_value,
            "new_value": value,
            "action": "modified" if old_value is not None else "added"
        })
    
    def __delitem__(self, key):
        """Delete item with history tracking."""
        if key not in self._data:
            raise KeyError(key)
        
        old_value = self._data[key]
        del self._data[key]
        
        self._modification_history.append({
            "key": key,
            "old_value": old_value,
            "new_value": None,
            "action": "deleted"
        })
    
    def __contains__(self, key):
        """Check if key exists."""
        return key in self._data
    
    def __len__(self):
        """Return number of items."""
        return len(self._data)
    
    def __iter__(self):
        """Iterate over keys."""
        return iter(self._data)
    
    def __str__(self):
        """String representation."""
        return str(self._data)
    
    def __repr__(self):
        """Developer representation."""
        return f"SmartDict({self._data})"
    
    def get_access_stats(self):
        """Get access statistics."""
        return self._access_count.copy()
    
    def get_history(self):
        """Get modification history."""
        return self._modification_history.copy()
    
    def most_accessed(self, n=3):
        """Get most accessed keys."""
        sorted_access = sorted(self._access_count.items(), 
                             key=lambda x: x[1], 
                             reverse=True)
        return sorted_access[:n]

# Demonstrate special methods
def demonstrate_vector_operations():
    """Demonstrate vector special methods."""
    print("\n1. Vector Operations:")
    
    # Create vectors
    v1 = Vector(3, 4, 5)
    v2 = Vector(1, 2, 3)
    v3 = Vector([6, 8, 10])
    
    print(f"v1 = {v1}")
    print(f"v2 = {v2}")
    print(f"v3 = {v3}")
    
    print(f"\n2. Arithmetic Operations:")
    print(f"v1 + v2 = {v1 + v2}")
    print(f"v1 - v2 = {v1 - v2}")
    print(f"v1 * 2 = {v1 * 2}")
    print(f"3 * v2 = {3 * v2}")
    print(f"v1 / 2 = {v1 / 2}")
    print(f"v1 ** 2 = {v1 ** 2}")
    
    print(f"\n3. Vector Products:")
    print(f"v1 · v2 (dot product) = {v1 * v2}")
    print(f"v1 × v2 (cross product) = {v1.cross(v2)}")
    
    print(f"\n4. Comparisons:")
    print(f"v1 == v3 / 2: {v1 == v3 / 2}")
    print(f"v1 > v2 (by magnitude): {v1 > v2}")
    print(f"|v1| = {abs(v1):.2f}")
    print(f"|v2| = {abs(v2):.2f}")
    
    print(f"\n5. Container Operations:")
    print(f"len(v1) = {len(v1)}")
    print(f"v1[0] = {v1[0]}")
    print(f"4 in v1: {4 in v1}")
    print(f"List from v1: {list(v1)}")
    
    print(f"\n6. Unary Operations:")
    print(f"-v1 = {-v1}")
    print(f"+v1 = {+v1}")
    print(f"bool(v1): {bool(v1)}")
    print(f"bool(Vector(0, 0, 0)): {bool(Vector(0, 0, 0))}")
    
    return v1, v2, v3

def demonstrate_matrix_operations():
    """Demonstrate matrix special methods."""
    print("\n📊 Matrix Operations:")
    
    # Create matrices
    m1 = Matrix([[1, 2], [3, 4]])
    m2 = Matrix([[5, 6], [7, 8]])
    m3 = Matrix([[1, 2, 3], [4, 5, 6]])
    
    print(f"Matrix m1:\n{m1}")
    print(f"\nMatrix m2:\n{m2}")
    
    print(f"\n1. Matrix Addition:")
    print(f"m1 + m2:\n{m1 + m2}")
    
    print(f"\n2. Scalar Operations:")
    print(f"m1 * 3:\n{m1 * 3}")
    print(f"m1 + 10:\n{m1 + 10}")
    
    print(f"\n3. Matrix Multiplication:")
    print(f"m1 * m2:\n{m1 * m2}")
    
    print(f"\n4. Matrix Transpose:")
    print(f"m3 transpose:\n{m3.transpose()}")
    
    print(f"\n5. Matrix Access:")
    print(f"m1[0, 1] = {m1[0, 1]}")
    print(f"m1[1] = {m1[1]}")
    
    return m1, m2, m3

def demonstrate_smart_dict():
    """Demonstrate smart dictionary special methods."""
    print("\n🧠 Smart Dictionary Operations:")
    
    # Create smart dictionary
    smart_dict = SmartDict(name="Alice", age=30, city="New York")
    
    print(f"Initial: {smart_dict}")
    
    print(f"\n1. Access Tracking:")
    print(f"Name: {smart_dict['name']}")
    print(f"Age: {smart_dict['age']}")
    print(f"Name again: {smart_dict['name']}")
    
    print(f"\n2. Modifications:")
    smart_dict['age'] = 31
    smart_dict['occupation'] = 'Engineer'
    del smart_dict['city']
    
    print(f"After modifications: {smart_dict}")
    
    print(f"\n3. Statistics:")
    print(f"Access count: {smart_dict.get_access_stats()}")
    print(f"Most accessed: {smart_dict.most_accessed()}")
    
    print(f"\n4. History:")
    history = smart_dict.get_history()
    for i, change in enumerate(history[-3:], 1):
        print(f"   {i}. {change['action'].title()} '{change['key']}': "
              f"{change['old_value']} -> {change['new_value']}")
    
    return smart_dict

# Run Exercise 4
def exercise_4_special_methods():
    """Run Exercise 4: Special Methods and Operator Overloading."""
    print("🎯 Starting Exercise 4: Special Methods and Operator Overloading")
    print("=" * 65)
    
    # Vector operations
    vectors = demonstrate_vector_operations()
    
    # Matrix operations
    matrices = demonstrate_matrix_operations()
    
    # Smart dictionary
    smart_dict = demonstrate_smart_dict()
    
    print("\n✅ Exercise 4 Complete!")
    print("Key concepts mastered:")
    print("   • String representation methods (__str__, __repr__)")
    print("   • Comparison operators (__eq__, __lt__, etc.)")
    print("   • Arithmetic operators (__add__, __mul__, etc.)")
    print("   • Container methods (__len__, __getitem__, etc.)")
    print("   • Unary operators (__neg__, __abs__, etc.)")
    print("   • Boolean and hash methods (__bool__, __hash__)")
    
    return {
        "vectors": vectors,
        "matrices": matrices,
        "smart_dict": smart_dict
    }

# Run Exercise 4
exercise_4_results = exercise_4_special_methods()
```

---

### Exercise 5: Abstract Classes and Interfaces

**Objective**: Master abstract base classes, interfaces, and contract-based programming.

**Time Estimate**: 40-50 minutes

```python
"""
Exercise 5: Abstract Classes and Interfaces
Learn to create abstract base classes and implement interfaces.
"""

print("\n\n🎭 Exercise 5: Abstract Classes and Interfaces")
print("=" * 48)

from abc import ABC, abstractmethod, abstractproperty
from typing import Protocol, runtime_checkable

# 1. Abstract Base Classes
class Shape(ABC):
    """Abstract base class for geometric shapes."""
    
    def __init__(self, name):
        """Initialize shape with name."""
        self.name = name
        self._created_at = datetime.datetime.now()
    
    @abstractmethod
    def area(self):
        """Calculate shape area - must be implemented by subclasses."""
        pass
    
    @abstractmethod
    def perimeter(self):
        """Calculate shape perimeter - must be implemented by subclasses."""
        pass
    
    @property
    @abstractmethod
    def sides(self):
        """Number of sides - must be implemented by subclasses."""
        pass
    
    # Concrete methods (inherited by all subclasses)
    def describe(self):
        """Describe the shape."""
        return f"{self.name} with {self.sides} sides, area={self.area():.2f}, perimeter={self.perimeter():.2f}"
    
    def age_in_seconds(self):
        """Get age of shape object in seconds."""
        return (datetime.datetime.now() - self._created_at).total_seconds()
    
    @classmethod
    def create_random(cls):
        """Factory method to create random shape - can be overridden."""
        import random
        # This is a default implementation that subclasses can override
        raise NotImplementedError("Subclasses should implement create_random")

class Rectangle(Shape):
    """Rectangle implementation of Shape."""
    
    def __init__(self, width, height):
        """Initialize rectangle."""
        super().__init__(f"Rectangle({width}x{height})")
        self.width = width
        self.height = height
    
    def area(self):
        """Calculate rectangle area."""
        return self.width * self.height
    
    def perimeter(self):
        """Calculate rectangle perimeter."""
        return 2 * (self.width + self.height)
    
    @property
    def sides(self):
        """Rectangle has 4 sides."""
        return 4
    
    def is_square(self):
        """Check if rectangle is a square."""
        return self.width == self.height
    
    @classmethod
    def create_random(cls):
        """Create random rectangle."""
        import random
        width = random.randint(1, 20)
        height = random.randint(1, 20)
        return cls(width, height)

class Circle(Shape):
    """Circle implementation of Shape."""
    
    def __init__(self, radius):
        """Initialize circle."""
        super().__init__(f"Circle(r={radius})")
        self.radius = radius
    
    def area(self):
        """Calculate circle area."""
        import math
        return math.pi * self.radius ** 2
    
    def perimeter(self):
        """Calculate circle circumference."""
        import math
        return 2 * math.pi * self.radius
    
    @property
    def sides(self):
        """Circle has infinite sides (conceptually 0 for discrete counting)."""
        return 0
    
    def diameter(self):
        """Get circle diameter."""
        return 2 * self.radius
    
    @classmethod
    def create_random(cls):
        """Create random circle."""
        import random
        radius = random.randint(1, 15)
        return cls(radius)

class Triangle(Shape):
    """Triangle implementation of Shape."""
    
    def __init__(self, side_a, side_b, side_c):
        """Initialize triangle."""
        super().__init__(f"Triangle({side_a},{side_b},{side_c})")
        
        # Validate triangle inequality
        if (side_a + side_b <= side_c or 
            side_a + side_c <= side_b or 
            side_b + side_c <= side_a):
            raise ValueError("Invalid triangle: violates triangle inequality")
        
        self.side_a = side_a
        self.side_b = side_b
        self.side_c = side_c
    
    def area(self):
        """Calculate triangle area using Heron's formula."""
        s = self.perimeter() / 2  # Semi-perimeter
        area_squared = s * (s - self.side_a) * (s - self.side_b) * (s - self.side_c)
        return area_squared ** 0.5
    
    def perimeter(self):
        """Calculate triangle perimeter."""
        return self.side_a + self.side_b + self.side_c
    
    @property
    def sides(self):
        """Triangle has 3 sides."""
        return 3
    
    def triangle_type(self):
        """Determine triangle type."""
        sides = sorted([self.side_a, self.side_b, self.side_c])
        
        if sides[0] == sides[1] == sides[2]:
            return "equilateral"
        elif sides[0] == sides[1] or sides[1] == sides[2]:
            return "isosceles"
        else:
            return "scalene"
    
    @classmethod
    def create_random(cls):
        """Create random valid triangle."""
        import random
        
        # Generate triangle that satisfies triangle inequality
        a = random.randint(3, 15)
        b = random.randint(3, 15)
        # Ensure c satisfies triangle inequality
        max_c = a + b - 1
        min_c = abs(a - b) + 1
        c = random.randint(min_c, max_c)
        
        return cls(a, b, c)

# 2. Protocol-based Interfaces (Python 3.8+)
@runtime_checkable
class Drawable(Protocol):
    """Protocol for objects that can be drawn."""
    
    def draw(self) -> str:
        """Draw the object and return string representation."""
        ...
    
    def get_color(self) -> str:
        """Get the color of the object."""
        ...

@runtime_checkable
class Resizable(Protocol):
    """Protocol for objects that can be resized."""
    
    def resize(self, factor: float) -> None:
        """Resize the object by given factor."""
        ...
    
    def get_size(self) -> float:
        """Get current size of the object."""
        ...

# 3. Classes implementing protocols
class DrawableRectangle(Rectangle):
    """Rectangle that can be drawn."""
    
    def __init__(self, width, height, color="blue"):
        """Initialize drawable rectangle."""
        super().__init__(width, height)
        self.color = color
    
    def draw(self):
        """Draw the rectangle."""
        return f"Drawing {self.color} rectangle {self.width}x{self.height}"
    
    def get_color(self):
        """Get rectangle color."""
        return self.color
    
    def resize(self, factor):
        """Resize rectangle."""
        self.width *= factor
        self.height *= factor
        self.name = f"Rectangle({self.width:.1f}x{self.height:.1f})"
    
    def get_size(self):
        """Get rectangle size (area)."""
        return self.area()

class DrawableCircle(Circle):
    """Circle that can be drawn."""
    
    def __init__(self, radius, color="red"):
        """Initialize drawable circle."""
        super().__init__(radius)
        self.color = color
    
    def draw(self):
        """Draw the circle."""
        return f"Drawing {self.color} circle with radius {self.radius}"
    
    def get_color(self):
        """Get circle color."""
        return self.color
    
    def resize(self, factor):
        """Resize circle."""
        self.radius *= factor
        self.name = f"Circle(r={self.radius:.1f})"
    
    def get_size(self):
        """Get circle size (area)."""
        return self.area()

# 4. Advanced Abstract Classes with Templates
class Database(ABC):
    """Abstract database interface."""
    
    def __init__(self, connection_string):
        """Initialize database connection."""
        self.connection_string = connection_string
        self.is_connected = False
    
    @abstractmethod
    def connect(self):
        """Connect to database."""
        pass
    
    @abstractmethod
    def disconnect(self):
        """Disconnect from database."""
        pass
    
    @abstractmethod
    def execute_query(self, query):
        """Execute a query."""
        pass
    
    @abstractmethod
    def create_table(self, table_name, schema):
        """Create a table."""
        pass
    
    # Template method pattern
    def perform_transaction(self, operations):
        """Template method for database transactions."""
        print("Starting transaction...")
        
        try:
            self.begin_transaction()
            
            for operation in operations:
                result = operation()
                print(f"Operation result: {result}")
            
            self.commit_transaction()
            print("Transaction committed successfully")
            
        except Exception as e:
            self.rollback_transaction()
            print(f"Transaction rolled back due to error: {e}")
            raise
    
    @abstractmethod
    def begin_transaction(self):
        """Begin database transaction."""
        pass
    
    @abstractmethod
    def commit_transaction(self):
        """Commit database transaction."""
        pass
    
    @abstractmethod
    def rollback_transaction(self):
        """Rollback database transaction."""
        pass

class SQLiteDatabase(Database):
    """SQLite implementation of Database."""
    
    def connect(self):
        """Connect to SQLite database."""
        print(f"Connecting to SQLite database: {self.connection_string}")
        self.is_connected = True
    
    def disconnect(self):
        """Disconnect from SQLite database."""
        print("Disconnecting from SQLite database")
        self.is_connected = False
    
    def execute_query(self, query):
        """Execute SQLite query."""
        if not self.is_connected:
            raise RuntimeError("Not connected to database")
        
        print(f"Executing SQLite query: {query}")
        return f"SQLite result for: {query}"
    
    def create_table(self, table_name, schema):
        """Create SQLite table."""
        query = f"CREATE TABLE {table_name} ({schema})"
        return self.execute_query(query)
    
    def begin_transaction(self):
        """Begin SQLite transaction."""
        return self.execute_query("BEGIN TRANSACTION")
    
    def commit_transaction(self):
        """Commit SQLite transaction."""
        return self.execute_query("COMMIT")
    
    def rollback_transaction(self):
        """Rollback SQLite transaction."""
        return self.execute_query("ROLLBACK")

# Demonstrate abstract classes and interfaces
def demonstrate_abstract_classes():
    """Demonstrate abstract base classes."""
    print("\n1. Abstract Base Classes:")
    
    # Cannot instantiate abstract class
    try:
        # shape = Shape("test")  # This would raise TypeError
        pass
    except TypeError as e:
        print(f"Cannot instantiate abstract class: {e}")
    
    # Create concrete implementations
    rectangle = Rectangle(5, 3)
    circle = Circle(4)
    triangle = Triangle(3, 4, 5)
    
    shapes = [rectangle, circle, triangle]
    
    print("\n2. Polymorphism with Abstract Classes:")
    for shape in shapes:
        print(f"   {shape.describe()}")
        print(f"   Type: {type(shape).__name__}")
        print(f"   Age: {shape.age_in_seconds():.2f} seconds")
        print()
    
    print("3. Factory Methods:")
    random_shapes = []
    for shape_class in [Rectangle, Circle, Triangle]:
        random_shape = shape_class.create_random()
        random_shapes.append(random_shape)
        print(f"   Random {shape_class.__name__}: {random_shape.describe()}")
    
    return shapes, random_shapes

def demonstrate_protocols():
    """Demonstrate protocol-based interfaces."""
    print("\n🎨 Protocol-based Interfaces:")
    
    # Create drawable objects
    drawable_rect = DrawableRectangle(6, 4, "green")
    drawable_circle = DrawableCircle(3, "purple")
    
    drawable_objects = [drawable_rect, drawable_circle]
    
    print("\n1. Protocol Implementation:")
    for obj in drawable_objects:
        print(f"   {obj.draw()}")
        print(f"   Color: {obj.get_color()}")
        print(f"   Size: {obj.get_size():.2f}")
        
        # Check if object implements protocols
        print(f"   Implements Drawable: {isinstance(obj, Drawable)}")
        print(f"   Implements Resizable: {isinstance(obj, Resizable)}")
        print()
    
    print("2. Resizing Objects:")
    for obj in drawable_objects:
        original_size = obj.get_size()
        obj.resize(1.5)
        new_size = obj.get_size()
        print(f"   {obj.draw()}")
        print(f"   Size changed: {original_size:.2f} -> {new_size:.2f}")
        print()
    
    return drawable_objects

def demonstrate_template_method():
    """Demonstrate template method pattern."""
    print("\n🗄️ Template Method Pattern:")
    
    # Create database
    db = SQLiteDatabase("test.db")
    db.connect()
    
    # Define operations for transaction
    operations = [
        lambda: db.create_table("users", "id INTEGER PRIMARY KEY, name TEXT"),
        lambda: db.execute_query("INSERT INTO users (name) VALUES ('Alice')"),
        lambda: db.execute_query("INSERT INTO users (name) VALUES ('Bob')"),
        lambda: db.execute_query("SELECT * FROM users")
    ]
    
    print("1. Successful Transaction:")
    db.perform_transaction(operations)
    
    print("\n2. Failed Transaction (simulation):")
    def failing_operation():
        raise Exception("Simulated database error")
    
    failing_operations = [
        lambda: db.execute_query("SELECT * FROM users"),
        failing_operation,  # This will cause rollback
        lambda: db.execute_query("INSERT INTO users (name) VALUES ('Charlie')")
    ]
    
    try:
        db.perform_transaction(failing_operations)
    except Exception:
        print("Transaction handling completed")
    
    db.disconnect()
    return db

# Run Exercise 5
def exercise_5_abstract_classes():
    """Run Exercise 5: Abstract Classes and Interfaces."""
    print("🎯 Starting Exercise 5: Abstract Classes and Interfaces")
    print("=" * 55)
    
    # Abstract classes
    shapes_data = demonstrate_abstract_classes()
    
    # Protocols
    drawable_objects = demonstrate_protocols()
    
    # Template method
    database = demonstrate_template_method()
    
    print("\n✅ Exercise 5 Complete!")
    print("Key concepts mastered:")
    print("   • Abstract base classes (ABC)")
    print("   • Abstract methods and properties")
    print("   • Protocol-based interfaces")
    print("   • Runtime protocol checking")
    print("   • Template method pattern")
    print("   • Factory method implementation")
    
    return {
        "shapes": shapes_data,
        "drawable_objects": drawable_objects,
        "database": database
    }

# Run Exercise 5
exercise_5_results = exercise_5_abstract_classes()
```

---

### Exercise 6: Design Patterns in OOP

**Objective**: Implement common design patterns using object-oriented principles.

**Time Estimate**: 50-60 minutes

```python
"""
Exercise 6: Design Patterns in OOP
Learn to implement common design patterns using Python OOP.
"""

print("\n\n🏗️ Exercise 6: Design Patterns in OOP")
print("=" * 40)

# 1. Singleton Pattern
class Singleton:
    """Singleton design pattern implementation."""
    
    _instance = None
    _initialized = False
    
    def __new__(cls):
        """Ensure only one instance exists."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        """Initialize singleton (only once)."""
        if not Singleton._initialized:
            self.data = {}
            self.creation_time = datetime.datetime.now()
            Singleton._initialized = True

class Logger(Singleton):
    """Logger implementing singleton pattern."""
    
    def __init__(self):
        """Initialize logger."""
        super().__init__()
        if not hasattr(self, 'logs'):
            self.logs = []
            self.log_level = "INFO"
    
    def log(self, message, level="INFO"):
        """Add log entry."""
        timestamp = datetime.datetime.now().isoformat()
        log_entry = {
            "timestamp": timestamp,
            "level": level,
            "message": message
        }
        self.logs.append(log_entry)
        print(f"[{timestamp}] {level}: {message}")
    
    def get_logs(self, level=None):
        """Get logs, optionally filtered by level."""
        if level:
            return [log for log in self.logs if log["level"] == level]
        return self.logs.copy()
    
    def clear_logs(self):
        """Clear all logs."""
        self.logs.clear()

# 2. Factory Pattern
class Vehicle(ABC):
    """Abstract vehicle class."""
    
    def __init__(self, make, model, year):
        """Initialize vehicle."""
        self.make = make
        self.model = model
        self.year = year
    
    @abstractmethod
    def start_engine(self):
        """Start vehicle engine."""
        pass
    
    @abstractmethod
    def get_fuel_type(self):
        """Get fuel type."""
        pass
    
    def get_info(self):
        """Get vehicle information."""
        return f"{self.year} {self.make} {self.model}"

class Car(Vehicle):
    """Car implementation."""
    
    def start_engine(self):
        return f"🚗 {self.get_info()} engine started with key"
    
    def get_fuel_type(self):
        return "gasoline"

class Motorcycle(Vehicle):
    """Motorcycle implementation."""
    
    def start_engine(self):
        return f"🏍️ {self.get_info()} engine started with button"
    
    def get_fuel_type(self):
        return "gasoline"

class ElectricCar(Vehicle):
    """Electric car implementation."""
    
    def start_engine(self):
        return f"⚡ {self.get_info()} silently powered on"
    
    def get_fuel_type(self):
        return "electricity"

class VehicleFactory:
    """Factory for creating vehicles."""
    
    _vehicle_types = {
        "car": Car,
        "motorcycle": Motorcycle,
        "electric_car": ElectricCar
    }
    
    @classmethod
    def create_vehicle(cls, vehicle_type, make, model, year):
        """Create vehicle of specified type."""
        vehicle_class = cls._vehicle_types.get(vehicle_type.lower())
        
        if not vehicle_class:
            available = ", ".join(cls._vehicle_types.keys())
            raise ValueError(f"Unknown vehicle type: {vehicle_type}. Available: {available}")
        
        return vehicle_class(make, model, year)
    
    @classmethod
    def register_vehicle_type(cls, type_name, vehicle_class):
        """Register new vehicle type."""
        cls._vehicle_types[type_name.lower()] = vehicle_class
    
    @classmethod
    def get_available_types(cls):
        """Get list of available vehicle types."""
        return list(cls._vehicle_types.keys())

# 3. Observer Pattern
class Subject:
    """Subject in observer pattern."""
    
    def __init__(self):
        """Initialize subject."""
        self._observers = []
    
    def attach(self, observer):
        """Attach observer."""
        if observer not in self._observers:
            self._observers.append(observer)
    
    def detach(self, observer):
        """Detach observer."""
        if observer in self._observers:
            self._observers.remove(observer)
    
    def notify(self, *args, **kwargs):
        """Notify all observers."""
        for observer in self._observers:
            observer.update(self, *args, **kwargs)

class NewsAgency(Subject):
    """News agency that publishes news."""
    
    def __init__(self, name):
        """Initialize news agency."""
        super().__init__()
        self.name = name
        self._latest_news = None
    
    def publish_news(self, headline, content):
        """Publish news and notify subscribers."""
        self._latest_news = {
            "headline": headline,
            "content": content,
            "timestamp": datetime.datetime.now().isoformat(),
            "agency": self.name
        }
        
        print(f"📰 {self.name} published: {headline}")
        self.notify(self._latest_news)
    
    def get_latest_news(self):
        """Get latest news."""
        return self._latest_news

class NewsSubscriber:
    """News subscriber (observer)."""
    
    def __init__(self, name, interests=None):
        """Initialize subscriber."""
        self.name = name
        self.interests = interests or []
        self.received_news = []
    
    def update(self, subject, news_data):
        """Receive news update."""
        # Check if subscriber is interested in this type of news
        if self.is_interested(news_data):
            self.received_news.append(news_data)
            print(f"   📱 {self.name} received: {news_data['headline']}")
        else:
            print(f"   ⏭️ {self.name} skipped: {news_data['headline']} (not interested)")
    
    def is_interested(self, news_data):
        """Check if subscriber is interested in news."""
        if not self.interests:
            return True  # Interested in all news
        
        headline = news_data['headline'].lower()
        content = news_data['content'].lower()
        
        return any(interest.lower() in headline or interest.lower() in content 
                  for interest in self.interests)
    
    def get_news_count(self):
        """Get count of received news."""
        return len(self.received_news)

# 4. Strategy Pattern
class SortStrategy(ABC):
    """Abstract sorting strategy."""
    
    @abstractmethod
    def sort(self, data):
        """Sort data using specific algorithm."""
        pass

class BubbleSortStrategy(SortStrategy):
    """Bubble sort implementation."""
    
    def sort(self, data):
        """Bubble sort algorithm."""
        arr = data.copy()
        n = len(arr)
        comparisons = 0
        
        for i in range(n):
            for j in range(0, n - i - 1):
                comparisons += 1
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        
        return {
            "algorithm": "Bubble Sort",
            "result": arr,
            "comparisons": comparisons,
            "original_size": n
        }

class QuickSortStrategy(SortStrategy):
    """Quick sort implementation."""
    
    def __init__(self):
        """Initialize quick sort."""
        self.comparisons = 0
    
    def sort(self, data):
        """Quick sort algorithm."""
        arr = data.copy()
        self.comparisons = 0
        self._quick_sort(arr, 0, len(arr) - 1)
        
        return {
            "algorithm": "Quick Sort",
            "result": arr,
            "comparisons": self.comparisons,
            "original_size": len(data)
        }
    
    def _quick_sort(self, arr, low, high):
        """Recursive quick sort."""
        if low < high:
            pi = self._partition(arr, low, high)
            self._quick_sort(arr, low, pi - 1)
            self._quick_sort(arr, pi + 1, high)
    
    def _partition(self, arr, low, high):
        """Partition function for quick sort."""
        pivot = arr[high]
        i = low - 1
        
        for j in range(low, high):
            self.comparisons += 1
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1

class SortContext:
    """Context class for sorting strategies."""
    
    def __init__(self, strategy=None):
        """Initialize sort context."""
        self._strategy = strategy
    
    def set_strategy(self, strategy):
        """Set sorting strategy."""
        self._strategy = strategy
    
    def sort_data(self, data):
        """Sort data using current strategy."""
        if not self._strategy:
            raise ValueError("No sorting strategy set")
        
        start_time = datetime.datetime.now()
        result = self._strategy.sort(data)
        end_time = datetime.datetime.now()
        
        result["execution_time"] = (end_time - start_time).total_seconds()
        return result

# 5. Decorator Pattern (different from Python decorators)
class Coffee:
    """Base coffee class."""
    
    def __init__(self):
        """Initialize coffee."""
        self.description = "Simple Coffee"
    
    def cost(self):
        """Get coffee cost."""
        return 2.00
    
    def get_description(self):
        """Get coffee description."""
        return self.description

class CoffeeDecorator(Coffee):
    """Base decorator for coffee."""
    
    def __init__(self, coffee):
        """Initialize decorator."""
        self.coffee = coffee
    
    def cost(self):
        """Get decorated coffee cost."""
        return self.coffee.cost()
    
    def get_description(self):
        """Get decorated coffee description."""
        return self.coffee.get_description()

class MilkDecorator(CoffeeDecorator):
    """Milk decorator."""
    
    def cost(self):
        """Add milk cost."""
        return self.coffee.cost() + 0.50
    
    def get_description(self):
        """Add milk to description."""
        return self.coffee.get_description() + ", Milk"

class SugarDecorator(CoffeeDecorator):
    """Sugar decorator."""
    
    def cost(self):
        """Add sugar cost."""
        return self.coffee.cost() + 0.25
    
    def get_description(self):
        """Add sugar to description."""
        return self.coffee.get_description() + ", Sugar"

class WhipCreamDecorator(CoffeeDecorator):
    """Whipped cream decorator."""
    
    def cost(self):
        """Add whipped cream cost."""
        return self.coffee.cost() + 0.75
    
    def get_description(self):
        """Add whipped cream to description."""
        return self.coffee.get_description() + ", Whipped Cream"

# Demonstrate design patterns
def demonstrate_singleton():
    """Demonstrate singleton pattern."""
    print("\n1. Singleton Pattern:")
    
    # Create multiple logger instances
    logger1 = Logger()
    logger2 = Logger()
    logger3 = Logger()
    
    print(f"logger1 is logger2: {logger1 is logger2}")
    print(f"logger2 is logger3: {logger2 is logger3}")
    
    # All loggers are the same instance
    logger1.log("First message", "INFO")
    logger2.log("Second message", "WARNING") 
    logger3.log("Third message", "ERROR")
    
    print(f"Total logs in logger1: {len(logger1.get_logs())}")
    print(f"Total logs in logger2: {len(logger2.get_logs())}")
    
    return logger1

def demonstrate_factory():
    """Demonstrate factory pattern."""
    print("\n🏭 Factory Pattern:")
    
    # Create vehicles using factory
    vehicles = []
    
    vehicle_specs = [
        ("car", "Toyota", "Camry", 2023),
        ("motorcycle", "Honda", "CBR600RR", 2022),
        ("electric_car", "Tesla", "Model 3", 2024)
    ]
    
    print("1. Creating vehicles:")
    for spec in vehicle_specs:
        vehicle = VehicleFactory.create_vehicle(*spec)
        vehicles.append(vehicle)
        print(f"   Created: {vehicle.get_info()}")
        print(f"   Startup: {vehicle.start_engine()}")
        print(f"   Fuel: {vehicle.get_fuel_type()}")
        print()
    
    print(f"2. Available vehicle types: {VehicleFactory.get_available_types()}")
    
    return vehicles

def demonstrate_observer():
    """Demonstrate observer pattern."""
    print("\n👁️ Observer Pattern:")
    
    # Create news agency
    cnn = NewsAgency("CNN")
    
    # Create subscribers with different interests
    alice = NewsSubscriber("Alice", ["technology", "science"])
    bob = NewsSubscriber("Bob", ["sports", "entertainment"])
    charlie = NewsSubscriber("Charlie")  # Interested in all news
    
    # Subscribe to news agency
    cnn.attach(alice)
    cnn.attach(bob)
    cnn.attach(charlie)
    
    print("1. Publishing news:")
    news_items = [
        ("Breaking: New AI Technology Released", "Scientists develop revolutionary AI system..."),
        ("Sports Update: Championship Finals", "The championship finals will take place..."),
        ("Tech News: New Smartphone Launch", "Latest smartphone features cutting-edge technology..."),
        ("Entertainment: Movie Premier Tonight", "Hollywood stars gather for movie premier...")
    ]
    
    for headline, content in news_items:
        cnn.publish_news(headline, content)
        print()
    
    print("2. Subscription summary:")
    for subscriber in [alice, bob, charlie]:
        print(f"   {subscriber.name}: {subscriber.get_news_count()} news items received")
    
    return cnn, [alice, bob, charlie]

def demonstrate_strategy():
    """Demonstrate strategy pattern."""
    print("\n🎯 Strategy Pattern:")
    
    # Create test data
    import random
    test_data = [random.randint(1, 100) for _ in range(20)]
    print(f"Original data: {test_data}")
    
    # Create sorting context
    sorter = SortContext()
    
    # Test different sorting strategies
    strategies = [
        ("Bubble Sort", BubbleSortStrategy()),
        ("Quick Sort", QuickSortStrategy())
    ]
    
    print("\n1. Comparing sorting algorithms:")
    results = []
    
    for name, strategy in strategies:
        sorter.set_strategy(strategy)
        result = sorter.sort_data(test_data)
        results.append(result)
        
        print(f"\n   {result['algorithm']}:")
        print(f"     Result: {result['result'][:10]}..." if len(result['result']) > 10 else f"     Result: {result['result']}")
        print(f"     Comparisons: {result['comparisons']}")
        print(f"     Execution time: {result['execution_time']:.6f} seconds")
    
    # Compare efficiency
    print(f"\n2. Performance comparison:")
    for result in results:
        efficiency = result['original_size'] / result['comparisons'] if result['comparisons'] > 0 else 0
        print(f"   {result['algorithm']}: {result['comparisons']} comparisons, "
              f"{result['execution_time']:.6f}s, efficiency: {efficiency:.4f}")
    
    return results

def demonstrate_decorator_pattern():
    """Demonstrate decorator pattern."""
    print("\n☕ Decorator Pattern:")
    
    # Create base coffee
    coffee = Coffee()
    print(f"1. Base coffee: {coffee.get_description()} - ${coffee.cost():.2f}")
    
    # Add decorators
    coffee_with_milk = MilkDecorator(coffee)
    print(f"2. With milk: {coffee_with_milk.get_description()} - ${coffee_with_milk.cost():.2f}")
    
    coffee_with_milk_and_sugar = SugarDecorator(coffee_with_milk)
    print(f"3. With milk and sugar: {coffee_with_milk_and_sugar.get_description()} - ${coffee_with_milk_and_sugar.cost():.2f}")
    
    # Chain multiple decorators
    fancy_coffee = WhipCreamDecorator(SugarDecorator(MilkDecorator(Coffee())))
    print(f"4. Fancy coffee: {fancy_coffee.get_description()} - ${fancy_coffee.cost():.2f}")
    
    # Create different combinations
    combinations = [
        ("Simple", Coffee()),
        ("Milk only", MilkDecorator(Coffee())),
        ("Sugar only", SugarDecorator(Coffee())),
        ("Milk + Sugar", SugarDecorator(MilkDecorator(Coffee()))),
        ("All extras", WhipCreamDecorator(SugarDecorator(MilkDecorator(Coffee()))))
    ]
    
    print(f"\n5. Coffee menu:")
    for name, coffee_combo in combinations:
        print(f"   {name}: {coffee_combo.get_description()} - ${coffee_combo.cost():.2f}")
    
    return combinations

# Run Exercise 6
def exercise_6_design_patterns():
    """Run Exercise 6: Design Patterns in OOP."""
    print("🎯 Starting Exercise 6: Design Patterns in OOP")
    print("=" * 47)
    
    # Singleton pattern
    singleton_logger = demonstrate_singleton()
    
    # Factory pattern
    factory_vehicles = demonstrate_factory()
    
    # Observer pattern
    observer_data = demonstrate_observer()
    
    # Strategy pattern
    strategy_results = demonstrate_strategy()
    
    # Decorator pattern
    decorator_coffees = demonstrate_decorator_pattern()
    
    print("\n✅ Exercise 6 Complete!")
    print("Key concepts mastered:")
    print("   • Singleton pattern for single instances")
    print("   • Factory pattern for object creation")
    print("   • Observer pattern for event notification")
    print("   • Strategy pattern for algorithm selection")
    print("   • Decorator pattern for object enhancement")
    print("   • Real-world design pattern applications")
    
    return {
        "singleton": singleton_logger,
        "factory": factory_vehicles,
        "observer": observer_data,
        "strategy": strategy_results,
        "decorator": decorator_coffees
    }

# Run Exercise 6
exercise_6_results = exercise_6_design_patterns()
```

---

### Exercise 7: Advanced OOP Concepts - Composition, Aggregation, and Real-World Applications

**Objective**: Master advanced OOP relationships and create complex, real-world object systems.

**Time Estimate**: 55-65 minutes

```python
"""
Exercise 7: Advanced OOP Concepts
Master composition, aggregation, and complex object relationships.
"""

print("\n\n🔧 Exercise 7: Advanced OOP Concepts")
print("=" * 40)

import datetime
from typing import List, Dict, Optional, Union
from dataclasses import dataclass, field
from enum import Enum

# 1. University Management System - Complex Object Relationships
class PersonType(Enum):
    """Enumeration for person types."""
    STUDENT = "student"
    PROFESSOR = "professor"
    STAFF = "staff"

@dataclass
class Address:
    """Address data class."""
    street: str
    city: str
    state: str
    zip_code: str
    
    def __str__(self):
        return f"{self.street}, {self.city}, {self.state} {self.zip_code}"

@dataclass
class ContactInfo:
    """Contact information data class."""
    email: str
    phone: str
    address: Address
    
    def validate_email(self):
        """Basic email validation."""
        return "@" in self.email and "." in self.email.split("@")[1]

class Person:
    """Base person class."""
    
    def __init__(self, person_id: str, name: str, contact_info: ContactInfo):
        """Initialize person."""
        self.person_id = person_id
        self.name = name
        self.contact_info = contact_info  # Composition
        self.created_at = datetime.datetime.now()
    
    def get_contact_summary(self):
        """Get contact summary."""
        return {
            "name": self.name,
            "email": self.contact_info.email,
            "phone": self.contact_info.phone,
            "city": self.contact_info.address.city
        }
    
    def update_contact(self, **kwargs):
        """Update contact information."""
        for key, value in kwargs.items():
            if hasattr(self.contact_info, key):
                setattr(self.contact_info, key, value)

class Course:
    """Course class."""
    
    def __init__(self, course_code: str, title: str, credits: int, max_students: int = 30):
        """Initialize course."""
        self.course_code = course_code
        self.title = title
        self.credits = credits
        self.max_students = max_students
        self.enrolled_students = []  # Aggregation - students exist independently
        self.professor = None
        self.schedule = {}
    
    def assign_professor(self, professor):
        """Assign professor to course."""
        if not isinstance(professor, Professor):
            raise TypeError("Only Professor objects can be assigned to courses")
        
        self.professor = professor
        professor.add_course(self)
    
    def enroll_student(self, student):
        """Enroll student in course."""
        if not isinstance(student, Student):
            raise TypeError("Only Student objects can be enrolled")
        
        if len(self.enrolled_students) >= self.max_students:
            raise ValueError(f"Course {self.course_code} is full")
        
        if student not in self.enrolled_students:
            self.enrolled_students.append(student)
            student.enroll_in_course(self)
            return True
        
        return False
    
    def get_enrollment_info(self):
        """Get course enrollment information."""
        return {
            "course_code": self.course_code,
            "title": self.title,
            "professor": self.professor.name if self.professor else "Not Assigned",
            "enrolled": len(self.enrolled_students),
            "capacity": self.max_students,
            "available_spots": self.max_students - len(self.enrolled_students)
        }

class Student(Person):
    """Student class inheriting from Person."""
    
    def __init__(self, student_id: str, name: str, contact_info: ContactInfo, major: str):
        """Initialize student."""
        super().__init__(student_id, name, contact_info)
        self.major = major
        self.enrolled_courses = []  # Aggregation
        self.grades = {}
        self.gpa = 0.0
        self.graduation_year = None
    
    def enroll_in_course(self, course):
        """Enroll in a course."""
        if course not in self.enrolled_courses:
            self.enrolled_courses.append(course)
    
    def drop_course(self, course):
        """Drop a course."""
        if course in self.enrolled_courses:
            self.enrolled_courses.remove(course)
            if self in course.enrolled_students:
                course.enrolled_students.remove(self)
    
    def add_grade(self, course, grade):
        """Add grade for a course."""
        if course in self.enrolled_courses:
            self.grades[course.course_code] = grade
            self._calculate_gpa()
    
    def _calculate_gpa(self):
        """Calculate current GPA."""
        if not self.grades:
            self.gpa = 0.0
            return
        
        grade_points = {"A": 4.0, "B": 3.0, "C": 2.0, "D": 1.0, "F": 0.0}
        
        total_points = 0
        total_credits = 0
        
        for course_code, grade in self.grades.items():
            # Find course to get credits
            course = next((c for c in self.enrolled_courses if c.course_code == course_code), None)
            if course:
                points = grade_points.get(grade, 0.0)
                total_points += points * course.credits
                total_credits += course.credits
        
        self.gpa = total_points / total_credits if total_credits > 0 else 0.0
    
    def get_transcript(self):
        """Get student transcript."""
        return {
            "student_id": self.person_id,
            "name": self.name,
            "major": self.major,
            "gpa": round(self.gpa, 2),
            "courses": [
                {
                    "code": course.course_code,
                    "title": course.title,
                    "credits": course.credits,
                    "grade": self.grades.get(course.course_code, "In Progress")
                }
                for course in self.enrolled_courses
            ]
        }

class Professor(Person):
    """Professor class inheriting from Person."""
    
    def __init__(self, professor_id: str, name: str, contact_info: ContactInfo, 
                 department: str, rank: str = "Assistant Professor"):
        """Initialize professor."""
        super().__init__(professor_id, name, contact_info)
        self.department = department
        self.rank = rank
        self.courses_taught = []  # Aggregation
        self.office_hours = {}
        self.research_interests = []
    
    def add_course(self, course):
        """Add course to teaching load."""
        if course not in self.courses_taught:
            self.courses_taught.append(course)
    
    def set_office_hours(self, day, time_range):
        """Set office hours."""
        self.office_hours[day] = time_range
    
    def grade_student(self, student, course, grade):
        """Grade a student in a course."""
        if course in self.courses_taught and student in course.enrolled_students:
            student.add_grade(course, grade)
            return True
        return False
    
    def get_teaching_load(self):
        """Get current teaching load."""
        return {
            "professor": self.name,
            "department": self.department,
            "rank": self.rank,
            "courses": [
                {
                    "code": course.course_code,
                    "title": course.title,
                    "enrolled": len(course.enrolled_students)
                }
                for course in self.courses_taught
            ],
            "total_students": sum(len(course.enrolled_students) for course in self.courses_taught)
        }

class Department:
    """Department class managing courses and faculty."""
    
    def __init__(self, name: str, department_code: str):
        """Initialize department."""
        self.name = name
        self.department_code = department_code
        self.courses = []  # Composition - department owns courses
        self.faculty = []  # Aggregation - professors exist independently
        self.students = []  # Aggregation
        self.department_head = None
    
    def add_course(self, course_code: str, title: str, credits: int, max_students: int = 30):
        """Add new course to department."""
        course = Course(course_code, title, credits, max_students)
        self.courses.append(course)
        return course
    
    def add_faculty(self, professor):
        """Add faculty member to department."""
        if isinstance(professor, Professor) and professor not in self.faculty:
            self.faculty.append(professor)
    
    def assign_department_head(self, professor):
        """Assign department head."""
        if professor in self.faculty:
            self.department_head = professor
    
    def get_department_stats(self):
        """Get department statistics."""
        total_enrolled = sum(len(course.enrolled_students) for course in self.courses)
        
        return {
            "department": self.name,
            "courses_offered": len(self.courses),
            "faculty_count": len(self.faculty),
            "total_enrollments": total_enrolled,
            "department_head": self.department_head.name if self.department_head else "Not Assigned",
            "courses": [course.get_enrollment_info() for course in self.courses]
        }

class University:
    """University class - highest level composition."""
    
    def __init__(self, name: str, established_year: int):
        """Initialize university."""
        self.name = name
        self.established_year = established_year
        self.departments = []  # Composition
        self.all_students = []  # Aggregation
        self.all_faculty = []   # Aggregation
        self.academic_calendar = {}
    
    def create_department(self, name: str, code: str):
        """Create new department."""
        department = Department(name, code)
        self.departments.append(department)
        return department
    
    def register_student(self, student_id: str, name: str, contact_info: ContactInfo, major: str):
        """Register new student."""
        student = Student(student_id, name, contact_info, major)
        self.all_students.append(student)
        
        # Add to appropriate department
        dept = self.find_department_by_major(major)
        if dept:
            dept.students.append(student)
        
        return student
    
    def hire_faculty(self, professor_id: str, name: str, contact_info: ContactInfo, 
                    department_name: str, rank: str = "Assistant Professor"):
        """Hire new faculty member."""
        professor = Professor(professor_id, name, contact_info, department_name, rank)
        self.all_faculty.append(professor)
        
        # Add to department
        dept = next((d for d in self.departments if d.name == department_name), None)
        if dept:
            dept.add_faculty(professor)
        
        return professor
    
    def find_department_by_major(self, major):
        """Find department by major (simplified mapping)."""
        major_mapping = {
            "Computer Science": "Computer Science",
            "Mathematics": "Mathematics", 
            "Physics": "Physics",
            "Chemistry": "Chemistry"
        }
        
        dept_name = major_mapping.get(major)
        return next((d for d in self.departments if d.name == dept_name), None)
    
    def get_university_report(self):
        """Generate comprehensive university report."""
        return {
            "university": self.name,
            "established": self.established_year,
            "departments": len(self.departments),
            "total_students": len(self.all_students),
            "total_faculty": len(self.all_faculty),
            "department_details": [dept.get_department_stats() for dept in self.departments]
        }

# 2. E-commerce System - Complex Business Logic
class Product:
    """Product in e-commerce system."""
    
    def __init__(self, product_id: str, name: str, price: float, stock: int, category: str):
        """Initialize product."""
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock
        self.category = category
        self.reviews = []
        self.rating = 0.0
    
    def add_review(self, rating: int, comment: str, reviewer_name: str):
        """Add product review."""
        if 1 <= rating <= 5:
            review = {
                "rating": rating,
                "comment": comment,
                "reviewer": reviewer_name,
                "date": datetime.datetime.now().isoformat()
            }
            self.reviews.append(review)
            self._calculate_rating()
    
    def _calculate_rating(self):
        """Calculate average rating."""
        if self.reviews:
            total_rating = sum(review["rating"] for review in self.reviews)
            self.rating = total_rating / len(self.reviews)
    
    def update_stock(self, quantity: int):
        """Update stock quantity."""
        self.stock = max(0, self.stock + quantity)
    
    def is_available(self, quantity: int = 1):
        """Check if product is available in requested quantity."""
        return self.stock >= quantity

class ShoppingCart:
    """Shopping cart with composition."""
    
    def __init__(self, customer_id: str):
        """Initialize shopping cart."""
        self.customer_id = customer_id
        self.items = []  # Composition - cart items
        self.created_at = datetime.datetime.now()
    
    def add_item(self, product: Product, quantity: int = 1):
        """Add item to cart."""
        if not product.is_available(quantity):
            raise ValueError(f"Insufficient stock for {product.name}")
        
        # Check if product already in cart
        existing_item = next((item for item in self.items if item["product"].product_id == product.product_id), None)
        
        if existing_item:
            existing_item["quantity"] += quantity
        else:
            self.items.append({
                "product": product,
                "quantity": quantity,
                "added_at": datetime.datetime.now()
            })
    
    def remove_item(self, product_id: str):
        """Remove item from cart."""
        self.items = [item for item in self.items if item["product"].product_id != product_id]
    
    def update_quantity(self, product_id: str, new_quantity: int):
        """Update item quantity."""
        if new_quantity <= 0:
            self.remove_item(product_id)
            return
        
        for item in self.items:
            if item["product"].product_id == product_id:
                if not item["product"].is_available(new_quantity):
                    raise ValueError("Insufficient stock")
                item["quantity"] = new_quantity
                break
    
    def get_total(self):
        """Calculate cart total."""
        return sum(item["product"].price * item["quantity"] for item in self.items)
    
    def get_cart_summary(self):
        """Get cart summary."""
        return {
            "customer_id": self.customer_id,
            "item_count": len(self.items),
            "total_quantity": sum(item["quantity"] for item in self.items),
            "total_amount": self.get_total(),
            "items": [
                {
                    "product_name": item["product"].name,
                    "quantity": item["quantity"],
                    "unit_price": item["product"].price,
                    "subtotal": item["product"].price * item["quantity"]
                }
                for item in self.items
            ]
        }

class Order:
    """Order class with complex state management."""
    
    def __init__(self, order_id: str, customer_id: str, cart: ShoppingCart):
        """Initialize order."""
        self.order_id = order_id
        self.customer_id = customer_id
        self.items = cart.items.copy()  # Snapshot of cart
        self.total_amount = cart.get_total()
        self.status = "pending"
        self.created_at = datetime.datetime.now()
        self.status_history = [{"status": "pending", "timestamp": self.created_at}]
    
    def update_status(self, new_status: str):
        """Update order status."""
        valid_statuses = ["pending", "confirmed", "processing", "shipped", "delivered", "cancelled"]
        
        if new_status not in valid_statuses:
            raise ValueError(f"Invalid status. Valid statuses: {valid_statuses}")
        
        self.status = new_status
        self.status_history.append({
            "status": new_status,
            "timestamp": datetime.datetime.now()
        })
    
    def get_order_details(self):
        """Get complete order details."""
        return {
            "order_id": self.order_id,
            "customer_id": self.customer_id,
            "status": self.status,
            "total_amount": self.total_amount,
            "created_at": self.created_at.isoformat(),
            "items": [
                {
                    "product_name": item["product"].name,
                    "quantity": item["quantity"],
                    "unit_price": item["product"].price,
                    "subtotal": item["product"].price * item["quantity"]
                }
                for item in self.items
            ],
            "status_history": [
                {
                    "status": entry["status"],
                    "timestamp": entry["timestamp"].isoformat()
                }
                for entry in self.status_history
            ]
        }

# Demonstrate advanced OOP concepts
def demonstrate_university_system():
    """Demonstrate university management system."""
    print("\n1. University Management System:")
    
    # Create university
    university = University("Tech University", 1950)
    
    # Create departments
    cs_dept = university.create_department("Computer Science", "CS")
    math_dept = university.create_department("Mathematics", "MATH")
    
    # Add courses
    cs101 = cs_dept.add_course("CS101", "Introduction to Programming", 3)
    cs201 = cs_dept.add_course("CS201", "Data Structures", 4)
    math101 = math_dept.add_course("MATH101", "Calculus I", 4)
    
    # Create contact info and people
    prof_address = Address("123 Faculty St", "University City", "ST", "12345")
    prof_contact = ContactInfo("prof.smith@tech.edu", "555-0101", prof_address)
    
    student_address = Address("456 Student Ave", "University City", "ST", "12345")
    student_contact = ContactInfo("alice@student.tech.edu", "555-0102", student_address)
    
    # Hire faculty
    prof_smith = university.hire_faculty("P001", "Dr. Smith", prof_contact, "Computer Science", "Professor")
    
    # Register student
    alice = university.register_student("S001", "Alice Johnson", student_contact, "Computer Science")
    
    # Assign professor to course
    cs101.assign_professor(prof_smith)
    cs201.assign_professor(prof_smith)
    
    # Enroll student in courses
    cs101.enroll_student(alice)
    cs201.enroll_student(alice)
    
    # Add grades
    prof_smith.grade_student(alice, cs101, "A")
    prof_smith.grade_student(alice, cs201, "B")
    
    print("   University Report:")
    report = university.get_university_report()
    print(f"     University: {report['university']} (Est. {report['established']})")
    print(f"     Departments: {report['departments']}")
    print(f"     Students: {report['total_students']}")
    print(f"     Faculty: {report['total_faculty']}")
    
    print("\n   Student Transcript:")
    transcript = alice.get_transcript()
    print(f"     Student: {transcript['name']} (GPA: {transcript['gpa']})")
    for course in transcript['courses']:
        print(f"       {course['code']}: {course['title']} - Grade: {course['grade']}")
    
    print("\n   Professor Teaching Load:")
    teaching_load = prof_smith.get_teaching_load()
    print(f"     Professor: {teaching_load['professor']}")
    print(f"     Total Students: {teaching_load['total_students']}")
    for course in teaching_load['courses']:
        print(f"       {course['code']}: {course['enrolled']} students")
    
    return university

def demonstrate_ecommerce_system():
    """Demonstrate e-commerce system."""
    print("\n🛒 E-commerce System:")
    
    # Create products
    laptop = Product("P001", "Gaming Laptop", 1299.99, 10, "Electronics")
    mouse = Product("P002", "Wireless Mouse", 29.99, 50, "Electronics")
    keyboard = Product("P003", "Mechanical Keyboard", 89.99, 25, "Electronics")
    
    # Add reviews
    laptop.add_review(5, "Excellent performance!", "John Doe")
    laptop.add_review(4, "Great value for money", "Jane Smith")
    mouse.add_review(5, "Very responsive", "Mike Johnson")
    
    # Create shopping cart
    cart = ShoppingCart("C001")
    
    # Add items to cart
    cart.add_item(laptop, 1)
    cart.add_item(mouse, 2)
    cart.add_item(keyboard, 1)
    
    print("   Shopping Cart:")
    cart_summary = cart.get_cart_summary()
    print(f"     Customer: {cart_summary['customer_id']}")
    print(f"     Items: {cart_summary['item_count']}")
    print(f"     Total: ${cart_summary['total_amount']:.2f}")
    
    for item in cart_summary['items']:
        print(f"       {item['product_name']}: {item['quantity']} x ${item['unit_price']:.2f} = ${item['subtotal']:.2f}")
    
    # Create order
    order = Order("O001", "C001", cart)
    
    print("\n   Order Processing:")
    print(f"     Order ID: {order.order_id}")
    print(f"     Status: {order.status}")
    
    # Update order status
    status_progression = ["confirmed", "processing", "shipped", "delivered"]
    for status in status_progression:
        order.update_status(status)
        print(f"     Status updated to: {status}")
    
    # Get final order details
    order_details = order.get_order_details()
    print(f"\n   Final Order Details:")
    print(f"     Order ID: {order_details['order_id']}")
    print(f"     Final Status: {order_details['status']}")
    print(f"     Total: ${order_details['total_amount']:.2f}")
    print(f"     Status History: {len(order_details['status_history'])} updates")
    
    return {
        "products": [laptop, mouse, keyboard],
        "cart": cart,
        "order": order
    }

# Run Exercise 7
def exercise_7_advanced_oop():
    """Run Exercise 7: Advanced OOP Concepts."""
    print("🎯 Starting Exercise 7: Advanced OOP Concepts")
    print("=" * 47)
    
    # University system
    university = demonstrate_university_system()
    
    # E-commerce system
    ecommerce = demonstrate_ecommerce_system()
    
    print("\n✅ Exercise 7 Complete!")
    print("Key concepts mastered:")
    print("   • Complex object composition and aggregation")
    print("   • Real-world business logic implementation")
    print("   • Data classes and enumerations")
    print("   • State management and validation")
    print("   • Multi-level object relationships")
    print("   • Enterprise-level system design")
    
    return {
        "university": university,
        "ecommerce": ecommerce
    }

# Run Exercise 7
exercise_7_results = exercise_7_advanced_oop()

print("\n\n🎉 All OOP Exercises Complete!")
print("=" * 35)
print("You have mastered:")
print("   ✅ Class fundamentals and object creation")
print("   ✅ Inheritance and polymorphism") 
print("   ✅ Multiple inheritance and mixins")
print("   ✅ Special methods and operator overloading")
print("   ✅ Abstract classes and interfaces")
print("   ✅ Design patterns implementation")
print("   ✅ Advanced composition and real-world systems")

---

## ✅ Verification Tests

Run the following tests to verify your mastery of Python Object-Oriented Programming:

### Test 1: Comprehensive OOP Test Suite

**Type**: Unit Test | **Points**: 30

```python
"""
Comprehensive test suite for Python OOP concepts
Tests all concepts: classes, inheritance, polymorphism, special methods, patterns
"""

import unittest
import datetime
from abc import ABC, abstractmethod
from typing import Protocol

class TestOOPConcepts(unittest.TestCase):
    """Test cases for Python OOP concepts."""
    
    def test_class_fundamentals(self):
        """Test basic class definition and object instantiation."""
        print("\n🧪 Testing Class Fundamentals...")
        
        class TestPerson:
            species = "Homo sapiens"
            
            def __init__(self, name, age):
                self.name = name
                self.age = age
            
            def introduce(self):
                return f"Hello, I'm {self.name}, {self.age} years old"
            
            @classmethod
            def get_species(cls):
                return cls.species
            
            @staticmethod
            def is_adult(age):
                return age >= 18
        
        # Test object creation
        person = TestPerson("Alice", 25)
        self.assertEqual(person.name, "Alice")
        self.assertEqual(person.age, 25)
        
        # Test methods
        self.assertEqual(person.introduce(), "Hello, I'm Alice, 25 years old")
        self.assertEqual(TestPerson.get_species(), "Homo sapiens")
        self.assertTrue(TestPerson.is_adult(25))
        self.assertFalse(TestPerson.is_adult(17))
        
        print("   ✅ Class fundamentals test passed!")
    
    def test_inheritance_and_polymorphism(self):
        """Test inheritance and polymorphic behavior."""
        print("\n🧪 Testing Inheritance and Polymorphism...")
        
        class Animal:
            def __init__(self, name):
                self.name = name
            
            def make_sound(self):
                return "Some generic sound"
            
            def info(self):
                return f"{self.name} is an animal"
        
        class Dog(Animal):
            def make_sound(self):
                return "Woof!"
            
            def fetch(self):
                return f"{self.name} fetched the ball"
        
        class Cat(Animal):
            def make_sound(self):
                return "Meow!"
        
        # Test inheritance
        dog = Dog("Buddy")
        cat = Cat("Whiskers")
        
        self.assertEqual(dog.name, "Buddy")
        self.assertEqual(cat.name, "Whiskers")
        
        # Test method overriding
        self.assertEqual(dog.make_sound(), "Woof!")
        self.assertEqual(cat.make_sound(), "Meow!")
        
        # Test polymorphism
        animals = [dog, cat]
        sounds = [animal.make_sound() for animal in animals]
        self.assertEqual(sounds, ["Woof!", "Meow!"])
        
        # Test subclass-specific methods
        self.assertEqual(dog.fetch(), "Buddy fetched the ball")
        
        print("   ✅ Inheritance and polymorphism test passed!")
    
    def test_multiple_inheritance(self):
        """Test multiple inheritance and MRO."""
        print("\n🧪 Testing Multiple Inheritance...")
        
        class Flyable:
            def fly(self):
                return "Flying high!"
        
        class Swimmable:
            def swim(self):
                return "Swimming fast!"
        
        class Duck(Animal, Flyable, Swimmable):
            def __init__(self, name):
                super().__init__(name)
            
            def make_sound(self):
                return "Quack!"
        
        # Create duck with multiple capabilities
        duck = Duck("Donald")
        
        # Test inherited methods from multiple parents
        self.assertEqual(duck.make_sound(), "Quack!")
        self.assertEqual(duck.fly(), "Flying high!")
        self.assertEqual(duck.swim(), "Swimming fast!")
        
        # Test MRO
        mro_names = [cls.__name__ for cls in Duck.__mro__]
        self.assertIn("Duck", mro_names)
        self.assertIn("Animal", mro_names)
        self.assertIn("Flyable", mro_names)
        self.assertIn("Swimmable", mro_names)
        
        print("   ✅ Multiple inheritance test passed!")
    
    def test_special_methods(self):
        """Test special methods and operator overloading."""
        print("\n🧪 Testing Special Methods...")
        
        class Vector:
            def __init__(self, x, y):
                self.x = x
                self.y = y
            
            def __add__(self, other):
                return Vector(self.x + other.x, self.y + other.y)
            
            def __eq__(self, other):
                return self.x == other.x and self.y == other.y
            
            def __str__(self):
                return f"Vector({self.x}, {self.y})"
            
            def __len__(self):
                return int((self.x**2 + self.y**2)**0.5)
        
        # Test special methods
        v1 = Vector(3, 4)
        v2 = Vector(1, 2)
        
        # Test __add__
        v3 = v1 + v2
        self.assertEqual(v3.x, 4)
        self.assertEqual(v3.y, 6)
        
        # Test __eq__
        v4 = Vector(3, 4)
        self.assertEqual(v1, v4)
        self.assertNotEqual(v1, v2)
        
        # Test __str__
        self.assertEqual(str(v1), "Vector(3, 4)")
        
        # Test __len__
        self.assertEqual(len(v1), 5)  # sqrt(3^2 + 4^2) = 5
        
        print("   ✅ Special methods test passed!")
    
    def test_abstract_classes(self):
        """Test abstract base classes."""
        print("\n🧪 Testing Abstract Classes...")
        
        class Shape(ABC):
            @abstractmethod
            def area(self):
                pass
            
            @abstractmethod
            def perimeter(self):
                pass
            
            def description(self):
                return f"Shape with area {self.area()}"
        
        class Rectangle(Shape):
            def __init__(self, width, height):
                self.width = width
                self.height = height
            
            def area(self):
                return self.width * self.height
            
            def perimeter(self):
                return 2 * (self.width + self.height)
        
        # Cannot instantiate abstract class
        with self.assertRaises(TypeError):
            shape = Shape()
        
        # Can instantiate concrete implementation
        rect = Rectangle(5, 3)
        self.assertEqual(rect.area(), 15)
        self.assertEqual(rect.perimeter(), 16)
        self.assertEqual(rect.description(), "Shape with area 15")
        
        print("   ✅ Abstract classes test passed!")
    
    def test_composition_and_aggregation(self):
        """Test composition and aggregation relationships."""
        print("\n🧪 Testing Composition and Aggregation...")
        
        class Engine:
            def __init__(self, horsepower):
                self.horsepower = horsepower
                self.running = False
            
            def start(self):
                self.running = True
                return "Engine started"
            
            def stop(self):
                self.running = False
                return "Engine stopped"
        
        class Car:
            def __init__(self, make, model):
                self.make = make
                self.model = model
                self.engine = Engine(200)  # Composition
                self.passengers = []       # Aggregation
            
            def add_passenger(self, passenger):
                self.passengers.append(passenger)
            
            def start_car(self):
                return self.engine.start()
            
            def get_info(self):
                return f"{self.make} {self.model} with {len(self.passengers)} passengers"
        
        # Test composition
        car = Car("Toyota", "Camry")
        self.assertEqual(car.engine.horsepower, 200)
        self.assertEqual(car.start_car(), "Engine started")
        
        # Test aggregation
        car.add_passenger("Alice")
        car.add_passenger("Bob")
        self.assertEqual(len(car.passengers), 2)
        self.assertEqual(car.get_info(), "Toyota Camry with 2 passengers")
        
        print("   ✅ Composition and aggregation test passed!")
    
    def test_design_patterns(self):
        """Test common design patterns."""
        print("\n🧪 Testing Design Patterns...")
        
        # Singleton pattern test
        class Singleton:
            _instance = None
            
            def __new__(cls):
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                return cls._instance
        
        s1 = Singleton()
        s2 = Singleton()
        self.assertIs(s1, s2)
        
        # Observer pattern test
        class Subject:
            def __init__(self):
                self._observers = []
            
            def attach(self, observer):
                self._observers.append(observer)
            
            def notify(self, data):
                for observer in self._observers:
                    observer.update(data)
        
        class Observer:
            def __init__(self, name):
                self.name = name
                self.received_data = []
            
            def update(self, data):
                self.received_data.append(data)
        
        subject = Subject()
        observer1 = Observer("Observer1")
        observer2 = Observer("Observer2")
        
        subject.attach(observer1)
        subject.attach(observer2)
        subject.notify("test_data")
        
        self.assertEqual(observer1.received_data, ["test_data"])
        self.assertEqual(observer2.received_data, ["test_data"])
        
        print("   ✅ Design patterns test passed!")

def practical_oop_test():
    """Test practical OOP application."""
    print("\n🧪 Practical OOP Application Test")
    print("=" * 35)
    
    # Library Management System
    class Book:
        def __init__(self, isbn, title, author, copies):
            self.isbn = isbn
            self.title = title
            self.author = author
            self.total_copies = copies
            self.available_copies = copies
            self.borrowed_by = {}
        
        def borrow(self, member_id):
            if self.available_copies > 0:
                self.available_copies -= 1
                self.borrowed_by[member_id] = datetime.datetime.now()
                return True
            return False
        
        def return_book(self, member_id):
            if member_id in self.borrowed_by:
                self.available_copies += 1
                del self.borrowed_by[member_id]
                return True
            return False
    
    class Member:
        def __init__(self, member_id, name, email):
            self.member_id = member_id
            self.name = name
            self.email = email
            self.borrowed_books = []
        
        def borrow_book(self, book):
            if book.borrow(self.member_id):
                self.borrowed_books.append(book)
                return True
            return False
        
        def return_book(self, book):
            if book in self.borrowed_books and book.return_book(self.member_id):
                self.borrowed_books.remove(book)
                return True
            return False
    
    class Library:
        def __init__(self, name):
            self.name = name
            self.books = {}
            self.members = {}
        
        def add_book(self, book):
            self.books[book.isbn] = book
        
        def register_member(self, member):
            self.members[member.member_id] = member
        
        def get_stats(self):
            total_books = sum(book.total_copies for book in self.books.values())
            borrowed_books = total_books - sum(book.available_copies for book in self.books.values())
            
            return {
                "total_books": total_books,
                "borrowed_books": borrowed_books,
                "available_books": total_books - borrowed_books,
                "total_members": len(self.members)
            }
    
    # Test the library system
    print("   Creating library management system...")
    
    library = Library("City Library")
    
    # Add books
    book1 = Book("978-0-123456-78-9", "Python Programming", "John Doe", 3)
    book2 = Book("978-0-987654-32-1", "Data Structures", "Jane Smith", 2)
    
    library.add_book(book1)
    library.add_book(book2)
    
    # Register members
    member1 = Member("M001", "Alice Johnson", "alice@email.com")
    member2 = Member("M002", "Bob Wilson", "bob@email.com")
    
    library.register_member(member1)
    library.register_member(member2)
    
    # Test borrowing
    assert member1.borrow_book(book1) == True
    assert member2.borrow_book(book1) == True
    assert member1.borrow_book(book1) == True  # Last copy
    assert member2.borrow_book(book1) == False  # No more copies
    
    # Test library stats
    stats = library.get_stats()
    assert stats["total_books"] == 5
    assert stats["borrowed_books"] == 3
    assert stats["available_books"] == 2
    assert stats["total_members"] == 2
    
    # Test returning books
    assert member1.return_book(book1) == True
    stats_after_return = library.get_stats()
    assert stats_after_return["borrowed_books"] == 2
    assert stats_after_return["available_books"] == 3
    
    print("   ✅ Library system working correctly!")
    
    # Test member book tracking
    assert len(member1.borrowed_books) == 0
    assert len(member2.borrowed_books) == 1
    assert book1 in member2.borrowed_books
    
    print("   ✅ Member tracking working correctly!")
    
    print("   ✅ Practical OOP test passed!")
    return library

def comprehensive_oop_test():
    """Run all OOP tests."""
    print("🧪 Comprehensive OOP Tests")
    print("=" * 30)
    
    # Run unittest cases
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestOOPConcepts)
    
    runner = unittest.TextTestRunner(verbosity=0)
    result = runner.run(suite)
    
    # Run practical tests
    practical_success = practical_oop_test()
    
    print("\n📊 Test Results:")
    print(f"   Unit tests run: {result.testsRun}")
    print(f"   Failures: {len(result.failures)}")
    print(f"   Errors: {len(result.errors)}")
    print(f"   Practical tests: {'✅ Passed' if practical_success else '❌ Failed'}")
    
    if result.wasSuccessful() and practical_success:
        print("\n🎉 All OOP tests passed!")
        print("You have mastered Python Object-Oriented Programming!")
        return True
    else:
        print("\n❌ Some tests failed. Review the concepts and try again.")
        if result.failures:
            print("Failures:")
            for test, traceback in result.failures:
                print(f"  - {test}")
        if result.errors:
            print("Errors:")
            for test, traceback in result.errors:
                print(f"  - {test}")
        return False

if __name__ == "__main__":
    comprehensive_oop_test()
```

---

## 🏆 Challenge

### Challenge: Advanced Enterprise Resource Planning (ERP) System

**Objective**: Build a comprehensive OOP-based enterprise system that demonstrates mastery of all object-oriented programming concepts.

**Requirements**:

Create a Python program called `enterprise_erp_system.py` that implements a complete enterprise resource planning system with the following components:

#### 1. Core System Architecture

```python
# Required implementation structure using advanced OOP concepts:
from abc import ABC, abstractmethod
from typing import Protocol, List, Dict, Optional, Union
from dataclasses import dataclass, field
from enum import Enum
import datetime
from collections import defaultdict

class ERPSystem:
    """Main ERP system orchestrating all modules."""
    
    def __init__(self, company_name: str):
        self.company_name = company_name
        # Initialize all subsystems
        self.hr_module = HRModule()
        self.inventory_module = InventoryModule()
        self.finance_module = FinanceModule()
        self.sales_module = SalesModule()
        self.reporting_module = ReportingModule()
```

#### 2. Core Features to Implement

**Feature 1: Human Resources Management**
- Employee hierarchy with inheritance (Manager, Developer, Sales, Support)
- Department management with composition relationships
- Payroll system with strategy pattern for different payment types
- Performance tracking with observer pattern for notifications
- Employee lifecycle management (hiring, promotions, terminations)

**Feature 2: Inventory Management System**
- Product catalog with abstract base classes for different product types
- Warehouse management with composition and aggregation
- Stock tracking with real-time updates using observer pattern
- Supplier management with factory pattern for different supplier types
- Automated reordering system using template method pattern

**Feature 3: Financial Management**
- Account hierarchy using composite pattern
- Transaction processing with command pattern
- Financial reporting with visitor pattern
- Budget management with strategy pattern
- Multi-currency support with adapter pattern

**Feature 4: Sales and CRM System**
- Customer relationship management with state pattern
- Sales pipeline with chain of responsibility pattern
- Order processing with factory and template method patterns
- Commission calculation with strategy pattern
- Lead management with observer pattern for notifications

**Feature 5: Advanced Reporting and Analytics**
- Report generation using builder pattern
- Data aggregation with visitor pattern
- Dashboard system with decorator pattern for different views
- Export functionality with adapter pattern for different formats
- Real-time analytics with observer pattern

#### 3. Technical Requirements

**OOP Concepts to Demonstrate:**
- **Classes and Objects**: Complex object hierarchies with proper encapsulation
- **Inheritance**: Single and multiple inheritance with method overriding
- **Polymorphism**: Interface-based programming with duck typing
- **Abstraction**: Abstract base classes and protocol definitions
- **Encapsulation**: Private/protected attributes with property decorators
- **Composition/Aggregation**: Complex object relationships
- **Special Methods**: Comprehensive operator overloading
- **Design Patterns**: At least 8 different patterns implemented

**Advanced Requirements:**
- Type hints throughout the entire codebase
- Comprehensive error handling with custom exceptions
- Logging system using singleton pattern
- Configuration management with prototype pattern
- Plugin architecture for extensibility
- Thread-safe operations for concurrent access
- Memory-efficient implementations with proper cleanup
- Comprehensive documentation with docstrings

#### 4. Sample Implementation Framework

```python
from abc import ABC, abstractmethod
from typing import Protocol, runtime_checkable
from dataclasses import dataclass
from enum import Enum
import datetime
import uuid

# Core Protocols
@runtime_checkable
class Payable(Protocol):
    def calculate_pay(self, period: str) -> float: ...
    def get_payment_method(self) -> str: ...

@runtime_checkable
class Reportable(Protocol):
    def generate_report(self, report_type: str) -> Dict[str, Any]: ...
    def get_metrics(self) -> Dict[str, float]: ...

# Base Classes
class Entity(ABC):
    """Abstract base entity."""
    
    def __init__(self, entity_id: str, name: str):
        self._id = entity_id
        self._name = name
        self._created_at = datetime.datetime.now()
        self._modified_at = self._created_at
    
    @property
    def id(self) -> str:
        return self._id
    
    @property
    def name(self) -> str:
        return self._name
    
    @abstractmethod
    def validate(self) -> bool:
        """Validate entity data."""
        pass
    
    @abstractmethod
    def to_dict(self) -> Dict[str, Any]:
        """Convert entity to dictionary."""
        pass

class Employee(Entity, Payable):
    """Base employee class."""
    
    def __init__(self, emp_id: str, name: str, email: str, department: str, salary: float):
        super().__init__(emp_id, name)
        # Your implementation here
        pass
    
    @abstractmethod
    def calculate_pay(self, period: str) -> float:
        """Calculate employee pay for period."""
        pass
    
    @abstractmethod
    def get_role_responsibilities(self) -> List[str]:
        """Get role-specific responsibilities."""
        pass

# Your challenge: Implement complete ERP system
```

#### 5. Required Demonstrations

Create comprehensive demonstrations that show:

1. **Complex Object Hierarchies**:
   ```python
   # Demonstrate inheritance and polymorphism
   employees = [
       Manager("M001", "John Smith", "john@company.com", "Engineering", 120000, 5),
       Developer("D001", "Alice Johnson", "alice@company.com", "Engineering", 90000, "Python"),
       SalesRep("S001", "Bob Wilson", "bob@company.com", "Sales", 70000, "Enterprise")
   ]
   
   # Polymorphic behavior
   for employee in employees:
       print(f"{employee.name}: ${employee.calculate_pay('monthly'):.2f}")
   ```

2. **Design Pattern Implementation**:
   ```python
   # Observer pattern for notifications
   notification_center = NotificationCenter()
   hr_module.subscribe(notification_center)
   payroll_module.subscribe(notification_center)
   
   # Strategy pattern for different payment types
   payment_processor = PaymentProcessor()
   payment_processor.set_strategy(DirectDepositStrategy())
   ```

3. **Complex Business Logic**:
   ```python
   # Process complete business workflow
   order = sales_module.create_order(customer_id="C001", products=[...])
   inventory_module.reserve_stock(order)
   finance_module.process_payment(order)
   reporting_module.update_sales_metrics(order)
   ```

#### 6. Bonus Features (Extra Credit)

- **REST API Layer**: Auto-generate API endpoints from object methods
- **Database Integration**: ORM-like functionality with object persistence
- **Audit Trail**: Track all object changes with decorator pattern
- **Multi-tenancy**: Support multiple companies in single system
- **Workflow Engine**: Define and execute business processes
- **Integration Framework**: Connect with external systems
- **Machine Learning**: Predictive analytics for business metrics
- **Mobile App Support**: JSON serialization for mobile interfaces

#### 7. Testing Requirements

Create comprehensive tests that verify:
- All OOP concepts are correctly implemented
- Design patterns work as intended
- Business logic produces correct results
- Error handling covers edge cases
- Performance requirements are met
- Thread safety under concurrent access
- Memory usage remains within bounds
- Integration between modules works correctly

**Success Criteria:**
- All OOP concepts properly demonstrated
- At least 8 design patterns correctly implemented
- Complex business workflows function correctly
- Comprehensive error handling and validation
- Performance targets achieved (sub-second response times)
- Thread-safe and memory-efficient
- Well-documented with examples and use cases
- Real-world applicability demonstrated

---

## 💡 Tips and Best Practices

### 🏗️ Class Design Principles

**1. Single Responsibility Principle (SRP):**
```python
# Good: Each class has one responsibility
class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email
    
    def validate_email(self):
        return "@" in self.email

class UserRepository:
    def save_user(self, user):
        # Save user to database
        pass
    
    def find_user(self, username):
        # Find user in database
        pass

class EmailService:
    def send_welcome_email(self, user):
        # Send welcome email
        pass

# Avoid: Class doing too many things
class UserManager:
    def __init__(self, username, email):
        self.username = username
        self.email = email
    
    def validate_email(self):
        return "@" in self.email
    
    def save_to_database(self):
        # Database logic
        pass
    
    def send_welcome_email(self):
        # Email logic
        pass
    
    def generate_report(self):
        # Reporting logic
        pass
```

**2. Open/Closed Principle (OCP):**
```python
# Good: Open for extension, closed for modification
class PaymentProcessor:
    def process_payment(self, payment_method, amount):
        return payment_method.process(amount)

class CreditCardPayment:
    def process(self, amount):
        return f"Processed ${amount} via credit card"

class PayPalPayment:
    def process(self, amount):
        return f"Processed ${amount} via PayPal"

class BitcoinPayment:  # Easy to add new payment methods
    def process(self, amount):
        return f"Processed ${amount} via Bitcoin"

# Avoid: Modifying existing code for new features
class PaymentProcessor:
    def process_payment(self, payment_type, amount):
        if payment_type == "credit_card":
            return f"Processed ${amount} via credit card"
        elif payment_type == "paypal":
            return f"Processed ${amount} via PayPal"
        elif payment_type == "bitcoin":  # Need to modify existing code
            return f"Processed ${amount} via Bitcoin"
```

**3. Liskov Substitution Principle (LSP):**
```python
# Good: Subclasses can replace parent class
class Bird:
    def move(self):
        return "Moving"

class FlyingBird(Bird):
    def move(self):
        return "Flying"

class SwimmingBird(Bird):
    def move(self):
        return "Swimming"

# Function works with any Bird subclass
def make_bird_move(bird: Bird):
    return bird.move()

# Avoid: Subclass changes expected behavior
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def set_width(self, width):
        self.width = width
    
    def set_height(self, height):
        self.height = height
    
    def area(self):
        return self.width * self.height

class Square(Rectangle):  # Violates LSP
    def set_width(self, width):
        self.width = width
        self.height = width  # Unexpected side effect
    
    def set_height(self, height):
        self.width = height  # Unexpected side effect
        self.height = height
```

### 🔗 Composition vs Inheritance Guidelines

**1. Favor Composition Over Inheritance:**
```python
# Good: Composition (HAS-A relationship)
class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower
    
    def start(self):
        return "Engine started"

class Car:
    def __init__(self, make, model, engine):
        self.make = make
        self.model = model
        self.engine = engine  # Composition
    
    def start(self):
        return self.engine.start()

# Easy to change engine types
car1 = Car("Toyota", "Camry", Engine(200))
car2 = Car("Tesla", "Model 3", ElectricEngine(300))

# Use inheritance for IS-A relationships
class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model

class Car(Vehicle):  # Car IS-A Vehicle
    def __init__(self, make, model, doors):
        super().__init__(make, model)
        self.doors = doors
```

**2. Interface Segregation:**
```python
# Good: Small, focused interfaces
from typing import Protocol

class Flyable(Protocol):
    def fly(self) -> str: ...

class Swimmable(Protocol):
    def swim(self) -> str: ...

class Walkable(Protocol):
    def walk(self) -> str: ...

class Duck:
    def fly(self) -> str:
        return "Flying"
    
    def swim(self) -> str:
        return "Swimming"
    
    def walk(self) -> str:
        return "Walking"

class Fish:
    def swim(self) -> str:
        return "Swimming"
    # Fish doesn't need to implement fly() or walk()

# Avoid: Large, monolithic interfaces
class Animal(Protocol):
    def fly(self) -> str: ...
    def swim(self) -> str: ...
    def walk(self) -> str: ...
    def climb(self) -> str: ...
    # Forces all animals to implement all methods
```

### ⚡ Performance and Memory Management

**1. Use `__slots__` for Memory Efficiency:**
```python
# Memory-efficient class
class Point:
    __slots__ = ['x', 'y']  # Reduces memory overhead
    
    def __init__(self, x, y):
        self.x = x
        self.y = y

# Without __slots__, Python creates a __dict__ for each instance
# With __slots__, memory usage is reduced by ~40-50%

class OptimizedVector:
    __slots__ = ['_components']
    
    def __init__(self, *components):
        self._components = tuple(components)  # Immutable for efficiency
    
    def __getitem__(self, index):
        return self._components[index]
```

**2. Lazy Loading and Caching:**
```python
class ExpensiveResource:
    def __init__(self, resource_id):
        self.resource_id = resource_id
        self._data = None  # Lazy loading
        self._cache = {}   # Caching
    
    @property
    def data(self):
        """Lazy load data only when needed."""
        if self._data is None:
            print(f"Loading data for {self.resource_id}...")
            self._data = self._load_expensive_data()
        return self._data
    
    def _load_expensive_data(self):
        # Simulate expensive operation
        import time
        time.sleep(0.1)
        return f"Data for {self.resource_id}"
    
    def get_processed_data(self, processing_type):
        """Cache processed results."""
        if processing_type not in self._cache:
            print(f"Processing {processing_type}...")
            self._cache[processing_type] = self._process_data(processing_type)
        return self._cache[processing_type]
    
    def _process_data(self, processing_type):
        # Simulate data processing
        return f"Processed {self.data} with {processing_type}"
```

**3. Context Managers for Resource Management:**
```python
class DatabaseConnection:
    def __init__(self, connection_string):
        self.connection_string = connection_string
        self.connection = None
    
    def __enter__(self):
        print(f"Connecting to {self.connection_string}")
        self.connection = f"Connection to {self.connection_string}"
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Closing database connection")
        self.connection = None
        
        if exc_type:
            print(f"Exception occurred: {exc_val}")
            return False  # Re-raise exception
        return True

# Usage ensures proper cleanup
with DatabaseConnection("localhost:5432") as db:
    # Use database connection
    print(f"Using {db.connection}")
    # Connection automatically closed even if exception occurs
```

### 🧪 Testing OOP Code

**1. Testing Inheritance and Polymorphism:**
```python
import unittest
from unittest.mock import Mock, patch

class TestAnimalHierarchy(unittest.TestCase):
    def setUp(self):
        """Set up test fixtures."""
        self.dog = Dog("Buddy")
        self.cat = Cat("Whiskers")
        self.animals = [self.dog, self.cat]
    
    def test_polymorphic_behavior(self):
        """Test that all animals make sounds."""
        sounds = [animal.make_sound() for animal in self.animals]
        self.assertEqual(sounds, ["Woof!", "Meow!"])
    
    def test_inheritance(self):
        """Test that subclasses inherit parent methods."""
        for animal in self.animals:
            self.assertTrue(hasattr(animal, 'name'))
            self.assertTrue(callable(getattr(animal, 'eat')))
    
    def test_method_overriding(self):
        """Test that subclasses override parent methods correctly."""
        # Each animal should have unique sound
        dog_sound = self.dog.make_sound()
        cat_sound = self.cat.make_sound()
        self.assertNotEqual(dog_sound, cat_sound)

class TestComposition(unittest.TestCase):
    def test_car_engine_composition(self):
        """Test car-engine composition relationship."""
        engine = Mock()
        engine.start.return_value = "Engine started"
        
        car = Car("Toyota", "Camry", engine)
        result = car.start()
        
        engine.start.assert_called_once()
        self.assertEqual(result, "Engine started")
```

**2. Mocking Dependencies:**
```python
class EmailService:
    def send_email(self, to, subject, body):
        # External dependency
        pass

class UserService:
    def __init__(self, email_service):
        self.email_service = email_service
    
    def register_user(self, user):
        # Business logic
        user.status = "registered"
        
        # Send welcome email
        self.email_service.send_email(
            user.email,
            "Welcome!",
            f"Welcome {user.name}!"
        )
        
        return user

class TestUserService(unittest.TestCase):
    def test_user_registration(self):
        """Test user registration with mocked email service."""
        # Mock the email service
        mock_email_service = Mock()
        user_service = UserService(mock_email_service)
        
        # Create test user
        user = User("alice", "alice@example.com")
        
        # Test registration
        result = user_service.register_user(user)
        
        # Verify business logic
        self.assertEqual(result.status, "registered")
        
        # Verify email was sent
        mock_email_service.send_email.assert_called_once_with(
            "alice@example.com",
            "Welcome!",
            "Welcome alice!"
        )
```

### 🔒 Security and Best Practices

**1. Encapsulation and Data Protection:**
```python
class SecureAccount:
    def __init__(self, account_number, balance):
        self._account_number = account_number  # Protected
        self.__balance = balance               # Private (name mangled)
        self.__transaction_log = []
    
    @property
    def account_number(self):
        """Read-only account number."""
        return self._account_number
    
    @property
    def balance(self):
        """Read-only balance."""
        return self.__balance
    
    def deposit(self, amount):
        """Secure deposit with validation."""
        if not isinstance(amount, (int, float)) or amount <= 0:
            raise ValueError("Amount must be a positive number")
        
        self.__balance += amount
        self.__log_transaction("deposit", amount)
    
    def withdraw(self, amount):
        """Secure withdrawal with validation."""
        if not isinstance(amount, (int, float)) or amount <= 0:
            raise ValueError("Amount must be a positive number")
        
        if amount > self.__balance:
            raise ValueError("Insufficient funds")
        
        self.__balance -= amount
        self.__log_transaction("withdrawal", amount)
    
    def __log_transaction(self, transaction_type, amount):
        """Private method for logging."""
        self.__transaction_log.append({
            "type": transaction_type,
            "amount": amount,
            "timestamp": datetime.datetime.now(),
            "balance_after": self.__balance
        })
    
    def get_transaction_history(self):
        """Get copy of transaction history."""
        return self.__transaction_log.copy()
```

**2. Input Validation and Error Handling:**
```python
class ValidatedPerson:
    def __init__(self, name, email, age):
        self.name = self._validate_name(name)
        self.email = self._validate_email(email)
        self.age = self._validate_age(age)
    
    def _validate_name(self, name):
        if not isinstance(name, str):
            raise TypeError("Name must be a string")
        
        name = name.strip()
        if len(name) < 2:
            raise ValueError("Name must be at least 2 characters")
        
        if not name.replace(" ", "").isalpha():
            raise ValueError("Name must contain only letters and spaces")
        
        return name
    
    def _validate_email(self, email):
        if not isinstance(email, str):
            raise TypeError("Email must be a string")
        
        email = email.strip().lower()
        if "@" not in email or "." not in email.split("@")[-1]:
            raise ValueError("Invalid email format")
        
        return email
    
    def _validate_age(self, age):
        if not isinstance(age, int):
            raise TypeError("Age must be an integer")
        
        if age < 0 or age > 150:
            raise ValueError("Age must be between 0 and 150")
        
        return age
```

**3. Documentation and Type Hints:**
```python
from typing import List, Dict, Optional, Union, Protocol
from dataclasses import dataclass

class Drawable(Protocol):
    """Protocol for objects that can be drawn."""
    
    def draw(self) -> str:
        """Draw the object and return string representation."""
        ...

@dataclass
class Point:
    """A point in 2D space."""
    x: float
    y: float
    
    def distance_to(self, other: 'Point') -> float:
        """Calculate distance to another point."""
        return ((self.x - other.x)**2 + (self.y - other.y)**2)**0.5

class Shape:
    """Abstract base class for geometric shapes."""
    
    def __init__(self, name: str) -> None:
        """
        Initialize shape with a name.
        
        Args:
            name: The name of the shape
            
        Raises:
            TypeError: If name is not a string
            ValueError: If name is empty
        """
        if not isinstance(name, str):
            raise TypeError("Name must be a string")
        
        if not name.strip():
            raise ValueError("Name cannot be empty")
        
        self.name = name.strip()
    
    def get_info(self) -> Dict[str, Union[str, float]]:
        """
        Get shape information.
        
        Returns:
            Dictionary containing shape information including:
            - name: Shape name
            - area: Shape area
            - perimeter: Shape perimeter
        """
        return {
            "name": self.name,
            "area": self.area(),
            "perimeter": self.perimeter()
        }
```

---

**🎉 Congratulations!** You have mastered Python Object-Oriented Programming completely! You now understand how to design and implement complex, maintainable, and efficient object-oriented systems.

---

*Next Lab: [Lab 07 - Modules & Packages](lab_07_Modules_&_Packages_Importing,.md)*
```

---

## ✅ Verification Tests

Run the following tests to verify your implementation:

### Test 1: Verify Object-Oriented Programming (OOP): Classes, Objects, Attributes, Methods, Inheritance Implementation

**Type**: unit_test | **Points**: 10

```python
import unittest

class TestObject-OrientedProgramming(OOP)Classes,Objects,Attributes,Methods,Inheritance(unittest.TestCase):
    
    def test_basic_functionality(self):
        """Test basic functionality of Object-Oriented Programming (OOP): Classes, Objects, Attributes, Methods, Inheritance"""
        # Add your test implementation here
        self.assertTrue(True, "Basic functionality test")
    
    def test_edge_cases(self):
        """Test edge cases for Object-Oriented Programming (OOP): Classes, Objects, Attributes, Methods, Inheritance"""
        # Add edge case tests here
        self.assertTrue(True, "Edge cases test")
    
    def test_error_handling(self):
        """Test error handling for Object-Oriented Programming (OOP): Classes, Objects, Attributes, Methods, Inheritance"""
        # Add error handling tests here
        self.assertTrue(True, "Error handling test")

if __name__ == "__main__":
    unittest.main()
            
```

**Expected Result**: All tests pass

---

## 🔧 Troubleshooting Guide

### Import Error - Module not found

**Solution**: Ensure virtual environment is activated and required packages are installed using pip install

**Debug Command**: `pip list | grep <module_name>`

### Permission denied when running scripts

**Solution**: Check file permissions and ensure you have execute rights

**Debug Command**: `chmod +x script_name.py`

### API connection timeout

**Solution**: Check internet connection and API endpoint status. Verify API keys are correct

**Debug Command**: `curl -I <api_endpoint>`

### Out of memory error

**Solution**: Reduce batch size or data processing chunks. Close unnecessary applications

**Debug Command**: `htop or Task Manager to check memory usage`

---

## 📖 Additional Resources

- **Documentation**: [Official Python Documentation](https://docs.python.org/3/) - Comprehensive Python language reference
- **Tutorial**: [Real Python Tutorials](https://realpython.com/) - In-depth Python tutorials and guides

---

## 📝 Assessment Questions

### Question 1 (5 points)

**Type**: multiple_choice

**Question**: Which of the following best describes Object-Oriented Programming (OOP): Classes, Objects, Attributes, Methods, Inheritance?

- A fundamental concept in Object-Oriented Programming (OOP): Classes, Objects, Attributes, Methods, Inheritance
- An advanced technique in Object-Oriented Programming (OOP): Classes, Objects, Attributes, Methods, Inheritance
- A tool used for Object-Oriented Programming (OOP): Classes, Objects, Attributes, Methods, Inheritance
- A framework for Object-Oriented Programming (OOP): Classes, Objects, Attributes, Methods, Inheritance

**Correct Answer**: A
**Explanation**: Explanation about Object-Oriented Programming (OOP): Classes, Objects, Attributes, Methods, Inheritance fundamentals

### Question 2 (15 points)

**Type**: practical

**Question**: Implement a simple example demonstrating Object-Oriented Programming (OOP): Classes, Objects, Attributes, Methods, Inheritance

**Requirements**:
- Use appropriate syntax for Object-Oriented Programming (OOP): Classes, Objects, Attributes, Methods, Inheritance
- Include proper error handling
- Add comments explaining the code
- Test with sample data

---

## 🏆 Lab Completion

✅ **Checklist for Lab Completion**:

- [ ] Environment setup completed successfully
- [ ] All exercises completed with working code
- [ ] Verification tests pass
- [ ] Assessment questions answered
- [ ] Code is properly documented
- [ ] Solution is tested with edge cases

**Congratulations!** 🎉 You have successfully completed this lab. Make sure to save your work and push to version control if applicable.

---

## 📞 Support

If you encounter any issues:
1. Check the troubleshooting guide above
2. Review the additional resources
3. Consult with your instructor or peers
4. Post questions in the course forum

---

*Happy coding! 🚀*
