"""Question bank: (question, correct, wrong, wrong, wrong, hint)."""

NAMES = {1: "Binary Hunt", 2: "Python Logic", 3: "SQL Vault",
         4: "Encryption Lab", 5: "Algorithm Maze", 6: "Final Mystery"}

QUESTIONS = {
1: [("Convert binary 1010 to decimal.", "10", "8", "12", "5", "8 + 2"),
    ("Convert binary 1100 to decimal.", "12", "10", "14", "6", "8 + 4"),
    ("Convert binary 1111 to decimal.", "15", "16", "14", "8", "8+4+2+1"),
    ("Convert binary 10001 to decimal.", "17", "16", "18", "9", "16 + 1"),
    ("Convert binary 101101 to decimal.", "45", "43", "53", "37", "32+8+4+1")],
2: [("Output of print(5 + 3 * 2)?", "11", "16", "13", "10", "Multiply first"),
    ("Output of print(17 // 5)?", "3", "3.4", "2", "4", "Floor division"),
    ("Output of print(2 ** 3 ** 2)?", "512", "64", "12", "36", "** works right to left"),
    ("Which data type is immutable?", "tuple", "list", "dict", "set", "Uses ()"),
    ("Which keyword defines a function?", "def", "func", "define", "lambda def", "Three letters"),
    ("Output of print('python'[1:4])?", "yth", "pyt", "ytho", "tho", "Index starts at 0"),
    ("Output of print(len({'a': 1, 'b': 2, 'a': 3}))?", "2", "3", "1", "Error", "Keys are unique"),
    ("Which block always runs after try?", "finally", "else", "except", "raise", "The last word")],
3: [("Which command reads data from a table?", "SELECT", "GET", "OPEN", "SHOW DATA", "DQL"),
    ("Which clause filters rows?", "WHERE", "ORDER BY", "GROUP BY", "FROM", "A condition"),
    ("Which command removes a table completely?", "DROP", "DELETE", "REMOVE", "TRUNCATE", "Structure goes too"),
    ("Which clause filters groups?", "HAVING", "WHERE", "LIMIT", "DISTINCT", "Used after GROUP BY"),
    ("Which function counts all rows?", "COUNT(*)", "SUM(*)", "TOTAL()", "MAX(*)", "Counting"),
    ("Which key uniquely identifies a row?", "Primary key", "Foreign key", "Alternate name", "Index card", "Never NULL"),
    ("Which pattern finds names starting with A?", "LIKE 'A%'", "LIKE '%A'", "LIKE 'A_'", "= 'A*'", "% means any length"),
    ("Which command changes existing rows?", "UPDATE", "ALTER", "INSERT", "MODIFY ROW", "Used with SET")],
4: [("Caesar shift 3: decode KHOOR.", "HELLO", "JGNNQ", "HELPS", "GDKKN", "Go back 3 letters"),
    ("Caesar shift 1: encode CODE.", "DPEF", "BNCD", "EQFG", "DODE", "Next letter"),
    ("Reverse cipher: decode ATAD.", "DATA", "DATE", "ADAT", "TADA", "Read backwards"),
    ("If A=1, B=2, what word is 2-9-20?", "BIT", "BAT", "BUT", "CAT", "9 is I"),
    ("ord('A') is 65. What is chr(68)?", "D", "C", "E", "F", "Count from A")],
5: [("Maximum comparisons in binary search of 16 sorted items?", "5", "16", "8", "2", "Halve until none remain"),
    ("Which structure is Last In, First Out?", "Stack", "Queue", "Dictionary", "Tuple", "A pile of plates"),
    ("Which structure is First In, First Out?", "Queue", "Stack", "Set", "String", "A ticket line"),
    ("After one bubble sort pass on [5,1,4,2]?", "[1,4,2,5]", "[1,2,4,5]", "[1,5,4,2]", "[5,4,2,1]", "Largest moves to the end"),
    ("s=0; for i in range(1,5): s+=i. What is s?", "10", "15", "5", "4", "5 is excluded")],
}

CLUES = {1: "The culprit's badge number ends in 1 when written in binary.",
         2: "The script was run from a Linux machine.",
         3: "The culprit knows SQL.",
         4: "The break-in happened during the night shift.",
         5: "A blue keycard opened the server room."}

SUSPECTS = """Name  | Badge | OS      | SQL | Shift | Keycard
Dev   | 12    | Linux   | Yes | Night | Blue
Arjun | 7     | Windows | Yes | Night | Blue
Kabir | 9     | Linux   | No  | Night | Blue
Zoya  | 11    | Linux   | Yes | Day   | Blue
Rohan | 5     | Linux   | Yes | Night | Red
Meera | 13    | Linux   | Yes | Night | Blue"""
CULPRIT = "Meera"
