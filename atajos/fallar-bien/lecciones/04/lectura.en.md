---
original: 07583ab97fbf
---
# What the operator saw before clicking

“The on-call engineer chose the wrong file.” Go back to that moment. You see two rows called `map.csv`, one above the other, and a publish button. Which one would you pick for show F8? Learning afterward that the first row belonged to F7 changes what seems obvious.

A **postmortem** records the impact, reconstructs the incident and assigns actions someone can verify. Google recommends starting from the assumption that people acted on the information available to them. That opens up a useful question. How could a reasonable decision hurt the service?

## Reconstruct the scene

Use these fictional ticket office records. All attempts were valid and each set of bookings covers a separate period.

| Time | Evidence |
|---|---|
| 19:00 | Console screenshot shows identical names and no show IDs |
| 19:01 | History shows destination F8 accepted a file for F7 |
| 19:01 to 19:06 | 18 of 30 bookings confirmed. The rest requested seats missing from F8 |
| 19:06 | The team restores the previous F8 map |
| 19:06 to 19:11 | 25 of 25 bookings confirmed |

Start with the harm. 12 of 30 attempts failed, or 40% during the affected period. Did we lose twelve customers? One person may have tried several times. To count distinct people you’d need to identify and group their attempts.

Now separate the trigger from the conditions that let it spread. Selecting the F7 map started the problem. The console hid the difference and the system accepted a mismatched show. Bookings recovered when the team restored F8, which supports this explanation. The screenshot alone can’t tell us what the operator was thinking.

## An action with a clear finish line

The publishing team will display the show and compare the file’s show ID with the destination before replacing the map. In an isolated copy, submit F7 to F8. Expect a clear reason for rejection, the previous map still active and a known seat still bookable. Then submit a valid F8 update with a new seat and check that it appears.

Why send the second file? A fix that blocks everything also passes the first test. If you only change the display name, try giving two files the same name again. The ID check should still work.
