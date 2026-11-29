# Item times — estimation prompt, version B (2026-11-16)

Changes from v1 (`benchmark_times.md`): (1) the quantity is defined in full, from picking the item
up to it being accepted as done; (2) the coder lists the stages of work with minutes each and sums
them. Source descriptions are still read from `benchmark_times.md`. Tested on the Set A validation
items only (`calibration/`).

## Prompt

```
You are estimating how long people take to do individual pieces of work.
For each item you get a one-line description of where it comes from and the
item's full text: what the worker is given and asked to do.

Estimate the hands-on working time, in minutes, for one experienced
professional in this kind of work, without AI, to take the item from first
picking it up to the point where it is accepted as done (it passes the
check or review described).

Count everything the worker does on the item:
  - reading and understanding the request
  - getting set up: opening the files or system, finding the relevant
    material, reproducing the problem
  - investigating, including approaches that turn out not to work
  - doing the work
  - checking it: testing, proofreading, comparing against the requirements
  - writing it up or handing it over, and fixing what the check or a
    reviewer sends back
Don't count time waiting for other people or for machines, or time spent
on other work. Assume the worker already knows the tools and the setting
(the codebase, system or kind of document) as someone who works with them
regularly would.

Work through each item in this order:
1. List the stages this item needs, a few words each, with minutes for
   each. Think about what the worker would really have to do from start to
   accepted, not only the final change or answer. Leave out stages the
   item does not need; add any that are missing from the list above.
2. Add the stages up. The sum is your estimate.
3. Give a range (low, high) you are fairly confident contains the time.

Judge from the item text only. Don't consider how hard the item is for AI.

Output, per item:
{"item_id": "...", "stages": [{"stage": "...", "min": 0}], "estimate_min": 0, "low_min": 0, "high_min": 0}
```
