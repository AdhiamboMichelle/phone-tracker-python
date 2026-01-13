import phonenumbers
from phonenumbers import geocoder, carrier, number_type

def start_phone_tracker(target):
    print("[+] PhoneTracker v2.2 - OSINT")
    print(f"[*] Target: {target}")
    print("[*] Initiating trace...")

    # Parse the phone number
    p = phonenumbers.parse(target, None)

    # Get location (country/region)
    location = geocoder.description_for_number(p, "en")

    # Get carrier (network operator)
    network = carrier.name_for_number(p, "en")

    # Get number type
    type_num = number_type(p)
    type_name = str(type_num).split(".")[-1]  # Converts enum to readable

    print(f"[+] Location: {location}")
    print(f"[+] Carrier: {network}")
    print(f"[+] Number Type: {type_name}")
    print("[+] Trace complete.")

# Test with your number
start_phone_tracker("+254726629672")

