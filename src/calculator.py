"""Simple calculator utilities for Git practice."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return round(a / b, 2)


def describe_project_version():
    return "Developer2: latest update with rounded division output"
