# vehicle_inheritance_pythonThis project demonstrates the **Object-Oriented Programming (OOP)** concept of **Inheritance** in Python.  
It shows how a **child class** can inherit properties and methods from a **parent class** and add its own features.

## Classes

### 1. Vehicle (Parent Class)
- Properties: `brand`, `model`
- Method: `show_info()` → prints brand and model
Car (Child Class)
- Inherits from `Vehicle`
- Additional Property: `doors`
- Method: `car_info()` → prints brand, model, and doors

### 3. Bike (Child Class)
- Inherits from `Vehicle`
- Additional Property: `type`
- Method: `bike_info()` → prints brand, model, and type
