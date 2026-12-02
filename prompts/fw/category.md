Task: set the "category" cell of each row. Touch nothing else.

The category depends only on the vendor. Do not read the old category cell at all: it may be a synonym, empty, padded with spaces, or a number. Find the row's vendor in this table and copy its category:

groceries: Whole Harvest Market, Corner Grocer, Fresh Fields, Daily Pantry
dining: Blue Fork Bistro, Taco Lane, Noodle House, Sunrise Diner
transport: Metro Transit, City Cab Co, Rapid Rail, Blue Line Scooters
utilities: Northside Power, Clearwater Utility, Fiber Net, Metro Gas
rent: Maple Court Apartments, Riverside Lofts, Oak Street Property
entertainment: Starlight Cinema, Vinyl Vault, Game Den, Riverside Theater
health: Greenleaf Pharmacy, Summit Dental, Wellness Clinic, Clear Vision Optics
office: Paper Trail Supply, Desk Depot, Print Hub, Cable Depot

The old category cell may hold a synonym. Each synonym already tells you the word to write:
Groceries, GROCERY, food shopping, supermarket -> groceries
Dining, restaurants, Food & Dining, eating out -> dining
Transport, transportation, Travel, commute -> transport
Utilities, bills, UTILITY, power/water -> utilities
Rent, housing, RENT, apartment -> rent
Entertainment, fun, leisure, Movies & Music -> entertainment
Health, medical, Healthcare, pharmacy -> health
Office, office supplies, work, Supplies -> office

The answer is always one of these eight words, all lower case: groceries, dining, transport, utilities, rent, entertainment, health, office.

Examples:
vendor "Fiber Net", category "bills" -> utilities
vendor "Game Den", category "" -> entertainment
vendor "Print Hub", category "  office" -> office
vendor "Riverside Lofts", category "52.10" -> rent

Do not copy the old category text, even when it is close (a capital letter, a plural, "supplies", "bills"). Look up the vendor and write the table word in lower case.

Reply with one JSON array and nothing else, one object per row in the order given:
[{"id": "<row id>", "category": "<one of the eight words>"}]
