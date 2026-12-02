You are given rows that have no id. They are not transactions: they are a repeated header line, a TOTAL line, a line of dashes, or an empty line.

Do not copy them. For each row, write the object {"id": "", "drop": true}.

Your whole reply is one JSON array with one such object per row and nothing else.
Two rows in means this exact reply: [{"id": "", "drop": true}, {"id": "", "drop": true}]
