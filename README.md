# Mechanical Machines Digital Factory

# Video Demo: https://youtu.be/YOUR_VIDEO_LINK

# Description

Mechanical Machines Digital Factory is my final project for CS50's Introduction to Programming with Python. I wanted to build something related to my Mechanical Engineering background instead of creating a general management system. This project simulates a small digital factory where a user can monitor inventory, check machine status, and manufacture different mechanical products.

The program is completely written in Python and runs in the terminal. All factory information is stored in CSV files, which makes it easy to save and update data without using a database.

When the program starts, it displays a menu with different options. The user can view the factory dashboard, inventory, machine status, start production, generate a factory report, or exit the application.

The dashboard gives a quick overview of the factory. It shows how many materials are available and how many machines are currently idle. The inventory section displays the quantity of Steel, Aluminum, and Copper available in the factory. The machine section displays each machine along with its current status and operating temperature.

The most important part of this project is the production system. The user can choose from several predefined mechanical products such as Gear, Shaft, Bolt, Nut, Bearing Housing, Connecting Rod, and Base Plate. There is also an option to create a custom product by entering the material requirements manually.

After selecting a product and entering the production quantity, the program calculates the required amount of raw materials. It then checks whether enough inventory is available. If sufficient materials exist, the inventory is updated automatically, the machines start running, random operating temperatures are assigned, and the machine information is saved back into the CSV file. After production is completed, the machines cool down and return to the Idle state.

While developing this project, I noticed that some parts of my code were repeated. To improve the program, I created reusable functions such as `calculate_materials()`, `enough_inventory()`, `update_inventory()`, and `machine_operation()`. This reduced duplicate code and made the program easier to read and maintain. These functions are also tested using pytest in the `test_project.py` file.

# Files in this project

- >> project.py 
  This is the main program. It contains the menu system, dashboard, inventory management, machine management and production process.

- >> test_project.py
  This file contains unit tests written with pytest for the helper functions used in the project.

- >> requirements.txt
  This project only uses Python's standard library, so no additional packages are required to run it.

- >> data/inventory.csv 
  Stores the available quantities of Steel, Aluminum, and Copper.

- >> data/machines.csv
  Stores the status and temperature of every machine.

One decision I made was to use CSV files instead of a database because they are simple to understand and were sufficient for this project. I also wanted the program to be menu driven so that it would be easy for anyone to use from the terminal.

While developing this project, I focused on writing clean and organized code. I separated the program into different functions and used CSV files to store factory data because they are simple, easy to read, and easy to manage. This made the project easier to understand and maintain.

This project helped me combine many of the topics I learned in CS50P, including functions, dictionaries, loops, conditionals, exception handling, file handling, and testing with pytest. It also gave me experience organizing a larger Python program instead of solving individual programming problems.

Overall, this project was a great opportunity to apply what I learned in CS50P while building something related to mechanical engineering, which is my field of study.

Thank you for reviewing my CS50P final project. Building this application was a great learning experience, and it helped me strengthen my understanding of Python.