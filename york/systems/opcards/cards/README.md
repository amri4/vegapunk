# OP Cards — ID Structure

## 1. Overview

Every card has an 8-character ID consisting of three sections:

"RCCCVV"

Section| Length| Description
"R"| 1 characters| Rarity code
"CCC"| 3 characters| Character code
"VV"| 2 characters| Variant / upgrade code

There are no separators between sections.

## 2. Rarity Code ("R")

Identifies the card's rarity.

Code| Rarity
"1"| Common
"2"| Uncommon
"3"| Rare
"4"| Epic
"5"| Legendary
"6"| Mythical

Rarity is also stored separately in the card's JSON data.

## 3. Character Code ("CCC")

Every character receives a permanent, unique 3-character Base-36 code.

Base-36 uses these 36 symbols:

"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

Examples:

Character| Code
Luffy| "001"
Zoro| "002"
Nami| "003"
Sanji| "004"
Chopper| "005"

Rules:

- Each character has exactly one character code.
- A character keeps the same code across all rarities and variants.
- Different characters must never share a code.

## 4. Variant Code ("VV")

Identifies a particular version or upgrade of a character.

Variants use 2-character Base-36 codes.

Examples:

Variant| Code
Base character| "00"
First upgrade| "01"
Second upgrade| "02"
Third upgrade| "03"

Rules:

- Each character has its own available variants.
- Different characters can have different numbers of variants.
- Variant codes must be unique within the same character.
- Once assigned, a variant code must never be reused for another version.
- Variant "00" represents the base version.

## 5. Complete ID Examples

Card| ID
Common Luffy, base| "100100"
Rare Luffy, upgraded| "300101"
Legendary Luffy, upgraded| "500102"
Common Zoro, base| "100200"

## 6. Important Rules

1. Every complete card ID must be unique.
2. Character codes are permanent.
3. Variant codes belong to individual characters.
4. Rarity is determined by the rarity section.
5. Upgrading a character may change its rarity.
6. Spawning selects a random character and one of its available variants.
7. The rarity code must match the actual rarity of the selected variant.

## 7. ID Decoding

Example: "500102"

- "5" → Legendary
- "001" → Luffy
- "02" → Luffy's second upgrade variant

**Final format: "RCCCVV"**