from pydantic import BaseModel

class Address(BaseModel):

    city: str
    state: str
    pin: str

class Patient(BaseModel):

    name: str
    gender: str = 'Male'
    age: int
    address: Address

address_dict = {'city': 'gurgaon', 'state': 'haryana', 'pin': '122001'}

address1 = Address(**address_dict)

patient_dict = {'name': 'nitish', 'age': 35, 'address': address1}

patient1 = Patient(**patient_dict)

# --- model_dump with exclude ---
# Excludes the 'pin' field from the nested 'address' model
temp = patient1.model_dump(exclude={'address': {'pin'}})
print("exclude={'address': {'pin'}}:")
print(temp)
print(type(temp))

# --- exclude_unset ---
# 'exclude_unset=True' omits fields that were NOT explicitly provided during object creation.
# Here, 'gender' has a default value of 'Male' and was never passed in patient_dict,
# so it is considered "unset" and will be excluded from the output.
temp_exclude_unset = patient1.model_dump(exclude_unset=True)
print("\nexclude_unset=True:")
print(temp_exclude_unset)
# Output will NOT contain 'gender' because it was never explicitly set by the user.

# --- exclude_unset=False (default behavior) ---
# All fields are included, even those that were not explicitly set and just used their defaults.
temp_include_all = patient1.model_dump(exclude_unset=False)
print("\nexclude_unset=False (default):")
print(temp_include_all)
# Output WILL contain 'gender': 'Male' because defaults are included.

# --- To see the difference clearly, let's create a patient WITH gender explicitly set ---
patient2 = Patient(name='ankit', age=28, gender='Male', address=address1)
temp_patient2 = patient2.model_dump(exclude_unset=True)
print("\nPatient with gender explicitly set + exclude_unset=True:")
print(temp_patient2)
# Output WILL contain 'gender' because it was explicitly provided, even though the value is the same as the default.