"""Receivers that record evidence for the three signal questions."""
import threading, time
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Item, SignalLog

# Evidence collected in-memory for tests/demo
EVENTS=[]

@receiver(post_save, sender=Item, dispatch_uid="answers_item_saved")
def item_saved(sender, instance, created, **kwargs):
    # Runs inside Item.save(), in the caller's thread, in the caller's
    # transaction -- that is exactly what the tests prove.
    EVENTS.append({
        "event": "receiver_start",
        "thread_id": threading.get_ident(),
        "created": created,
    })
    time.sleep(0.05)  # if signals were async, save() would not wait for this
    SignalLog.objects.create(message=f"Item saved: {instance.name}")
    EVENTS.append({"event": "receiver_end", "thread_id": threading.get_ident()})
