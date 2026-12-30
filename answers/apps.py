from django.apps import AppConfig
class AnswersConfig(AppConfig):
 name="answers"
 def ready(self):
  from . import signals  # noqa: F401  (importing connects receivers)
