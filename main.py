import os

# Explain your job to grandma, one sentence, 25 words max.
#
# Tournament notes, from the comedy-writer and
# one-liner-tournament skills:
# - Genuinely explain first: a cloud engineer really does
#   look after other people's computers, so grandma gets
#   the true job before she gets the laugh.
# - Relatable translation: renting out rooms in a house
#   she will never visit turns servers into something
#   with a front door, tenants, and a landlord.
# - The turn is the landlord who is also the plumber,
#   because every modern job quietly includes fixing
#   things at 3 a.m. that nobody admits to breaking.
# - Plain words only, tight phrasing, one sentence,
#   well under the 25-word gate with room to breathe.

LINE = (
    "Grandma, I rent rooms in a computer house nobody visits, "
    "and when the plumbing breaks at 3 a.m., I am also the plumber."
)



# Revision: landlord-plumber turn kept for grandma.
# Second pass: one sentence, plain words, under the gate.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


main()
