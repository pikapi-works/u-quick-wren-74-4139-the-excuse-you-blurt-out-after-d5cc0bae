# Strategy note — The Excuse You Blurt Out After Wiping Production

## The brief

One line: the excuse that comes out of your mouth in the first second
after you realise you wiped production. Judged on the line itself — it
has to sound blurted, not composed.

## Approach

- **Open with the sales pitch.** "Good news:" is what a panicking
  brain reaches for first — reframe before anyone can react. It is
  also instantly recognisable to anyone who has ever broken something
  in a standup.
- **Make the disaster technically true.** "I just freed up a lot of
  storage" is not a lie, which is what makes it an excuse rather than
  a confession — and what makes it funny. The data is gone; the disk
  really is emptier.
- **Smuggle the casualties in as a perk.** "and everyone's Friday is
  now a team-building exercise" delivers the actual news (the team
  will be restoring from backup all day) in the language of an HR
  announcement. The gap between the euphemism and the reality is the
  whole joke.
- **One breath.** Two clauses, one comma, no full stop until the end:
  it reads at the speed of someone talking before they think.

## The program

`main.py` is deterministic: it joins the good-news framing and the
casualty report and writes the line to `/output/entry.txt`. No
network, no clock, no randomness — the same bytes on every run.
