# QR Code Generator

A simple and interactive Python script that generates QR codes for
various purposes, including website URLs, personal vCards, and Wi-Fi
network configurations.

## Features

-   **Website URL** -- Generate a QR code that directs to any website.
-   **Personal vCard** -- Create a QR code containing contact
    information (name, phone, email).
-   **Wi-Fi Network** -- Generate a QR code that allows users to connect
    to a Wi-Fi network by scanning.
-   **Custom Colors** -- Each QR code type uses a distinct color for
    easy identification.
-   **User-Friendly Interface** -- Interactive menu with input
    validation to prevent empty entries.
-   **High Error Correction** -- Uses the highest error correction level
    (`ERROR_CORRECT_H`) for better readability even if partially
    damaged.

## Requirements

-   Python 3.x
-   `qrcode` library

## Installation

``` bash
git clone https://github.com/yourusername/qr-generator.git
cd qr-generator
pip install qrcode[pil]
```

## Usage

``` bash
python "QR Generator.py"
```

Menu:

``` text
=============================================
--- QR Code Generator ---
=============================================
1: Website URL
2: Personal vCard
3: Wi-Fi Network
4: Exit
=============================================
```

### Option 1: Website URL

-   Enter the full URL (e.g. `https://example.com`)
-   Output: `website_qr.png` (Dark Blue)

### Option 2: Personal vCard

-   Enter your name, phone, and optional email
-   Output: `[YourName]_vcard.png` (Dark Red)

### Option 3: Wi-Fi Network

-   Enter the SSID and password (optional)
-   Output: `[SSID]_wifi_qr.png` (Dark Green)

### Option 4: Exit

Exit the program gracefully.

## Example

``` bash
Choose an option (1, 2, 3, or 4): 1
Enter the Website URL: https://github.com

[+] Success! QR Code is saved successfully as: website_qr.png
```

## Error Handling

-   Prevents empty required inputs.
-   Displays clear error messages if generation fails.

## License

This project is licensed under the MIT License.

## Author

Developed by **\[User-E7v\]** -- Feel free to contribute or suggest
improvements.
