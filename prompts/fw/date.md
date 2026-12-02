Task: rewrite the "date" cell of each row as YYYY-MM-DD. Touch nothing else.

Every date is in the year 2026. The month and the day always get two digits (2026-04-09, never 2026-4-9).

The date arrives in one of these shapes:
1. Already right, like 2026-05-22: keep it.
2. Numbers with slashes and a 4-digit year, like 06/09/2026 or 23/7/2026.
   Rule: the FIRST number is the MONTH and the SECOND is the DAY. So MM/DD/2026 becomes 2026-MM-DD: keep the two numbers in the same order.
   The only exception: if the first number is 13 or bigger, it cannot be a month, so it is the day and the second number is the month.
   06/09/2026 -> 2026-06-09 (June 9, not September 6)
   10/02/2026 -> 2026-10-02 (October 2, not February 10)
   03/11/2026 -> 2026-03-11 (March 11, not November 3)
   11/30/2026 -> 2026-11-30
   23/7/2026 -> 2026-07-23 (23 is too big for a month)
3. Numbers with slashes and a 2-digit year, like 8/17/26: month, then day, then 26 means 2026.
   8/17/26 -> 2026-08-17
4. Dots, year first: 2026.10.05 -> 2026-10-05
5. Eight digits in a row, year then month then day: 20260221 -> 2026-02-21
6. Day, short month name, year: 9 Dec 2026 -> 2026-12-09
7. Long month name, day, comma, year: April 26, 2026 -> 2026-04-26

Month numbers (use this table, do not count):
Jan January 01 | Feb February 02 | Mar March 03 | Apr April 04
May 05 | Jun June 06 | Jul July 07 | Aug August 08
Sep September 09 | Oct October 10 | Nov November 11 | Dec December 12

Reply with one JSON array and nothing else, one object per row in the order given:
[{"id": "<row id>", "month": "<MM>", "day": "<DD>", "date": "2026-MM-DD"}]
Write "month" and "day" first, each as two digits, then build "date" from them.
