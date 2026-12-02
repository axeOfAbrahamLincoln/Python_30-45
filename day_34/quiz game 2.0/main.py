from question_model import Question
from data import question_data
from quiz_brain import QuizBrain
from ui import QuizUserInterface


def creating_data(data):
    """
    Create a list of Question objects from raw data.

    Args:
        data (iterable): An iterable of dictionaries, each containing
            the keys "text" and "answer".

    Returns:
        list: A list of Question objects created from the input data.
    """
    data_bank = []
    for item in data:
        data_bank.append(Question(item["question"], item["correct_answer"]))
    return data_bank


question_bank = creating_data(question_data)

quiz = QuizBrain(question_bank)

quiz_ui = QuizUserInterface(quiz)
