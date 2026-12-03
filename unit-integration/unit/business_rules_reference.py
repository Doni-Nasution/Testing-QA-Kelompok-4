"""
D05 - Business Rules Reference Model
Project: Testing & QA Kelompok 4
Author: Fiyado Yudha Witama (fy)
Role: Domain Expert

This module is a proposed local reference model.
It is not the original SUT implementation.
"""

import re


# Package snapshot from D04 observation.
PACKAGES = {
    1: {"price": 25000000, "is_active": True},
    2: {"price": 2500000, "is_active": True},
    3: {"price": 750000, "is_active": True},
    4: {"price": 3500000, "is_active": True},
}


# BR-01: Customer Name
def validate_name(name):
    return isinstance(name, str) and bool(name.strip())


# BR-02: Email Address
def validate_email(email):
    if not isinstance(email, str):
        return False

    pattern = r"[^@\s]+@[^@\s]+\.[^@\s]+"
    return re.fullmatch(pattern, email.strip()) is not None


# BR-03: WhatsApp Number
def validate_whatsapp(number):
    if not isinstance(number, str):
        return False

    pattern = r"(?:\+62|62|0)8[0-9]{8,11}"
    return re.fullmatch(pattern, number.strip()) is not None


# BR-04: Package Selection
def validate_package(package_id):
    return type(package_id) is int and package_id in PACKAGES


# BR-05: Package Price
def validate_price(package_id, price):
    if not validate_package(package_id):
        return False

    return (
        type(price) is int
        and PACKAGES[package_id]["price"] == price
    )


# BR-06: Package Status
def validate_package_status(is_active):
    return is_active is True


# BR-07: Project Description
def validate_description(description):
    return (
        isinstance(description, str)
        and bool(description.strip())
    )


# BR-08: Required Fields
def validate_required_fields(data):
    if not isinstance(data, dict):
        return False

    return all([
        validate_name(data.get("name")),
        validate_email(data.get("email")),
        validate_whatsapp(data.get("whatsapp")),
        validate_package(data.get("package_id")),
        validate_description(data.get("description")),
    ])