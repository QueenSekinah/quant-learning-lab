# 📓 Learning Journal

Once a week (e.g. Sunday evening, 10–15 minutes), create a file `YYYY-Www.md` from the [template](TEMPLATE.md).

**Why?**
- You see in black and white how much you have achieved. That helps enormously when motivation dips.
- You recognize patterns: which topics take unexpectedly long? Where are you stagnating (e.g. your mental math score)?
- Before interviews, the journal is your treasure trove for behavioral questions ("Tell me about a problem you were stuck on for a long time …").

**In addition:** after every real interview, a short **postmortem** (`YYYY-MM-DD_firm.md`):
the questions asked, what went well, what didn't, what you are training now.

```
journal/
├── README.md
├── TEMPLATE.md
├── YYYY-Www.md              ← one file per week, e.g. week 01, 02, …
└── YYYY-MM-DD_firm_x.md     ← interview postmortem
```

> 🔒 **Privacy:** your entries stay **local** by default – the repo's [`.gitignore`](../.gitignore) ignores everything in
> `journal/` except this README and the template. That matters if your fork is public: interview postmortems can contain
> confidential interview questions (many firms ask you not to share them) and personal details.
> If you want to version your journal anyway, use a **private** repository.
