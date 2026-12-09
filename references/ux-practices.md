# UI/UX Best Practices and Evidence

Use this reference for a targeted evidence lookup when a design decision is contested, an audit needs a defensible criterion, or an unfamiliar or high-impact flow needs a reliable pattern. Read only the relevant section. For routine styling, implementation, and QA, use the skill's existing design and interaction references when they already cover the task.

| Need | Section |
| --- | --- |
| Understand user needs, validate navigation, or choose a research method | [User research and information architecture](#user-research-and-information-architecture) |
| Diagnose friction or decide what to fix first | [Heuristic review and prioritization](#heuristic-review-and-prioritization) |
| Verify contrast, reflow, focus, target size, or another standard | [WCAG 2.2 reference](#wcag-22-reference) |
| Choose keyboard, modal, and responsive behavior | [Responsive layout and keyboard interaction](#responsive-layout-and-keyboard-interaction) |
| Design errors, retries, irreversible actions, or consent | [Forms, feedback, and recovery](#forms-feedback-and-recovery) and [Ethical design and user agency](#ethical-design-and-user-agency) |
| Verify speed or measure a design change | [Performance](#performance) and [Measuring design outcomes](#measuring-design-outcomes) |

## User research and information architecture

Start with the decision the evidence will inform. Record who performs the task, the conditions they face, what success looks like, and which assumptions could change the design. Label stakeholder input, observed behavior, and hypotheses separately. Recruit across relevant workflows, access needs, devices, and experience levels. Use iterative qualitative rounds for diagnosis and plan sample sizes separately for statistical comparisons. [GOV.UK Service Manual on planning research](https://www.gov.uk/service-manual/user-research/plan-user-research-for-your-service)

| Question | Method and how to apply it |
| --- | --- |
| How does the work happen today? | Interview or observe users doing recent real work. Ask for a concrete example and note handoffs, workarounds, and conditions of use. [GOV.UK contextual research](https://www.gov.uk/service-manual/user-research/contextual-research-and-observation) |
| How do users group or name the content? | Use an open card sort with representative items to generate grouping and naming candidates. Compare recurring patterns and disagreements across roles. [NN/G on card sorting and tree testing](https://www.nngroup.com/articles/card-sorting-tree-testing-differences/) |
| Can users find critical items in the proposed hierarchy? | Use a tree test with scenario wording that avoids giving away menu labels. Watch for wrong first branches and backtracking. Test navigation in the interface too when visual hierarchy, search, or alternate routes matter. [NN/G on tree testing](https://www.nngroup.com/articles/tree-testing/) |
| Can users finish the flow? | Give realistic tasks with an observable endpoint. Let participants choose their path before prompting. Record completion, hesitation, wrong turns, and recovery. [GOV.UK moderated usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing) |
| Where are live users struggling? | Compare analytics, search terms, support cases, and research observations. Check whether a dropped step is a tracking gap, successful exit, or actual abandonment. [GOV.UK performance metrics](https://www.gov.uk/service-manual/measuring-success/how-to-set-performance-metrics-for-your-service) |

## Heuristic review and prioritization

Trace a realistic task from entry through feedback and recovery. Use the following prompts to identify likely problems for testing. [Nielsen's usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)

- Can the user tell what happened, what is pending, and what to do next? Check whether labels match the user's vocabulary.
- Can the user back out or correct a mistake? Place prevention where it matters and provide a recovery path when prevention fails.
- Do the same actions behave consistently? Put relevant options and context where the user needs them to reduce memory demands.
- Can occasional users discover the main path and frequent users repeat it efficiently? Remove competing information and provide contextual help where the task needs it.

For each issue, capture the task, route or component, viewport or device, state, observed behavior, user impact, and smallest effective change. Prioritize using the consequence, repeatability, affected users, and ability to recover. Mark a predicted risk as a hypothesis and identify the check that could confirm it.

## WCAG 2.2 reference

For a WCAG 2.2 Level AA target, evaluate every applicable Level A and AA criterion across full pages and complete user processes. This table is a lookup for common interface changes. Consult the normative text and its exceptions before making a conformance claim. [WCAG 2.2 conformance](https://www.w3.org/TR/WCAG22/#conformance) · [WAI quick reference](https://www.w3.org/WAI/WCAG22/quickref/)

| Check | Threshold or condition |
| --- | --- |
| Text contrast, 1.4.3 AA | At least **4.5:1** for ordinary text and **3:1** for large-scale text (generally at least 18 pt regular or 14 pt bold under the WCAG definition). Incidental text and text in a logo or brand name are exempt. Measure against the actual rendered background across relevant themes and states. [WAI contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum) |
| Non-text contrast, 1.4.11 AA | At least **3:1** against adjacent colors for visuals needed to identify a control or its state and for graphics needed to understand content. Exceptions include inactive or unmodified browser-styled controls and essential graphic presentations. [WAI non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) |
| Meaning conveyed by color, 1.4.1 A | Give color-coded actions, states, categories, or errors another perceivable visual cue, such as a label, underline, or identifiable shape. [WCAG use of color](https://www.w3.org/TR/WCAG22/#use-of-color) |
| Resize, reflow, and text spacing, 1.4.4, 1.4.10, 1.4.12 AA | Check text resize to **200%**, excluding captions and images of text for 1.4.4. Verify the vertical flow at **320 CSS px** wide and horizontally scrolling content at **256 CSS px** high without loss or two-axis scrolling, except where a particular region requires two dimensions for use or meaning. Verify content and functions survive user overrides of **1.5× line height**, **2× spacing after paragraphs**, **0.12× letter spacing**, and **0.16× word spacing**, relative to font size and where the language and script use those properties. [WCAG resize text](https://www.w3.org/TR/WCAG22/#resize-text) · [WAI reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) · [WAI text spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html) |
| Visible and unobscured focus, 2.4.7 and 2.4.11 AA | Provide a visible keyboard focus indicator and verify author-created content does not completely cover the focused control, including behind sticky bars or overlays. Aim to keep the entire control visible. The enhanced unobscured-focus criterion, 2.4.12, is AAA. [WCAG focus visible](https://www.w3.org/TR/WCAG22/#focus-visible) · [WAI focus not obscured](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) |
| Pointer target size, 2.5.8 AA | Target at least **24 × 24 CSS px**. An undersized target can meet the spacing exception when a **24 CSS px diameter** circle at the center of its bounding box intersects neither another target nor another undersized target's circle. Other exceptions cover an equivalent qualifying control on the same page, inline targets constrained by text, unmodified browser-controlled sizing, and essential or legally required presentation. **44 × 44 CSS px** is the enhanced 2.5.5 AAA threshold, with its own exceptions, and a practical touch design goal when space permits. Measure the actual hit area. [WAI minimum target size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum) · [WAI enhanced target size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html) |
| Drag alternative, 2.5.7 AA | Provide a way to perform the same operation with a single pointer without dragging, such as a move menu or step buttons. Exceptions apply when dragging is essential or the browser supplies the behavior and the author leaves it unmodified. Check keyboard access separately. [WAI dragging movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html) |
| Repeated input, 3.3.7 A | Make information previously entered or provided within the same process selectable or prefilled when needed again. Exceptions apply when re-entry is essential, needed for security, or the previous information is no longer valid. [WCAG redundant entry](https://www.w3.org/TR/WCAG22/#redundant-entry) |
| Authentication, 3.3.8 AA | Avoid depending on memory or puzzles at any authentication step. The criterion permits a method without the cognitive test, assistance such as password managers or paste, object recognition, or recognition of non-text content the user supplied. [WAI accessible authentication](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html) |
| Status messages, 4.1.3 AA | Expose progress, results count, or outcome messages to assistive technology without moving focus. A polite status region can announce a useful change without interrupting the user's current task. [WAI status messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) |

Use automated checks for coverage and manual checks for meaningful order, accessible names, actual interactions, and content in context. Verify the affected journey with keyboard, zoom, and a relevant browser and assistive technology combination when available. Report which conditions you tested. [WAI on accessibility evaluation tools](https://www.w3.org/WAI/test-evaluate/tools/selecting/)

## Responsive layout and keyboard interaction

- Add breakpoints where the content or controls stop working. Check long labels, zoom, the on-screen keyboard, and changes in input mode. If a layout needs two dimensions, confine its overflow to the appropriate region and keep the surrounding controls usable. [web.dev responsive design](https://web.dev/articles/responsive-web-design-basics) · [WAI reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)
- For localized interfaces, set the document language and base direction through `lang` and `dir` as appropriate. Check long translations, right-to-left reading and interaction order, and locale-specific dates and numbers. [W3C internationalization quick tips](https://www.w3.org/International/quicktips/)
- Prefer native controls and links with their expected semantics. For a custom composite such as tabs or a toolbar, follow its interaction pattern. Tab normally moves between components, while arrows can move within composites that use that convention. Keep keyboard focus visually distinguishable from selection and verify both after updates. [WAI keyboard interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/) · [APG interaction patterns](https://www.w3.org/WAI/ARIA/apg/patterns/)
- For a modal dialog, move focus to an appropriate element inside, keep Tab and Shift+Tab within it, support Escape to close, and return focus to the trigger or a logical destination if the trigger is gone. Mark it modal only when the underlying content is unavailable to interact with. For long or structured content, an initial heading may be a better focus destination than the first action. [APG modal dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)
- Honor reduced-motion preferences for nonessential movement. Replace large travel, zoom, or parallax with a stable presentation and retain meaningful feedback such as status text or a state change. Verify the preference in the rendered flow. [MDN on prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion)

## Forms, feedback, and recovery

- Give fields persistent visible labels and programmatic associations. For correctable validation failures, name the affected field and tell the user how to fix it. Preserve valid input. When errors are distributed across the page, a focused summary with links to failing fields complements inline messages. [WAI labeling controls](https://www.w3.org/WAI/tutorials/forms/labels/) · [GOV.UK error summary](https://design-system.service.gov.uk/components/error-summary/)
- Distinguish invalid input, a temporary failure, and an outcome the system cannot yet confirm. Show what was saved, what still needs action, and how the user can recover. Retry only when the operation is safe to repeat or the system can deduplicate or reconcile it. A timeout during payment, for instance, needs status verification before a second submission. [NN/G on error prevention and recovery](https://www.nngroup.com/articles/ten-usability-heuristics/)
- For submissions covered by WCAG 2.2 **3.3.4 AA** (legal commitments, financial transactions, edits/deletions of user-controllable stored data, or submission of test responses), support reversal, check input and allow corrections, or provide review and confirmation before final submission. A check-answers step is one practical pattern for significant submissions. [WAI error prevention](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data.html) · [GOV.UK check answers](https://design-system.service.gov.uk/patterns/check-answers/)
- Test a failed request followed by successful recovery, interrupted navigation, and another submission while the first is pending when relevant. Inspect the final saved state as well as the message.
- For AI-generated results, make errors easy to correct or dismiss and give users a way to inspect uncertain or incomplete output before acting on it. See the skill's `ai-interface-playbook.md` for implementation patterns. [Microsoft HAX guidelines](https://www.microsoft.com/en-us/haxtoolkit/ai-guidelines/)

## Ethical design and user agency

- Show material costs, renewals, and consequences before commitment. Design cancellation and privacy choices so users can find and act on them. Avoid false urgency, disguised ads, obscured costs, and visual emphasis that misrepresents the choice. Check the full accept, decline, and cancellation paths with realistic content. [FTC report on dark patterns](https://www.ftc.gov/reports/bringing-dark-patterns-light)
- Explain what research participants are agreeing to, including recordings and who sees them. Collect what the research question requires, set retention with the team, and handle participants' details and example data appropriately. [GOV.UK informed consent](https://www.gov.uk/service-manual/user-research/getting-users-consent-for-research) · [GOV.UK research data and privacy](https://www.gov.uk/service-manual/user-research/managing-user-research-data-participant-privacy)

## Performance

Use field data when available and evaluate Core Web Vitals at the **75th percentile**, measured separately for mobile and desktop. Google's good thresholds are **LCP ≤2.5 s** for loading, **INP ≤200 ms** for responsiveness, and **CLS ≤0.1** for visual stability. Lab traces help diagnose the cause. Record whether the result came from field measurements, a controlled lab test, or both. [web.dev Core Web Vitals](https://web.dev/articles/vitals)

| Symptom | First useful check |
| --- | --- |
| Slow primary content or hero | Inspect how early the LCP resource is discovered and fetched, and how long it takes to render. Avoid lazy loading the LCP image. [web.dev LCP optimization](https://web.dev/articles/optimize-lcp) |
| Slow response to a tap or key press | Trace interactions that matter. Look for long main-thread tasks, costly event handlers, and expensive rendering before feedback appears. [web.dev INP optimization](https://web.dev/articles/optimize-inp) |
| Layout moves while the user is reading or acting | Reserve space for media and embeds, give loading states stable dimensions, and avoid injecting content above the current reading position. [web.dev CLS optimization](https://web.dev/articles/optimize-cls) |

## Measuring design outcomes

Before changing a flow, define a meaningful success event and its denominator. For example, count confirmed bookings divided by eligible booking starts and pair it with duplicate bookings, abandonment or support contacts, and time to complete where meaningful. Capture the baseline. Keep task wording and completion criteria comparable in a follow-up usability benchmark, and segment by device or role when sample sizes permit. Pair trends with user observation to understand what changed. [GOV.UK performance metrics](https://www.gov.uk/service-manual/measuring-success/how-to-set-performance-metrics-for-your-service) · [GOV.UK usability benchmarking](https://www.gov.uk/service-manual/measuring-success/usability-benchmarking-a-website-or-whole-service)

For a review or handoff, record the decision, source or observation, scope verified, and remaining uncertainty. If measurement is unavailable, identify the smallest relevant test that could resolve the uncertainty.
