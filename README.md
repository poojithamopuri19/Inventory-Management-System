
%%writefile README.md

# Inventory Management System

## Project Overview

The Inventory Management System is a Python-based application
designed to manage product details, stock quantities and prices.
It allows users to perform CRUD operations and monitor inventory
efficiently through a menu-driven interface.

## Objectives

- Manage product information efficiently.
- Maintain accurate stock records.
- Identify low-stock and out-of-stock products.
- Calculate total inventory value.
- Store product information permanently.

## Features

- Add new products
- View all available products
- Search products using product ID
- Update product details
- Delete products with confirmation
- Low-stock alerts
- Out-of-stock detection
- Total inventory value calculation
- Inventory summary
- Permanent data storage
- Exception handling
- Input validation

## Technologies Used

- Python 3
- Jupyter Notebook
- Object-Oriented Programming (OOP)
- Dictionaries
- CRUD Operations
- File Handling
- Exception Handling

## Project Structure

Inventory_Management_System/
    main.py
    classes.py
    data.txt
    README.md
    Inventory.ipynb

## File Description

- main.py: Menu-driven program and user interaction.
- classes.py: Product and Inventory classes, CRUD operations
  and business logic.
- data.txt: Permanent storage of product information.
- README.md: Project documentation.
- Inventory.ipynb: Project development and execution.

## How to Run

1. Open the project folder in Jupyter Notebook.
2. Open Inventory.ipynb.
3. Execute %run main.py in a new cell.
4. Select an operation from the menu.

Alternatively, run python main.py in a terminal.

## Business Logic

- Products are identified using unique product IDs.
- Products with 5 or less units generate low-stock alerts.
- Products with zero units are identified as out of stock.
- Inventory value is calculated as quantity multiplied by price,
  summed across all products.
- All CRUD modifications are saved permanently in data.txt.

## Future Enhancements

- Graphical User Interface using Tkinter
- Database integration using MySQL
- Sales and purchase management
- Product category management
- Inventory data visualization
- Automated inventory reports

## Conclusion

This project demonstrates the practical application of Python
programming, OOP, dictionaries, CRUD operations, file handling
and exception handling to solve real-world inventory management
problems.

