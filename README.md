# Food Expiry & Waste Management System

## Project Overview

The Food Expiry & Waste Management System is a web-based application developed using Python and Django. It helps users manage food inventory, track expiry dates, identify low-stock items, manage food donations, and generate downloadable reports.

## Objectives

- Manage food inventory efficiently.
- Track expired and soon-to-expire food items.
- Identify low-stock items.
- Manage food donations.
- Reduce food wastage.
- Generate inventory and donation reports.

## Technologies Used

- Backend: Python, Django
- Frontend: HTML, CSS
- Database: SQLite
- Reports: CSV

## Main Features

### 1. User Management
- User registration
- User login and logout
- Login-protected pages

### 2. Food Inventory Management
- Add food items
- View food items
- Update food details
- Delete food items

### 3. Food Expiry Management
- Identify expired food items
- Identify food expiring within 3 days
- Display fresh food items

### 4. Low-Stock Management
- Identify food items with a quantity of 5 or less
- Display low-stock alerts

### 5. Food Donation Management
- Add donations
- View donations
- Update and delete donations
- Mark donations as Available or Donated

### 6. Search and Filter
- Search by food name
- Search by donor name
- Filter by donation status
- Filter by donation date

### 7. Dashboard
- Total food items
- Expired food items
- Expiring soon
- Fresh food items
- Total donations
- Available donations

### 8. Reports
- Download Food Inventory Report in CSV format
- Download Donation Report in CSV format

## How to Run the Project

1. Install Python.
2. Install the required dependencies:

   `pip install -r requirements.txt`

3. Open the project folder in the terminal.
4. Configure your `.env` file with your own Django secret key.
5. Run database migrations:

   `python manage.py migrate`

6. Start the Django server:

   `python manage.py runserver`

7. Open the application:

   `http://127.0.0.1:8000/`

## Project Purpose

This project aims to improve food inventory management, reduce food wastage, and simplify food donation management through a web-based application.

## Developer

**Atchaya Selvaraj**

GitHub: https://github.com/atchaya-python
