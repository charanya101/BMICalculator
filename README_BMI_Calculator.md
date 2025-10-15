Project Title: BMI Calculator

Description:
This project is an advanced Graphical BMI Calculator that provides a user-friendly interface for calculating and analyzing Body Mass Index (BMI).
The application allows users to input their height and weight, compute their BMI, and categorize the result into standard health ranges.
Additionally, it enables storing BMI records for multiple users, viewing historical data, and visualizing BMI trends using graphs and charts.

Features:
- Interactive Graphical User Interface (GUI) using Tkinter or PyQt.
- Accepts user input for weight and height.
- Calculates BMI accurately using the BMI formula.
- Displays BMI category (Underweight, Normal, Overweight, Obese).
- Saves BMI data for multiple users.
- Allows viewing of historical BMI data.
- Displays visual charts and trends for BMI over time.
- Handles invalid inputs and data errors gracefully.

Key Concepts and Challenges:
1. User Input Validation:
   Ensures that user inputs are valid numbers within reasonable ranges for height and weight.

2. BMI Calculation:
   Implements the formula:
   BMI = Weight (kg) / (Height (m))^2

3. Categorization:
   Classifies BMI values as per standard health guidelines:
   - BMI < 18.5 → Underweight
   - 18.5 ≤ BMI < 24.9 → Normal weight
   - 25 ≤ BMI < 29.9 → Overweight
   - BMI ≥ 30 → Obese

4. GUI Design:
   Builds a simple, intuitive, and visually appealing interface using Tkinter or PyQt with input boxes, buttons, and result labels.

5. Data Storage:
   Stores BMI records for multiple users using either a text file, CSV, or SQLite database.

6. Data Visualization:
   Uses Matplotlib or Tkinter Canvas to display BMI trend graphs over time for each user.

7. Error Handling:
   Handles invalid inputs, file reading/writing issues, and unexpected data gracefully with clear user feedback.

8. User Experience:
   Focuses on a responsive, friendly design with clear instructions and instant results.

Technologies Used:
- Programming Language: Python
- Libraries:
  - tkinter or PyQt5 — GUI design
  - matplotlib — Graph plotting
  - sqlite3 or csv — Data storage
  - datetime — For recording date and time of entries

Installation and Setup:
1. Clone or download the project folder.
   git clone https://github.com/charanya101/bmi-calculator.git
   cd bmi-calculator

2. Install dependencies (if not already installed):
   pip install matplotlib
   pip install pyqt5  (if using PyQt)

3. Run the program:
   python bmi_calculator.py

Example Usage:
1. Launch the program.
2. Enter your height (in meters) and weight (in kilograms).
3. Click on the Calculate BMI button.
4. View your BMI result and category.
5. Optionally, save and review your historical BMI data with graphs.

Future Enhancements:
- Add user login and authentication system.
- Include personalized health recommendations.
- Integrate with wearable fitness devices.
- Add cloud-based data backup and synchronization.

Contribution:
Contributions are welcome!
If you would like to improve the project, please fork the repository, make your changes, and submit a pull request.

Author:
Gayam Charanya
Python Developer | Building Intelligent GUI Applications
