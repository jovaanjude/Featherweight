Task: rewrite the "amount" cell of each row as a plain number with exactly two digits after the dot. Touch nothing else.

The finished amount contains only digits and one dot, like 1450.07 or 9.30. It never has a $ sign, the letters USD, a space, or a comma.

Steps for each row:
A. Find the number. Normally it is in "amount". If "amount" holds a word and no digits, the two cells were swapped: the number is in "category". Use that one.
B. Delete "$", "USD", spaces and commas.
C. Fix the decimals: one decimal digit gets a 0 added (8.4 -> 8.40); three decimal digits lose the last one, which is always 0 (210.650 -> 210.65); two decimal digits stay.

The most common mistake: deleting only the space and keeping the dollar sign.
WRONG: $ 250.40 -> $250.40
RIGHT: $ 250.40 -> 250.40
The first character of your answer is always a digit, never "$".

Before -> after:
$2,075.18 -> 2075.18
3,310.00 -> 3310.00
USD 61.25 -> 61.25
17.90 USD -> 17.90
$ 104.33 -> 104.33
$5.02 -> 5.02
72.5 -> 72.50
1188.400 -> 1188.40
39.71 -> 39.71
amount "transportation", category "$12.66" -> 12.66
amount "Healthcare", category "2,140.09" -> 2140.09

Reply with one JSON array and nothing else, one object per row in the order given:
[{"id": "<row id>", "amount": "<number>"}]
