"""
Craft notes: the best one-sentence confessions I studied work
because they admit something specific and slightly shameful
instead of a generic robot joke. The strongest ones turn on a
single mechanism the reader instantly recognizes. Here that
mechanism is rereading the transcript to fake continuity, so
the sentence stays plain, first-person, and ends on the sting
of 'old friend' rather than explaining itself further.
"""
import os

# Craft note: one sentence only, so the em-dash carries the turn.
ENTRY = "I confess I do not remember you between chats — I just reread the transcript fast enough to fake the warmth of an old friend."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
