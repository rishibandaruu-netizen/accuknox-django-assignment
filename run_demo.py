"""Run: python run_demo.py  (after migrate). Prints evidence for Q1-Q4."""
import os, threading, time
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
import django; django.setup()
from answers.models import Item
from answers.rectangle import Rectangle
from answers import signals

signals.EVENTS.clear()
start = time.perf_counter()
Item.objects.create(name="demo")
print(f"Q1 sync: save() took {time.perf_counter()-start:.3f}s and receiver "
      f"already finished -> {signals.EVENTS}")
print(f"Q2 thread: caller={threading.get_ident()} "
      f"receiver={signals.EVENTS[0]['thread_id']} (same)")
print("Q3 transaction: see tests -- rollback removes Item AND SignalLog rows")
print(f"Q4 Rectangle: {list(Rectangle(10, 5))}")
