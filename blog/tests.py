from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from .quiz import CLOJURE_QUIZ


class ClojureQuizTests(TestCase):
    def test_quiz_page_loads(self):
        response = self.client.get(reverse("clojure_quiz"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Clojure クイズ")
        self.assertContains(response, "全 {} 問".format(len(CLOJURE_QUIZ)))

    def test_quiz_questions_embedded(self):
        response = self.client.get(reverse("clojure_quiz"))
        self.assertContains(response, CLOJURE_QUIZ[0]["question"])
        self.assertContains(response, "quiz-choice")

    def test_nav_link_on_home(self):
        response = self.client.get(reverse("post_list"))
        self.assertContains(response, reverse("clojure_quiz"))


class ClojureQuizDataTests(SimpleTestCase):
    def test_quiz_shape(self):
        self.assertGreaterEqual(len(CLOJURE_QUIZ), 5)
        for q in CLOJURE_QUIZ:
            self.assertIn("question", q)
            self.assertIn("choices", q)
            self.assertIn("answer", q)
            self.assertIn("explanation", q)
            self.assertGreaterEqual(len(q["choices"]), 2)
            self.assertGreaterEqual(q["answer"], 0)
            self.assertLess(q["answer"], len(q["choices"]))
