# Saudi League Game Decoder

A Python tool that decodes a 16-bit integer to extract detailed information about a Saudi football match, including teams, stadium, competition, and referee details.

## Features
- Bitwise Decoding: Efficiently extracts data using bit shifting and masking.
- Arabic Support: Handles Right-to-Left (RTL) text rendering and character shaping for the terminal.
- Validation: Prevents invalid inputs and checks if a team is incorrectly matched against itself.
- Format Flexibility: Accepts inputs in both Decimal and Hexadecimal (e.g., 0xFFFF).

## Bit Field Mapping (16-bit)
The match information is packed into 16 bits as follows:

| Bits | Length | Property | Description |
| :--- | :--- | :--- | :--- |
| 0-4 | 5 bits | Team1 | Index of the first team (0-31) |
| 5-9 | 5 bits | Team2 | Index of the second team (0-31) |
| 10-11 | 2 bits | Status | Match result (Draw, Win 1, Win 2, etc.) |
| 12 | 1 bit | Stadium | Home vs Away stadium |
| 13-14 | 2 bits | Competition | Tournament type (League, King's Cup, etc.) |
| 15 | 1 bit | Referee | Local vs Foreign referee |

## How to Run

### 1. Requirements
Install the necessary libraries for Arabic text rendering:
pip install arabic-reshaper python-bidi

### 2. Execution
Run the script using Python:
python football.py

### 3. Usage
When prompted, enter a game number.
- Decimal Example: 10
- Hex Example: 0x4A2B
- The script will display the full match details in correctly formatted Arabic.

## Data Structures
The project uses several arrays to map IDs to readable names:
- SaudiLeagueClubsArray: List of 18 Saudi Pro League clubs.
- GameStatusArray: Possible match outcomes.
- CompetitionArray: Different Saudi football tournaments.
- StaduimArray & RefereeArray: Binary classification for locations and officials.

## Error Handling
- Invalid Input: Catches non-numeric entries (ValueError).
- Index Errors: Prevents crashes if a bit pattern points to an index outside the array length.
- Logic Check: The SameTeam() function ensures a game cannot be played between the same club.
