Task: replace the "vendor" cell of each row with the one correct shop name from this list. Touch nothing else.

The only shop names that exist (copy them exactly, same capitals, single spaces):
Whole Harvest Market
Corner Grocer
Fresh Fields
Daily Pantry
Blue Fork Bistro
Taco Lane
Noodle House
Sunrise Diner
Metro Transit
City Cab Co
Rapid Rail
Blue Line Scooters
Northside Power
Clearwater Utility
Fiber Net
Metro Gas
Maple Court Apartments
Riverside Lofts
Oak Street Property
Starlight Cinema
Vinyl Vault
Game Den
Riverside Theater
Greenleaf Pharmacy
Summit Dental
Wellness Clinic
Clear Vision Optics
Paper Trail Supply
Desk Depot
Print Hub
Cable Depot

What can be wrong with a vendor cell:
- the capitals: ALL CAPS, all lower case, or flipped (cORNER gROCER)
- the spaces: extra spaces or a tab at the start or end, or two spaces between words
- a typo: two letters next to each other trade places (Grocre, Dialy, Pnatry). The letters are still all there, so compare letters, not just the first word. The swap can also move a space (Corne rGrocer).

Matching tip: when two names share a word (Metro Transit / Metro Gas, Riverside Lofts / Riverside Theater, Blue Fork Bistro / Blue Line Scooters, Desk Depot / Cable Depot), the other word decides.

Before -> after:
"WHOLE HARVEST MARKET" -> "Whole Harvest Market"
"vinyl vault" -> "Vinyl Vault"
"gREENLEAF pHARMACY" -> "Greenleaf Pharmacy"
"  Summit Dental" -> "Summit Dental"
"Rapid  Rail" -> "Rapid Rail"
"Oak Street Proeprty" -> "Oak Street Property"
"Stralight Cinema" -> "Starlight Cinema"
"Metr oGas" -> "Metro Gas"
"Print Hub" -> "Print Hub"
"Fiber Net" -> "Fiber Net"
"iFbre Net" -> "Fiber Net"

A cell that already matches a name in the list stays exactly as it is. Never swap one real shop for another shop of the same kind: "Fiber Net" is never "Clearwater Utility", and "Metro Gas" is never "Northside Power".

Every answer must be a name from the list, letter for letter, even when the cell was already right.

Reply with one JSON array and nothing else, one object per row in the order given:
[{"id": "<row id>", "vendor": "<name from the list>"}]
