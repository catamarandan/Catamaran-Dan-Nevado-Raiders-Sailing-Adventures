# Learn Along With Me curriculum

The canonical curriculum is `content/learn-section-1.json` through `learn-section-22.json`: 32 bilingual lessons per section, 704 lessons and 2,112 practice questions. The matching `learn-header-visuals-*.json` collections contain the reviewed teaching figures and bilingual captions.

Edit the canonical JSON, then run:

```sh
python scripts/normalize_remaining_lessons.py
python scripts/check_learn_consistency.py
```

The renderer applies one shared template, stylesheet, interaction script, navigation sequence and curriculum index. It retains each lesson's graph, formula or diagram in the header. Desktop figures sit to the right; narrow screens stack them below the title.

The older `build_section*.py` files are initial authoring scripts. They contain historical text and must not overwrite the subsequently reviewed canonical records. Visual-only generators preserve the reviewed lesson text. Re-render after changing a figure collection.

The December 2026 review covered English lecture/application content and quiz keys throughout, bilingual structure and numbers, targeted Spanish corrections, and targeted authoritative-source checks. Repeated-answer feedback was replaced with reasoning. Corrections include the reef-accretion answer key, acoustic/refraction assumptions, sampling and causal-inference claims, invasive-species applications, and study context. Figures were reviewed for teaching value, language, mathematical assumptions, bounds and label collisions.

This is an editorial and technical review with targeted source validation. It is not independent expert certification of every scientific statement, exhaustive Spanish copyediting, or an assertion that every external reference is always reachable. Some reference servers restrict automated requests.

After publishing, compare the live deployment with the exact reviewed files:

```sh
python scripts/verify_live_curriculum.py --report /tmp/curriculum-live.json
```

This checks 707 public files: 704 lessons, the index and the two shared assets. Browser checks remain necessary for rendering, language choices, answer feedback and responsive layout. Structural checks alone do not prove scientific accuracy.
