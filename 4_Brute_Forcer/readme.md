# Async Password Brute Force Tool

A powerful asynchronous password brute force tool built with Python and aiohttp for high-performance password cracking attacks. This tool includes a testing environment with a Flask login server and HTML frontend.

## Project Structure

```
4_Brute_Forcer/
├── bruteforcer.py    # Main brute force script
└── login/
    ├── app.py        # Flask login server
    └── index.html    # HTML login frontend
```

## Features

- **Asynchronous Requests**: Utilizes asyncio and aiohttp for high concurrency
- **Customizable Character Sets**: Support for lowercase, uppercase, digits, symbols, or custom character sets
- **Adjustable Parameters**: Configurable password length range and concurrent requests
- **Visual Feedback**: Color-coded output using colorama for easy status monitoring
- **Timeout Handling**: Robust error handling for network issues
- **Testing Environment**: Includes Flask server and HTML frontend for testing

## Installation

1. Navigate to the project directory
2. Install required dependencies:

```bash
pip install aiohttp colorama flask
```

## Usage

### 1. Setting Up the Test Environment

First, start the Flask login server:

```bash
cd login
python app.py
```

The server will start on `http://127.0.0.1:5000` with the following credentials:
- Username: `admin`
- Password: `pass`

You can also access the HTML frontend by opening `index.html` in a web browser.

### 2. Running the Brute Force Tool

From the main directory, run:

```bash
python bruteforcer.py
```

Follow the interactive menu to configure your attack:
- Set the target URL to `http://127.0.0.1:5000/login`
- Set the username to `admin`
- Configure password length range (start with 3-4 for quick testing)
- Choose character sets (lowercase for this demo)
- Set number of concurrent requests
- Start the brute force attack

## Configuration Options

### Target URL
The full URL endpoint where the login request should be sent. For the test server, use `http://127.0.0.1:5000/login`.

### Username
The username for which passwords will be brute forced. For the test server, use `admin`.

### Password Length Range
Specify the minimum and maximum length of passwords to generate and test. For testing, start with 3-4 characters.

### Character Sets
Choose from predefined character sets or define your own:
- Lowercase letters (a-z) - use this for the test server
- Uppercase letters (A-Z)
- Digits (0-9)
- Symbols (!@#$%^&*()-_=+[]{}|;:',.<>?/)
- All of the above
- Custom character set

### Concurrent Requests
Control how many simultaneous requests are made to the target server. For local testing, you can use higher values (10-20).

## Test Server Details

The included Flask server has a simple login endpoint:

- **Endpoint**: `/login`
- **Method**: POST
- **Content-Type**: application/json
- **Valid credentials**: username: `admin`, password: `pass`
- **Response**: 200 for success, 401 for invalid credentials

## HTML Frontend

The `index.html` file provides a simple web interface to test the login functionality with the Flask server.

## Important Notes

- This tool is for educational and authorized testing purposes only
- Always obtain proper authorization before testing any system
- The effectiveness of brute force attacks depends on password complexity and server rate limiting
- Adjust the timeout value in the code if dealing with slower servers

## Legal Disclaimer

Unauthorized use of this tool against systems without explicit permission is illegal and unethical. The developers assume no liability and are not responsible for any misuse or damage caused by this program.

## Performance Tips

- Start with shorter password lengths to test the setup
- Use more specific character sets to reduce the search space
- Adjust concurrent requests based on network and server capabilities
- Monitor server responses to avoid triggering security mechanisms

## Response Codes

The tool provides color-coded feedback based on server responses:
- Green: Success (200 status code)
- Yellow: Page not found (404)
- Red: Timeout (408)
- Magenta: Server error (500)

## Limitations

- Does not handle CAPTCHAs or other anti-brute force mechanisms
- Effectiveness decreases exponentially with longer password lengths
- May be detected by intrusion detection systems

## Testing Example

To test the tool against the included Flask server:

1. Start the Flask server: `cd login && python app.py`
2. Run the brute force tool: `python bruteforcer.py`
3. Configure the tool:
   - Target URL: `http://127.0.0.1:5000/login`
   - Username: `admin`
   - Min length: 3, Max length: 4
   - Character set: Lowercase letters
   - Concurrent requests: 10
4. Start the attack - it should find the password "pass"