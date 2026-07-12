import qrcode

def generate_qr(data, filename, color="black"):
    try:
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )
        qr.add_data(data)
        qr.make(fit=True)
        img = qr.make_image(fill_color=color, back_color="white")
        img.save(filename)
        print(f"\n[+] Success! QR Code is saved successfully as: {filename}")
    except Exception as e:
        print(f"\n[-] Error generating QR Code: {e}")

def get_valid_input(prompt):
    """Ensures the user provides input and does not leave it empty."""
    while True:
        user_input = input(prompt).strip()
        if user_input:
            return user_input
        print("[-] This field cannot be empty. Please try again.")

def main():
    print("=" * 45)
    print("--- QR Code Generator ---")
    print("=" * 45)
    print("1: Website URL")
    print("2: Personal vCard")
    print("3: Wi-Fi Network")
    print("4: Exit")
    print("=" * 45)

    while True:
        choice = input("\nChoose an option (1, 2, 3, or 4): ").strip()

        if choice == "1":
            url = get_valid_input("Enter the Website URL: ")
            generate_qr(url, "website_qr.png", "darkblue")
            break

        elif choice == "2":
            name = get_valid_input("Enter your Full Name: ")
            phone = get_valid_input("Enter your Phone Number: ")
            email = input("Enter Email (Optional - press Enter to skip): ").strip()
            vcard = f"BEGIN:VCARD\nVERSION:3.0\nFN:{name}\nTEL:{phone}"
            if email:
                vcard += f"\nEMAIL:{email}"
            vcard += "\nEND:VCARD"
            safe_name = name.replace(' ', '_')
            generate_qr(vcard, f"{safe_name}_vcard.png", "darkred")
            break

        elif choice == "3":
            ssid = get_valid_input("Enter Wi-Fi Network Name (SSID): ")
            password = input("Enter Wi-Fi Password (leave blank if none): ").strip()
            
            wifi_data = f"WIFI:T:WPA;S:{ssid};P:{password};;"
            generate_qr(wifi_data, f"{ssid}_wifi_qr.png", "darkgreen")
            break

        elif choice == "4":
            print("\nGoodbye! Thanks for using the Ultimate QR Generator.")
            break

        else:
            print("[-] Invalid choice! Please select a valid number from the menu.")

if __name__ == "__main__":
    main()