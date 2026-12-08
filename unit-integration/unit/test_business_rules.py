"""
D05 - Business Rules Reference Tests
Author: Fiyado Yudha Witama (fy)

Tests the local reference model, not the live SUT.
No network access is performed.
"""

from business_rules_reference import (
    validate_name,
    validate_email,
    validate_whatsapp,
    validate_package,
    validate_price,
    validate_package_status,
    validate_description,
    validate_required_fields,
)


# UT-BR-01
def test_valid_customer_name():
    assert validate_name("Budi Santoso") is True


# UT-BR-02
def test_empty_customer_name():
    assert validate_name("   ") is False


# UT-BR-03
def test_valid_email():
    assert validate_email("customer@example.com") is True


# UT-BR-04
def test_invalid_email():
    assert validate_email("customer-email") is False


# UT-BR-05
def test_valid_whatsapp_number():
    assert validate_whatsapp("081234567890") is True


# UT-BR-06
def test_invalid_whatsapp_number():
    assert validate_whatsapp("abc123") is False


# UT-BR-07
def test_available_package():
    assert validate_package(3) is True


# UT-BR-08
def test_unavailable_package():
    assert validate_package(999) is False


# UT-BR-09
def test_correct_package_price():
    assert validate_price(3, 750000) is True


# UT-BR-10
def test_incorrect_package_price():
    assert validate_price(3, 100000) is False


# UT-BR-11
def test_active_package():
    assert validate_package_status(True) is True


# UT-BR-12
def test_inactive_package():
    assert validate_package_status(False) is False


# UT-BR-13
def test_valid_project_description():
    assert validate_description(
        "Pembuatan website toko online"
    ) is True


# UT-BR-14
def test_empty_project_description():
    assert validate_description("") is False


# UT-BR-15
def test_complete_required_fields():
    data = {
        "name": "Budi Santoso",
        "email": "customer@example.com",
        "whatsapp": "081234567890",
        "package_id": 3,
        "description": "Pembuatan website toko online",
    }

    assert validate_required_fields(data) is True


# UT-BR-16
def test_incomplete_required_fields():
    data = {
        "name": "",
        "email": "customer@example.com",
        "whatsapp": "081234567890",
        "package_id": 3,
        "description": "Pembuatan website toko online",
    }

    assert validate_required_fields(data) is False