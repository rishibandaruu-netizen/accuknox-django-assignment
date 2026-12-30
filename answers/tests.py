import threading, time
from django.db import transaction
from django.test import TestCase, TransactionTestCase
from .models import Item, SignalLog
from .rectangle import Rectangle
from . import signals

class SignalBehaviourTests(TestCase):
    def setUp(self):
        signals.EVENTS.clear()

    def test_q1_signals_are_synchronous_by_default(self):
        # Receiver sleeps 0.05s. If it ran async, save() would return
        # before receiver_end was recorded and much faster.
        start = time.perf_counter()
        Item.objects.create(name="sync-check")
        elapsed = time.perf_counter() - start
        self.assertEqual([e["event"] for e in signals.EVENTS],
                         ["receiver_start", "receiver_end"])
        self.assertGreaterEqual(elapsed, 0.05)

    def test_q2_receiver_runs_in_same_thread_as_caller(self):
        caller_thread = threading.get_ident()
        Item.objects.create(name="thread-check")
        self.assertTrue(signals.EVENTS)
        for event in signals.EVENTS:
            self.assertEqual(event["thread_id"], caller_thread)

    def test_receiver_writes_log_row(self):
        Item.objects.create(name="log-check")
        self.assertEqual(SignalLog.objects.count(), 1)

class SignalTransactionTests(TransactionTestCase):
    # TransactionTestCase (not TestCase) so real commits/rollbacks happen.
    def test_q3_receiver_shares_callers_transaction(self):
        # Receiver writes a SignalLog row. Rolling back the caller's
        # transaction must roll back BOTH rows -> same transaction.
        with self.assertRaises(RuntimeError):
            with transaction.atomic():
                Item.objects.create(name="rollback-check")
                raise RuntimeError("force rollback")
        self.assertEqual(Item.objects.count(), 0)
        self.assertEqual(SignalLog.objects.count(), 0)

    def test_q3_on_commit_runs_only_after_commit(self):
        fired = []
        with transaction.atomic():
            Item.objects.create(name="commit-check")
            transaction.on_commit(lambda: fired.append(True))
            self.assertEqual(fired, [])  # not yet: still inside transaction
        self.assertEqual(fired, [True])   # fired once, after commit

class RectangleTests(TestCase):
    def test_iteration_order_and_shape(self):
        self.assertEqual(list(Rectangle(10, 5)),
                         [{"length": 10}, {"width": 5}])

    def test_iteration_is_repeatable(self):
        rect = Rectangle(3, 4)
        self.assertEqual(list(rect), list(rect))

    def test_area_and_perimeter(self):
        rect = Rectangle(10, 5)
        self.assertEqual(rect.area, 50)
        self.assertEqual(rect.perimeter, 30)

    def test_rejects_non_positive_and_non_numeric(self):
        with self.assertRaises(ValueError):
            Rectangle(0, 5)
        with self.assertRaises(ValueError):
            Rectangle(10, -1)
        with self.assertRaises(TypeError):
            Rectangle("10", 5)
        with self.assertRaises(TypeError):
            Rectangle(True, 5)
