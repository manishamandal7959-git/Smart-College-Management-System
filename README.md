# Smart College Management System

A beginner-friendly **Python console application** for managing basic student information, attendance, and fee payments. Student records are stored locally in a JSON file, so they remain available after the program is closed and reopened.

## Features

- Add a student with ID, name, course, semester, and total fee
- Display all saved student records
- Search for a student by student ID
- Mark attendance as present or absent
- Record fee payments and calculate the remaining fee
- Save and load records automatically using `students.json`

## Technology

- **Language:** Python 3
- **Storage:** JSON file
- **External libraries:** None

## Run the project

1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run:

   ```bash
   python Smart_College_Management_System.py
   ```

   On some Windows installations, use `py Smart_College_Management_System.py`.

5. Choose an option from the menu and follow the prompts.

The program creates `students.json` in the same folder when student data is saved. Keep this file to preserve your records. Do not upload real student personal data to a public repository.

## Screenshots

These sample screenshots were captured from actual runs of the Python program using fictional demonstration data.

### Main menu
![Main menu](screenshots/01-main-menu.png)

### Add and display students
![Add and display students](screenshots/02-student-records.png)

### Search student
![Search student](screenshots/03-search-student.png)

### Mark attendance
![Mark attendance](screenshots/04-mark-attendance.png)

### Update fee payment
![Update fee payment](screenshots/05-update-fee-payment.png)

## Project structure

```text
Smart_College_Management_System/
├── Smart_College_Management_System.py
├── README.md
├── GITHUB_POST.md
├── .gitignore
└── screenshots/
    ├── 01-main-menu.png
    ├── 02-student-records.png
    ├── 03-search-student.png
    ├── 04-mark-attendance.png
    └── 05-update-fee-payment.png
```

## Limitations

- This is a command-line learning project, not a web or mobile application.
- Data is stored locally in a JSON file; it does not use a database server.
- The program is designed for a single local user and supports up to 100 student records.

## Future improvements

- Add a graphical user interface
- Add student record editing and deletion
- Add reports and attendance percentage
- Move from JSON storage to SQLite or MySQL
- Add user login and role-based access

## Contributors

Add the correct names of your group members and college details here before publishing.

## License

This project is shared for educational and learning purposes. Add a license file if you want to specify reuse terms.
