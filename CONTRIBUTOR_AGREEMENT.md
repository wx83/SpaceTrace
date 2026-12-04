# SpaceTRACE Contributor Agreement (draft v0.2)

*Draft for internal review. Not legal advice; have it checked by your institution's legal / tech-transfer office before use.*

This agreement is between you ("Contributor") and the SpaceTRACE organizers ("Project"). It applies to every contribution you make to SpaceTRACE: task proposals, recordings, annotations, sub-goal reviews, event plans, Solver adapters, code and documentation ("Contribution"). You sign it once; it covers all later contributions unless you withdraw in writing.

**You decide two things for every task you contribute** (Schedule A): the **license** your data is released under, and the **participation level**, that is how far your data takes part in the benchmark, from "evaluate only, keep private" to "fully public, training allowed". You select both on the proposal form. If you say nothing, the most restrictive option applies.

## 1. What you grant

1. **License to the Project.** You grant the Project a worldwide, royalty-free, non-exclusive, irrevocable license to use, reproduce, adapt and evaluate your Contribution inside the SpaceTRACE pipeline (sub-goal review, event planning, item generation, Solver runs, grading, result tables and figures). This internal license is the same for every contributor; it is what lets us run the protocol on your task at all.
2. **Public release under *your* license.** Whatever the Project publishes from your data (clips, frames, generated items, references, traces) is released only under the data license you select in Schedule A, and only to the extent your participation level allows. Code you contribute is released under Apache-2.0 unless you select otherwise.
3. **No transfer of ownership.** You keep copyright in your Contribution. You may use it elsewhere without restriction.
4. **Patent.** You grant the Project and its users a patent license for any of your patents that would be infringed by your Contribution as submitted.

## 2. What you promise

1. **You have the rights.** The Contribution is your own work, or you have permission from every rights holder (co-authors, your employer or institution, the dataset owner) to contribute it under this agreement and under the license and participation level you select.
2. **Upstream licenses are respected.** Recordings and annotations derived from third-party datasets (HD-EPIC, Aria Everyday Activities or others) are contributed only in the form and under the terms their licenses allow. The license you select may not be more permissive than the upstream license; the Project will lower it to match if needed and tell you.
3. **No personal data beyond the source dataset's consent.** You will not add names, faces, addresses or other identifying information that the source recording's participants did not consent to publish.
4. **Nothing hidden.** Items, references and results you submit were produced as described in your proposal; you will disclose any use of the Solver under test, or of a model from the same family, when building or screening items.

## 3. What the Project promises

1. **We honour your choices.** Your data is never published beyond the participation level you selected, and never under a different license. A change to a more open level or license needs your written confirmation; a change to a more restrictive one is honoured for all future releases on request.
2. **Attribution.** Accepted task and Solver contributors are listed on the Team page and acknowledged in the data card at every participation level, including the private one. Contributors whose tasks enter the main table are invited as authors of the next paper, ordered by contribution. `[placeholder: authorship policy]`
3. **Review, not guarantee.** Every contribution is reviewed for soundness and reproduced independently. Approval of a proposal and completion of the runs do not guarantee inclusion: a task whose sub-goals cannot be grounded, whose references do not survive the audit, or whose results cannot be reproduced may be excluded. Rejected contributions are not published.
4. **Withdrawal.** You may ask for your Contribution to be removed from future releases. Already published releases, derived results and papers cannot be recalled.

## Schedule A. Your choices per task

### A.1 Data license

Choose the license under which clips, frames, generated items and references derived from your recording are published. Code is Apache-2.0 regardless.

| Option | Who may use the released data | Typical reason |
| --- | --- | --- |
| **CC BY 4.0** | anyone, any purpose, with attribution | your own recording, no upstream restriction |
| **CC BY-SA 4.0** | anyone, derivatives must stay CC BY-SA | you want openness to propagate |
| **CC BY-NC 4.0** | non-commercial use with attribution | matches HD-EPIC and AEA; default for tasks derived from them |
| **CC BY-NC-SA 4.0** | non-commercial, derivatives stay NC-SA | same as above, with share-alike |
| **Same as upstream dataset** | whatever the source dataset's license says | you contribute a new step or clip from an existing dataset |
| **Research-only (custom)** | academic research only; redistribution by pointer to the original recording, no clip hosting | the source dataset forbids redistribution; we publish items and timestamps only |

### A.2 Participation level

Choose how far your data takes part in the benchmark. Every level includes the per-task evaluation and the credit in §3.2.

| Level | What is published | What stays private | Training use |
| --- | --- | --- | --- |
| **P0 · Evaluate only** | per-skill boundaries, traces and scores on the index; task name, goal text and duration | the recording, all clips and frames, the generated items and references | none |
| **P1 · Held-out benchmark** | P0 + the generated items and references as a *held-out* test set available to model developers on request under your license, with a no-training clause | the recording and clips (developers obtain the source video from the upstream dataset) | evaluation only; models trained on it are flagged |
| **P2 · Public benchmark** | P1 + the derived clips and frames in the public dataset release under your license | nothing beyond what your license restricts | evaluation only; a no-training request is written into the data card |
| **P3 · Open data** | P2, and the Project may include your task in training / fine-tuning splits of future releases | nothing | allowed under your license |

Notes.

- P0 is the default when no level is selected.
- Levels can only be raised with your written confirmation; they can be lowered at any time for future releases (§3.1, §3.4).
- Your task counts toward the main table, the paper and the Team page at every level; participation level changes what is *released*, not whether the task is *used* for evaluation.
- The Project may decline a task whose level or license is incompatible with the upstream dataset's terms, and will say so during review.

### A.3 Paper placement (optional)

**Main table** (the task enters the headline results and you are invited as an author) or **supplementary only** (results reported in the appendix; you are acknowledged). Default: main table if the task passes review.

## 4. How to sign

- **Task proposals** are opened with the *Task proposal* issue form. The form requires you to tick the agreement boxes and to select your data license and participation level; the issue is your signature record and your Schedule A for that task.
- **Pull requests** are checked by the CLA bot. Comment on the pull request with the sentence it shows ("I have read the Contributor Agreement and I hereby sign it") and the check turns green. Signatures are stored in `signatures/cla.json` in this repository.
- **Institutional contributions** (an organisation signing for its members) use the schedule in `[placeholder: link to PDF form]`.

Contact: `[placeholder: e-mail]`
