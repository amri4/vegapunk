# OP Cards — ID Structure

## 1. Overview

Every card has an 8-character ID consisting of three sections:

"RRCCCCVV"

Section| Length| Description
"RR"| 2 characters| Rarity code
"CCCC"| 4 characters| Character code
"VV"| 2 characters| Variant / upgrade code

There are no separators between sections.

## 2. Rarity Code ("RR")

Identifies the card's rarity.

Code| Rarity
"01"| Common
"02"| Uncommon
"03"| Rare
"04"| Epic
"05"| Legendary
"06"| Mythical

Rarity is also stored separately in the card's JSON data.

## 3. Character Code ("CCCC")

Every character receives a permanent, unique 4-character Base-36 code.

Base-36 uses these 36 symbols:

"0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

Examples:

Character| Code
Luffy| "0001"
Zoro| "0002"
Nami| "0003"
Sanji| "0004"
Chopper| "0005"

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
Common Luffy, base| "01000100"
Rare Luffy, upgraded| "03000101"
Legendary Luffy, upgraded| "05000102"
Common Zoro, base| "01000200"

## 6. Important Rules

1. Every complete card ID must be unique.
2. Character codes are permanent.
3. Variant codes belong to individual characters.
4. Rarity is determined by the rarity section.
5. Upgrading a character may change its rarity.
6. Spawning selects a random character and one of its available variants.
7. The rarity code must match the actual rarity of the selected variant.

## 7. ID Decoding

Example: "05000102"

- "05" → Legendary
- "0001" → Luffy
- "02" → Luffy's second upgrade variant

**Final format: "RRCCCCVV"**