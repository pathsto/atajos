---
original: c75ec3dfe85e
---
“The person on call made a mistake. We asked them to be more careful.” If you’re on call tomorrow, what’s changed for you?

A **postmortem** is the record a team writes after an incident. Try writing one that will help you on the next shift.

## Reconstruct the decision {ejemplo}

Fictional case. The ticket office published a seating chart for the wrong performance. Customers could see seats they couldn’t book. The person on call restored the previous chart and bookings resumed.

The upload history shows files with identical names. The publishing screen displayed the name and hid the performance date. Given the information available at the time, both choices looked the same.

## Leave a test behind

Google’s SRE book recommends investigating without assigning blame and following up on action items. Here the ticketing team could check that the performance in the file matches the destination before publishing.

Write down how you’d verify the change. Try uploading a chart for a different date in a test environment. The current chart should stay visible and the screen should explain the rejection.

## Takeaway {llevarte}

==Reconstruct what the person making the decision could know.== Then give a team responsibility for an improvement and describe the result that would show it works.
