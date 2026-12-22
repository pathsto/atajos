---
original: b8f9c56facfc
---
Suppose several copies of the ticket site are running. If one shuts down, can the rest keep selling tickets? Before answering, consider what would happen if they all needed a file stored on the machine that went offline.

## What Netflix tested {ejemplo}

In 2011 Netflix described how Chaos Monkey randomly disabled production instances during business hours. An instance is a running copy of a system. The team wanted to find out whether losing one would affect customers while people were around to intervene.

The principles of chaos engineering call for describing normal behaviour first and limiting the reach of any damage.

## Design a test on paper

Picture an isolated copy of the fictional ticket site with test bookings and spare capacity. Measure the fraction of bookings that complete under the usual load. Your hypothesis is that this fraction will hold steady when an instance disappears.

Write down what would make you stop the test. If bookings stop completing, restore the instance and check that the rate returns to its baseline. Investigate what the copies shared before repeating the test.

## Takeaway {llevarte}

==Define what should keep working and how far the harm could spread.== Counting machines that are still running leaves the customer out of the picture.
