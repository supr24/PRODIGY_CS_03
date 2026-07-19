# SafeKey - Password Generator & Validator

A modern, secure password generator and validator web application built with Python and Flask.

## Features

- **Real-time Password Generation**: Generate strong passwords with customizable options
- **Password Strength Indicator**: Visual feedback showing password strength levels (Weak, Medium, Strong, Very Strong)
- **Customizable Options**:
  - Adjustable password length (slider control)
  - Include/exclude special characters, numbers, uppercase, and lowercase letters
  - User policies and preferences
- **Password History**: View previously generated passwords
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Dark Theme UI**: Modern dark interface with emerald accent colors
- **Security First**: Client-side processing for password generation

## Tech Stack

- **Backend**: Python with Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with CSS variables for theming

## Installation

1. Clone the repository or extract the project files
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. Navigate to the project directory:
   ```bash
   cd SafeKey
   ```

2. Run the Flask application:
   ```bash
   python app.py
   ```

3. Open your web browser and navigate to:
   ```
   http://localhost:5000
   ```

## Project Structure

```
SafeKey/
├── app.py                 # Flask application entry point
├── requirements.txt       # Python dependencies
├── static/
│   └── style.css         # Custom CSS styling
└── templates/
    └── index.html        # Main application template
```

## Usage

1. **Generate Password**: Click the "Generate" button to create a new password
2. **Adjust Settings**: Use the slider to change password length
3. **Select Options**: Check/uncheck boxes to include/exclude character types
4. **View History**: Scroll through previously generated passwords
5. **Copy Password**: Click on any generated password to copy it to clipboard

## Password Strength Levels

- 🔴 **Weak**: Low entropy, easy to crack
- 🟠 **Medium**: Moderate security, suitable for some accounts
- 🟢 **Strong**: Good security for most purposes
- 💚 **Very Strong**: Excellent security for sensitive accounts

## Browser Compatibility

- Chrome/Chromium 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## License

This project is provided as-is for personal and educational use.

## Contact

For issues or questions, please reach out to the development team.
