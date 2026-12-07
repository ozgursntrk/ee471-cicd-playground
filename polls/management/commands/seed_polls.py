"""python manage.py seed_polls -> creates the sample poll if the database has no questions."""

from django.core.management.base import BaseCommand
from django.utils import timezone

from polls.models import Question


class Command(BaseCommand):
    help = "Create the tutorial's sample poll when the database is empty."

    def handle(self, *args, **options):
        if Question.objects.exists():
            self.stdout.write("Questions already exist, nothing to do.")
            return
        question = Question.objects.create(question_text="What's new?", pub_date=timezone.now())
        for text in ["Not much", "The sky", "Just hacking again"]:
            question.choice_set.create(choice_text=text)
        self.stdout.write(self.style.SUCCESS("Sample poll created."))
