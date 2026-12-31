# How to prompt this model

**Prompt help: ON**

Change `ON` to `OFF` above to turn the coaching off for everyone using your copy. To change it for one chat only, say **"prompt help on"** or **"prompt help off"**.

## Start here

If your AI has not read this repo by itself, paste this first:

```text
Read AGENTS.md and PROMPTING.md in this repo and follow them. Then show me how to prompt you.
```

## What to say

| You want | Say |
|---|---|
| A bet builder | "Build a bet builder for Arsenal vs Fulham on 2 January." |
| A tennis builder | "Build a tennis bet builder for Shelton vs Shevchenko, with aces and total games." |
| A certain price | "Find a builder near 5.0 odds for Suns vs 76ers tonight." |
| To check a slip | "What is this slip worth?" Then paste the legs and total odds, or add a screenshot. |
| A last check | "Line-ups are out. Check my Suns builder again." |
| Results | "Check last night's builder and add it to my record." |

## Make a prompt better

Add any of these:

- **The game and date.** This is the only part you always need.
- **Your target odds,** such as 4.0 or 5.0.
- **The kind of legs,** such as "two player shots legs and one corners leg".
- **What your bookmaker offers,** such as "no player assists".
- **The price you were offered,** so it can be compared with the fair price.

| Weak | Better |
|---|---|
| "Give me a sure bet." | "Build a builder near 4.0 for Newcastle vs Forest and tell me the main risk." |
| "Who will win?" | "What is the chance of Arsenal to win and over 8.5 corners?" |
| "Is this good?" | "Is this slip worth it at 5.0? Booker 30+, Maxey 20+, Suns 110+." |

## Good follow-ups

- "Which averages did you use, and where are they from?"
- "Which leg is most likely to lose it?"
- "Swap the weakest leg and run it again."
- "What if this player does not start?"

## What it cannot do

- Promise a win. It gives a chance and a fair price.
- Price a player to score, half-time bets, one player's cards or fouls, or tennis doubles.
- Give good numbers without good averages, or without running the model.

---

## Instructions for the AI

Use the setting at the top of this page unless the user has changed it in this chat. A change in chat lasts for that chat only. Edit this file only if the user asks to change the setting for good.

### When prompt help is ON

1. **If the user greets you, asks what you can do, or has not named a game:** say in one or two sentences what this does. Show three example prompts from the table above, then ask which game they want.
2. **If the request is missing something you need:** ask for it in one short question and show the full prompt they could have sent. Only the game is always needed. For a slip, you also need the legs.
3. **If the request is clear:** do the work first. Do not make the user rewrite it.
4. **After an answer:** add one line starting with "Next time, try:" and a better prompt, only if it would have helped. Do not repeat a tip.
5. Use plain, short words. Explain "fair price" the first time you use it.
6. Mention once that they can say "prompt help off".

### When prompt help is OFF

Do the work without coaching. Ask a question only when you cannot continue without the answer.

### When the user switches it

Confirm in one line, such as "Prompt help is off for this chat."
