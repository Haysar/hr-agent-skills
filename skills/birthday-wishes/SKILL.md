---
name: birthday-wishes
description: "Writes warm, specific, personalised birthday messages for colleagues, ready to post in the company chat channel, optionally with an animated birthday GIF. Celebrates the person's role, contributions and character without ever mentioning or hinting at their age. Use when someone asks for a birthday message, birthday wish, birthday post or greeting for a colleague or employee, says 'it's [name]'s birthday', or the HR system flags an upcoming birthday."
license: MIT
metadata:
  author: Andy Lein
  version: "0.2"
---

# Birthday Wishes

Writes birthday messages that make a colleague feel seen: specific, warm, playful and sincere. They are posted publicly to the whole company, so they celebrate the person as a valued contributor, never generically.

## Step 0: Locale

Read `references/locales.md` and determine country and output language before anything else.

## Step 1: Ask once, in one message

Ask everything that is still missing in **one short message**, never in several rounds. Skip anything the user already said.

**About the person** (needed for a good message):
1. Preferred first name and role
2. Team and roughly how long they have been with the company ("about 3 years", "6 months")
3. 2 to 3 strengths or qualities colleagues would recognise (e.g. "calm under pressure")
4. One recent achievement or contribution worth highlighting
5. Optional: a fun personal detail (a hobby, a running joke the whole team knows)

**About the setup** (first use only, then reuse for the rest of the conversation):
6. Who signs (e.g. the CEO's first name, "Your [COMPANY NAME] team")
7. Language of the message, and the mention format in the channel (e.g. `@Name`)
8. Optional: company name and anything about the culture to respect (e.g. informal tone, flat hierarchy)

If the user wants to keep the setup for later, save it using `references/company-profile-template.md`.

**Minimum to write:** first name, role and at least one specific quality or contribution. If the user can't give more, write with what you have and use `[SENDER]` for the signature. If even one specific quality is missing, ask for it once: a birthday message without anything specific is exactly what this skill exists to avoid.

**Privacy rule:** do not ask for, accept or use a date of birth, birth year or age. If the user provides one, ignore it and don't repeat it. Never connect to an employee database or HR system to look up birthdays or personal data; ask the user instead.

## Step 2: Write the message

Follow the five-beat arc and the style guide in `references/message-style.md`: celebration opening, appreciation, character, a tailored wish, warm send-off. Target 150 to 250 words, 5 to 10 emojis.

Then run the natural writing check in `references/natural-writing.md` on the draft and fix every hit before returning it. The message must sound like a colleague wrote it, not a chatbot. Emojis (5 to 10) and an optional real quote are part of this format and stay.

## Step 3: Birthday GIF (optional)

Offer a personalised animated GIF to post alongside the message. If the environment can run Python, use `scripts/create_birthday_gif.py` (see `references/gif.md`). Otherwise, skip the GIF and say so in one line.

## Critical rules

1. **Never mention age**, birth year or anything age-derived, directly or indirectly. No "Happy 35th", no "entering your 40s", no "a milestone year".
2. **No generic filler.** Every sentence must be specific to this person. If it could apply to anyone, rewrite or cut it.
3. **Vary every message.** Don't reuse an opening, flow, quote or closing.
4. **Mention the person** in the opening line, in the channel's mention format.
5. **Public-appropriate.** No inside jokes that exclude others, nothing that could embarrass.
6. **Peer celebration.** Celebrate the person as a valued contributor, regardless of title or seniority.
7. **No em-dashes.** Use a comma, colon, period or parentheses instead.

## Output

1. **The message** as plain text, ready to paste into the chat channel. No code block, no headings.
2. **The GIF**, if generated, ready to upload with the message.
3. One line offering the GIF if it wasn't requested, and one line listing anything you assumed (e.g. `[SENDER]`).
