# Live Website Demo Kit (Hermes) — DRAFT

The prospect gives a brand description. You tell Hermes from your phone. Hermes asks before it writes anything. When it's done, the site shows on the big screen.

## One-time setup (hub computer)

1. Open **Terminal**
2. `mkdir $HOME\Documents\demo-builds`
3. `cd $HOME\Documents\demo-builds`
4. `python -m http.server 8080`
5. Leave that window open.

## Before each demo

1. Open a **second Terminal**
2. `cd $HOME\Documents\demo-builds`
3. `mkdir <prospect-name>` (example: `mkdir joes-plumbing`)
4. `cd <prospect-name>`
5. `hermes`
6. On the big screen, open the browser to **localhost:8080/<prospect-name>/** and leave it there.

## What you send Hermes (fill in the brackets)

```
Build a one-page website in this folder for [BUSINESS NAME].

Brand description: [WHAT THE PROSPECT TOLD YOU — who they are, what they sell, who they sell to, the feel they want, colours if any]

Rules:
- One file: index.html, with the CSS inside it. No other files.
- Sections: header with name and a one-line promise, services (3), about, a "Sample review" section clearly labelled as a sample, contact with a "Book a call" button.
- Mobile-friendly.
- Use the brand colours. If none are given, pick two that fit the description.
- Before you create or change any file, show me what you will do and ask me to confirm. Do not write anything until I say yes.
```

## The demo

1. Prospect describes their brand. Type or say it into the prompt above on your phone.
2. Hermes shows its plan and asks to confirm. **Turn the phone to the prospect:** "Nothing gets built or changed without my OK."
3. Confirm.
4. When Hermes says it's done, press **F5** on the big screen. The site is there.
5. Ask the prospect for one change ("make it darker", "add a phone number"). Tell Hermes. It asks again. Confirm. **F5.**

## What you say (talk track)

1. "Tell me about your business like you'd tell a new customer."
2. "Watch — I'm sending that to my AI agent right now."
3. "See this? It asks me first. Nothing changes on your site without a human saying yes."
4. "That's a first draft in a few minutes. My $499 setup turns this into your real site, connected to bookings and follow-up."

## Safety

- Demo sites live only in `demo-builds`. Never point Hermes at a real client or Axiom site during a demo.
- The "Sample review" stays labelled as a sample. No made-up reviews shown as real.
- After the demo: copy the folder to a USB or Drive if the prospect wants it, then close Hermes.
