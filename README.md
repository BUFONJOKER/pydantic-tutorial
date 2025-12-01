
# Pydantic Tutorial

This repository contains examples and tutorials demonstrating the features of **Pydantic**, a data validation and settings management library for Python. Each script shows a different Pydantic feature, from basic models to validators, computed fields, and nested models.

---

## **1. Basics (`1_basics.py`)**

- Demonstrates the creation of a **basic Pydantic model**.
- Uses `BaseModel`, `EmailStr`, `Field`, `Optional`, `Annotated`, and `Dict`.
- Shows how to define constraints like `gt`, `lt`, `max_items`.
- Example usage: creating a `Group` member and printing member data.

**Features covered:**
- Basic data validation
- Optional fields
- Lists and dictionaries
- Field constraints

---

## **2. Field Validators (`2_field_validator.py`)**

- Introduces **field-level validation** using `@field_validator`.
- Custom validation for:
  - Email domains (`gmail.com` and `yahoo.com`)
  - Name formatting (converted to uppercase)
  - Age validation (must be between 0 and 100)

**Features covered:**
- Field validators
- `mode='after'` for post-processing
- Input data normalization and validation

---

## **3. Model Validators (`3_model_validator.py`)**

- Demonstrates **model-level validation** using `@model_validator`.
- Ensures logical consistency across fields:
  - Patients aged 60+ must have an emergency contact.

**Features covered:**
- Model-level validation
- Complex validation logic involving multiple fields
- Error raising when conditions are not met

---

## **4. Computed Fields (`4_computed_fields.py`)**

- Introduces **computed fields** with `@computed_field`.
- Example: Calculating **BMI** from weight and height.
- Computed fields are automatically available as model attributes.

**Features covered:**
- `@computed_field` decorator
- Derived/calculated attributes
- Integration with standard Pydantic models

---

## **5. Nested Models (`5_nested_models.py`)**

- Shows how to create **nested models** in Pydantic.
- Example:
  - `Address` model nested inside `Patients` model.
  - Demonstrates structured and hierarchical data.
  
**Features covered:**
- Nested data models
- Reusable components
- Easy printing and access of nested fields

---

## **Installation**


# Create virtual environment (optional)
```
python -m venv .venv

```
# Activate virtual environment
# Windows
```
.venv\Scripts\activate
```
# macOS/Linux
```
source .venv/bin/activate
```
# Install Pydantic
```
pip install pydantic
```

## **Usage**

Run any example script directly:


```
python 1_basics.py
```

```
python 2_field_validator.py
```

```
python 3_model_validator.py
```

```
python 4_computed_fields.py
```

```
python 5_nested_models.py
``` 


---

## **Key Concepts Covered**

* Pydantic `BaseModel`
* Field constraints (`gt`, `lt`, `max_items`)
* Optional fields and default values
* `EmailStr` for email validation
* Field validators (`@field_validator`)
* Model validators (`@model_validator`)
* Computed fields (`@computed_field`)
* Nested models
* Type hints with `List`, `Dict`, `Optional`, `Annotated`

---

## **References**

* [Pydantic Official Documentation](https://docs.pydantic.dev/)
* [PEP 8 – Python Style Guide](https://peps.python.org/pep-0008/)

---

## **License**

This project is open-source and free to use for learning purposes.





