---
title: "My text-to-SQL bot said 22. The real answer was 6,248."
date: 2026-12-01
tags: [AI, Data Engineering]
summary: "A local LLM passed every counting test, then miscounted the first time I asked for a list. What went wrong, the fix, and the rule I follow now: the model translates, the database counts."
thumb: "22 → 6,248"
featured: false
draft: false
---

I built a chatbot that answers questions about a bank's customer database in plain English. A local model, `qwen2.5-coder:7b` on Ollama, turns the question into SQL. SQLite runs the query, and the model turns the result back into a sentence. ([How the whole bot works](/projects/bank-text-to-sql-bot/).)

The first version passed 8 of 8 counting questions against my answer key. I was ready to call it done. Then I asked it something slightly different.

## The question that broke it

> Show me the customers with a personal loan.

The bot answered: "There are **22** customers with a personal loan."

The real number is 6,248. The counting question "How many customers have a personal loan?" had already returned 6,248 correctly, so the model could write the right SQL. Something else was producing 22.

## What was actually happening

A list question returns thousands of rows. I wasn't going to send 6,248 rows to a 7B model, so Python passed it a 20-row sample and asked it to describe the result.

The model did what language models do with a short list: it counted what it could see and stated a number with total confidence. Nothing in the pipeline checked that number, because it never came from the database.

The same answer had a second problem. The sample rows went to the model unmasked, and the reply showed a full account number, `3410529190`. The data is synthetic, but in a real bank that's a leak.

## The fix

Three changes, all in Python rather than in the prompt:

1. **The database counts the full result.** Python wraps the model's query as `SELECT COUNT(*) FROM (<query>)` and runs it, so the total comes from every matching row.
2. **The model is handed that number.** The prompt tells it to use the total it's given and never count rows itself.
3. **Masking happens before the model sees anything.** Last names, emails and account numbers are masked on the way in, so they can't come back out.

| | Before | After |
| --- | --- | --- |
| Answer | "There are **22** customers" | "There are **6248** customers" |
| Who counted | The LLM, from a 20-row sample | The database, all rows |
| Account number shown | `3410529190` | `******9190` |

After the fix the bot scores 8/8 on the counting test and 3/3 on a new privacy test: list questions that must return the correct total with no private data in the answer.

## What I took from it

**Passing tests only cover the questions you thought to ask.** All 8 counting questions had the same shape, and the first question with a different shape found the bug. That's why the privacy test I added uses list questions, not more counting ones.

**A language model shouldn't be the source of a number.** It's good at turning English into SQL and SQL results into English. It isn't a calculator, and it won't tell you when it's guessing. If a number matters, it comes from the database, and the model's job is to repeat it.

**Guardrails belong in code, not in the prompt.** "Please don't count" in a prompt is a request. `SELECT COUNT(*)` is a guarantee. The same goes for privacy: masking before the model sees the data works no matter what the model decides to do.

The code is on [GitHub](https://github.com/arjunreddy91100/bank-text-to-sql-bot).
