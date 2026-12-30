# AccuKnox Django Trainee — Answers

> Note: the shortlist email said a problem statement was attached, but no
> attachment arrived. These are the standard AccuKnox Django questions
> (signals + Rectangle). If HR sends a different statement, re-check
> against it before submitting.

## Q1. Are Django signals synchronous or asynchronous by default?
**Synchronous.** When `Item.save()` fires `post_save`, Django calls each
receiver immediately, in order, and `save()` returns only after every
receiver finishes. Proof in code: the receiver sleeps 0.05s and
`test_q1_signals_are_synchronous_by_default` shows `save()` takes at
least that long and the receiver has already finished when it returns.
To make work async you must hand it to a task queue (e.g. Celery) or a
thread yourself — Django does not do it for you.

## Q2. Do signals run in the same thread as the caller?
**Yes.** The receiver records `threading.get_ident()` and it equals the
caller's thread id (`test_q2_...`). Django does not spawn a thread for
signal dispatch.

## Q3. Do signals run in the same database transaction as the caller?
**Yes.** The receiver writes a `SignalLog` row; when the caller's
`transaction.atomic()` block rolls back, both the `Item` and the
`SignalLog` rows disappear (`test_q3_receiver_shares_callers_transaction`).
Practical consequence: if a receiver raises an exception, the whole
transaction rolls back; and if you need code to run only after a
successful commit (e.g. sending email), use `transaction.on_commit()`
(second Q3 test) instead of doing it directly in the receiver.

## Q4. Rectangle class
`answers/rectangle.py` — `Rectangle(length, width)` validates positive
numbers, and `__iter__` is a generator yielding `{'length': ...}` then
`{'width': ...}`. `list(Rectangle(10, 5))` →
`[{'length': 10}, {'width': 5}]`. Area/perimeter are small extras.
