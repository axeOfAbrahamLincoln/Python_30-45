from tkinter import *
import html

THEME_COLOR = "#375362"


class QuizUserInterface:
    def __init__(self, quizbrain):
        self.quiz = quizbrain

        self.window = Tk()
        self.window.title("Quizy")
        self.window.config(width=340, height=700, background=THEME_COLOR, padx=20, pady=20)

        self.question_canvas = Canvas()
        self.question_canvas.config(width=300, height=250, background="white")
        self.question_text = self.question_canvas.create_text(
            150,
            125,
            text="",
            font=("Arial", 20, "italic"),
            justify="center",
            width=260,
        )
        self.question_canvas.grid(row=1, column=0, columnspan=2)

        self.score_label = Label()
        self.score_label.config(
            padx=20,
            pady=20,
            bg=THEME_COLOR,
            font=("Times New Roman", 12, "bold"),
            text=f"Score: {self.quiz.score}",
            anchor="e",
        )
        self.score_label.grid(row=0, column=1, padx=5, pady=5, sticky="WE")

        self.false_button_img = PhotoImage(file="images/false.png")
        self.false_button = Button()
        self.false_button.config(
            image=self.false_button_img,
            highlightbackground=THEME_COLOR,
            borderwidth=0,
            command=self.false_button_pressed,
        )
        self.false_button.grid(row=2, column=1, pady=20)

        self.true_button_img = PhotoImage(file="images/true.png")
        self.true_button = Button()
        self.true_button.config(
            image=self.true_button_img, highlightbackground=THEME_COLOR, borderwidth=0, command=self.true_button_pressed
        )
        self.true_button.grid(row=2, column=0)

        self.show_next_question()
        self.window.update_idletasks()
        self.window.mainloop()

    def show_next_question(self):
        self.current_question = self.quiz.next_question()
        self.question_canvas.config(bg="white")
        self.question_canvas.itemconfig(
            self.question_text, text=html.unescape(self.current_question.text), fill="black"
        )

    def true_button_pressed(self):
        self.show_result()
        is_correct = self.quiz.check_answer("True", self.current_question.answer)
        if is_correct:
            self.question_canvas.config(bg="green")
        else:
            self.question_canvas.config(bg="red")
        self.score_label.config(text=f"Score: {self.quiz.score}")
        if self.quiz.still_has_questions():
            self.window.after(1000, self.show_next_question)
        else:
            self.window.after(1000, self.show_result)

    def false_button_pressed(self):
        is_correct = self.quiz.check_answer("False", self.current_question.answer)
        if is_correct:
            self.question_canvas.config(bg="green")
        else:
            self.question_canvas.config(bg="red")
        self.score_label.config(text=f"Score: {self.quiz.score}")
        if self.quiz.still_has_questions():
            self.window.after(1000, self.show_next_question)
        else:
            self.window.after(1000, self.show_result)

    def show_result(self):
        if not self.quiz.still_has_questions():
            self.question_canvas.config(bg="grey")
            self.question_canvas.itemconfig(
                self.question_text,
                text=f"You have completed the quiz\n\nYour final score is: {self.quiz.score}",
                fill="black",
            )
            self.true_button.config(state="disabled")
            self.false_button.config(state="disabled")
