from django.core.management.base import BaseCommand
from attendance.utils import check_missed_classes

class Command(BaseCommand):
    help = "Check and mark missed classes automatically"

    def handle(self, *args, **kwargs):
        check_missed_classes()
        self.stdout.write("Attendance check completed")
