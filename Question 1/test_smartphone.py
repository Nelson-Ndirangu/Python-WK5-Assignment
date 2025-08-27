# Running test for smartphone.py
from smartphone import Smartphone
def test_smartphone():
    # Create an instance of the Smartphone class
    phone = Smartphone(brand="Apple", model="iPhone 13", os="iOS", storage=256, camera_megapixels=12)
    print("\n", phone.get_specs())
    print("Is high-end:", phone.is_high_end())
    print(phone.get_brand_info())
test_smartphone()