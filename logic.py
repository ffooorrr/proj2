
from PyQt6.QtWidgets import *
from gui import *
import csv

class Logic(QMainWindow, Ui_GradeTracker):
    """ Creates Logic class"""

    def __init__(self):
        """Initialize the window and set up GUI"""
        super().__init__()
        self.setupUi(self)

        self.create_file()

        self.attemptsInput.textChanged.connect(self.show_scores)
        self.show_scores()
        self.submitButton.clicked.connect(self.submit)

    def create_file(self):
        """Creates the grade csv file with headers if it's empty"""
        with open("grades.csv", "a", newline="") as file:

            writer = csv.writer(file)
            if file.tell() == 0:
                writer.writerow(["Name", "Score 1", "Score 2", "Score 3", "Score 4", "Final"])

    def show_scores(self):
        """Show score fields based on attempts"""
        attempts_text = self.attemptsInput.text()

        if attempts_text.isdigit():
            attempts = int(attempts_text)
        else:
            attempts = 0

        self.score1Label.hide()
        self.score1Input.hide()
        self.score2Label.hide()
        self.score2Input.hide()
        self.score3Label.hide()
        self.score3Input.hide()
        self.score4Label.hide()
        self.score4Input.hide()

        if attempts == 1:
            self.score1Label.show()
            self.score1Input.show()

        elif attempts == 2:
            self.score1Label.show()
            self.score1Input.show()
            self.score2Label.show()
            self.score2Input.show()

        elif attempts == 3:
            self.score1Label.show()
            self.score1Input.show()
            self.score2Label.show()
            self.score2Input.show()
            self.score3Label.show()
            self.score3Input.show()

        elif attempts == 4:
            self.score1Label.show()
            self.score1Input.show()
            self.score2Label.show()
            self.score2Input.show()
            self.score3Label.show()
            self.score3Input.show()
            self.score4Label.show()
            self.score4Input.show()

    def submit(self):
        """Validate and save the student's grades"""
        name = self.nameInput.text().strip()
        attempts_text = self.attemptsInput.text()

        if name == "":
            self.show_message("Please enter a name.", "red")
            return

        if attempts_text.isdigit():
            attempts = int(attempts_text)
        else:
            self.show_message("Enter a number of attempts from 1 to 4.", "red")
            return

        if attempts < 1 or attempts > 4:
            self.show_message("Attempts must be between 1 and 4.", "red")
            return

        scores = []

        if attempts >= 1:
            score_text = self.score1Input.text()

            if not score_text.isdigit():
                self.show_message("Enter a valid score for Score 1.", "red")
                return

            score = int(score_text)

            if score > 100:
                self.show_message("Scores must be between 0 and 100.", "red")
                return

            scores.append(score)

        if attempts >= 2:
            score_text = self.score2Input.text()

            if not score_text.isdigit():
                self.show_message("Enter a valid score for Score 2.", "red")
                return

            score = int(score_text)

            if score > 100:
                self.show_message("Scores must be between 0 and 100.", "red")
                return

            scores.append(score)

        if attempts >= 3:
            score_text = self.score3Input.text()

            if not score_text.isdigit():
                self.show_message("Enter a valid score for Score 3.", "red")
                return

            score = int(score_text)

            if score > 100:
                self.show_message("Scores must be between 0 and 100.", "red")
                return

            scores.append(score)

        if attempts >= 4:
            score_text = self.score4Input.text()

            if not score_text.isdigit():
                self.show_message("Enter a valid score for Score 4.", "red")
                return

            score = int(score_text)

            if score > 100:
                self.show_message("Scores must be between 0 and 100.", "red")
                return

            scores.append(score)

        final_score = scores[0]

        for score in scores:
            if score > final_score:
                final_score = score

        score1 = scores[0] if attempts >= 1 else ""
        score2 = scores[1] if attempts >= 2 else ""
        score3 = scores[2] if attempts >= 3 else ""
        score4 = scores[3] if attempts >= 4 else ""

        with open("grades.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name, score1, score2, score3, score4, final_score])

        self.show_message("Grade saved successfully!", "green")

        self.score1Input.clear()
        self.score2Input.clear()
        self.score3Input.clear()
        self.score4Input.clear()
        self.attemptsInput.clear()
        self.nameInput.clear()

    def show_message(self, message, color):
        """Display a status message with a color"""
        self.statusLabel.setText(message)
        self.statusLabel.setStyleSheet(f"color: {color};")









