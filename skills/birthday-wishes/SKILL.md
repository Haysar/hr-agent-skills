---
name: birthday-wishes
description: "Writes warm, specific, personalised birthday messages for colleagues, ready to post in the company chat channel, optionally with an animated birthday GIF. Celebrates the person's role, contributions and character without ever mentioning or hinting at their age. Use when someone asks for a birthday message, birthday wish, birthday post or greeting for a colleague or employee, says 'it's [name]'s birthday', or the HR system flags an upcoming birthday."
license: MIT
metadata:
  author: Andy Lein
  version: "0.1"
---

# Birthday Wishes

Writes birthday messages that make a colleague feel seen: specific, warm, playful and sincere. They are posted publicly to the whole company, so they celebrate the person as a valued contributor, never generically.

## Step 0: Locale

Read `references/locales.md` and determine country and output language before anything else.

## Step 1: Company setup (first use)

Ask once and reuse for the rest of the conversation (or save it as a company profile if the user wants, using `references/company-profile-template.md`):
1. Company name and what employees call themselves, if anything
2. Working language for company-wide messages
3. Where the message is posted (e.g. company-wide chat channel) and how people are mentioned there (e.g. `@Name`)
4. Default sender (e.g. the CEO's first name, "Your [COMPANY NAME] team")
5. Anything about the culture the message should respect (e.g. flat hierarchy, informal tone)

## Step 2: Gather facts about the person

Ask only for what the user hasn't already given:
1. **Preferred first name** and **role**
2. **Team**
3. **Tenure** (approximate is fine: "about 3 years", "nearly from the start", "6 months")
4. **2 to 3 strengths or qualities** colleagues would recognise (e.g. "calm under pressure", "always asks the right question")
5. **A recent achievement or contribution** worth highlighting
6. **A fun personal detail** the sender wants to include (optional)
7. **Who signs** (default from Step 1)

At minimum you need a couple of personal qualities. The rest enriches the message.

**Privacy rule:** do not ask for, accept or use a date of birth, birth year or age. If the user provides one, ignore it and don't repeat it. Never connect to an employee database just to look up birthdays; ask the user instead.

## Step 3: Write the message

Follow the five-beat arc and the style guide in `references/message-style.md`: celebration opening, appreciation, character, a tailored wish, warm send-off. Target 150 to 250 words, 5 to 10 emojis.

## Step 4: Birthday GIF (optional)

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
