---
date: 2026-12-22
image: hero.png
excerpt: 167 years open, now there's a computer-verified proof. I created an explanation of the Riemann Hypothesis with AI, for everyone without a math degree.
title: Understanding the Riemann Hypothesis
tags: tech, math, ai
translation: en
source_language: de
source_hash: 7527d634bfbfca03739519d031131fbde4020fe6787d213d70bf95016a955d74
translator: gpt-4o-2024-08-06
translate_date: 2026-12-22T15:24:34.508673+00:00
generated_by: simplified-translation-system
---

In November, the news came: There is a computer-verified proof of the Riemann Hypothesis. 167 years open, one of the seven Millennium Problems, a million-dollar prize. And the proof was developed with AI.

I studied math, but I couldn't (anymore) explain what the Riemann Hypothesis is about. So, it had to be understood anew.

A friend once told me that the best part of doing mathematics with AI is that you can ask as many questions as you want. You can ask the AI ten times because you didn't understand something, and it patiently explains it again and again. And even on the 11th time, you don't feel embarrassed… 😜

So, I built myself an explanation: [**The Riemann Hypothesis, Explained**](/riemann/).

![The mountain range of the zeta function, with Bruno on the critical line](hero.png)
*The mountain range of the zeta function. Bruno walks on the line around which everything revolves.*

## That was the goal

Nine short chapters, for curious people without a mathematics degree. School knowledge is enough.

- You start with a sum that never ends and yet has a result.
- Numbers become arrows, the function becomes a mountain range that you can rotate with the mouse.
- You see why there is only **one** continuation for this mountain range. And why ζ(−1) = −1/12 there, even though 1 + 2 + 3 + 4 + … should actually be infinitely large.
- In the end, you know what the hypothesis says about the zeros and what that has to do with prime numbers.

The proof itself is not explained on the page. Honestly, people haven't fully understood it yet.

## Proven, but not understood

This is the truly exciting part for me. The proof is written in [Lean](https://lean-lang.org/), a language in which a computer checks every step. The experts behind Lean say: It's correct. The Clay Institute says: Nice, but we'll decide on the prize money at the earliest in two years, and only when people have understood the proof.

A result that the computer confirms, but people haven't fully grasped yet. This isn't new in mathematics: It was similar with the [Four Color Theorem](https://de.wikipedia.org/wiki/Vier-Farben-Satz) in 1976. But it has never been about such a famous problem. In software, we've known this for a while: Code written by an AI that passes all tests but still isn't fully understood by anyone on the team.

What this means for a project:

1. **Verified is not understood.** Tests and proofs tell you *that* something is correct. You can only maintain and further develop it when someone knows *why*.
2. **Plan understanding as its own task.** The Clay Institute is taking at least two years. Your team also needs time to comprehend AI results, and that rarely appears in the project plan.
3. **Explaining is a tool, not marketing.** I understood more while building this page than by reading all the articles combined.

## On a personal note

I built the page together with Claude, about 2 hours of work. Levent Alpöge, who developed the proof, also works at Anthropic. That's also noted at the bottom of the page. I proofread the timeline myself. If you still find an error: Write to me.

For the days between the years: a mountain range, a bear, and a question that is 167 years old. Enjoy the hike. 😉