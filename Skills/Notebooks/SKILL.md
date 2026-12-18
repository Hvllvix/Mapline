---
name: notebook-documentation
description: Use when creating, editing, or reviewing HTML documentation cells in Mapline Jupyter notebooks. Preserves the shared hero, .env theme, section structure, and output conventions.
---

# Mapline Notebook HTML Documentation

Use this skill whenever documenting a Mapline notebook with HTML cells. The goal is to make the notebooks read as one coherent project: consistent layout and colors, accurate explanations of the method, and clear links between each decision and its output.

This is a project-specific format. Keep the existing notebook sequence, analytical results, file paths, and code behavior unchanged unless the user separately asks for code changes.

## Required notebook structure

1. Start with one HTML hero cell that introduces the project and identifies the notebook.
2. Before each major analysis or modeling output, add one HTML section cell explaining what follows and why.
3. Keep the documentation cell separate from its code cell. The next code cell should produce one output: a plot, a subplot figure, or a DataFrame.
4. Add an interpretation cell after an output only when it explains a result or limitation that cannot be explained before the code runs.
5. Continue the existing step numbering and terminology. Do not renumber other sections merely to make a local edit.

Use markdown cells containing raw HTML, not Python `display(HTML(...))` calls, for the notebook's visible documentation. Do not put HTML documentation inside code cells.

## Hero cell

The first cell is the notebook's project hero. Adapt the title and section text to the notebook; keep the layout, spacing, and theme variables consistent:

```html
<div style="padding: 40px 0 30px 0; border-bottom: 1px solid var(--MaplineAccent, #F4583E);">
  <p style="color: var(--MaplineMuted, #D0D7DE); font-size: 12px; letter-spacing: 4px; text-transform: uppercase; margin: 0;">Data Mining · 2026–2027</p>
  <h1 style="color: var(--MaplineText, #FFFFFF); font-size: 44px; font-weight: 300; letter-spacing: 1px; margin: 10px 0 6px 0;">Mapline</h1>
  <p style="color: var(--MaplineText, #FFFFFF); font-size: 17px; font-weight: 300; margin: 0;">Discovering research topics in AI papers from arXiv abstracts</p>
  <p style="color: var(--MaplineAccent, #F4583E); font-size: 14px; letter-spacing: 1px; margin: 24px 0 0 0;">Modeling — Distances and K-means</p>
  <p style="color: var(--MaplineMuted, #D0D7DE); font-size: 13px; margin: 6px 0 0 0;">Wafae BEN ZHIR, Abdelhafid Ibn Mhand · Supervised by Pr. Adil BAQACH</p>
</div>
<script>
(async function () {
  let user = window.MaplineUser || '';
  try {
    const response = await fetch('../.env');
    if (response.ok) {
      const text = await response.text();
      const match = text.match(/^user\s*=\s*([^\r\n]+)/m);
      if (match) user = match[1].trim().replace(/["']/g, '');
    }
  } catch (error) {}
  const wafae = user.toLowerCase() === 'wafae';
  document.documentElement.style.setProperty('--MaplineAccent', wafae ? '#0969DA' : '#F4583E');
  document.documentElement.style.setProperty('--MaplineText', wafae ? '#000000' : '#FFFFFF');
  document.documentElement.style.setProperty('--MaplineMuted', wafae ? '#57606A' : '#D0D7DE');
})();
</script>
```

### Hero content rules

- Keep the project name, project description, authorship, and notebook-specific section recognizable across the notebook series.
- Change the notebook title or section label, not the shared project identity.
- Preserve the hero's top and bottom padding, font sizes, letter spacing, and margins. Do not add a different banner, card, border, or theme.
- Keep all text colors connected to the three CSS variables. The literal colors in the template are fallbacks, not alternate per-cell theme choices.
- Keep the JavaScript theme resolver in the hero cell. Do not replace it with `Styler.py` or a notebook-specific hard-coded palette.
- The `.env` file is expected to contain a non-secret `user` setting such as `user=Wafae` or `user=Hvllvix`. Never expose credentials or other secrets through a browser-readable `.env` file.
- Unknown or unavailable user settings should retain the existing default appearance rather than break the notebook.
- If an existing notebook has a companion bootstrap cell that seeds `window.MaplineUser`, keep it consistent with the hero script and the same color mapping. Do not add a second conflicting theme system.

### Theme mapping

| `.env` user | Accent / vertical line | Main text | Muted text |
|---|---|---|---|
| `Wafae` | Blue `#0969DA` | Black `#000000` | `#57606A` |
| `Hvllvix` | Red `#F4583E` | White `#FFFFFF` | `#D0D7DE` |

Use the fallbacks `#F4583E`, `#FFFFFF`, and `#D0D7DE` in `var(...)` so the hero and section cells remain legible before the script sets the user's theme.

## Section and interpretation cells

Use the same structure for method descriptions, decisions, and result interpretations. Change only the label, heading, and explanation:

```html
<div style="margin-top: 36px; padding-left: 14px; border-left: 2px solid var(--MaplineAccent, #F4583E);">
  <p style="color: var(--MaplineMuted, #D0D7DE); font-size: 12px; letter-spacing: 3px; text-transform: uppercase; margin: 0;">Step 1.1</p>
  <h2 style="color: var(--MaplineText, #FFFFFF); font-weight: 400; margin: 4px 0 6px 0;">Which terms can be used as items?</h2>
  <p style="color: var(--MaplineText, #FFFFFF); font-size: 14px; line-height: 1.7; margin: 0;">Explain the question, the relevant data, the chosen rule, and why that rule is appropriate. State important thresholds or exclusions and what they prevent; connect the decision to the output that follows.</p>
</div>
```

### Exact formatting

- Keep the outer section margin at `36px`, left padding at `14px`, and accent border at `2px`.
- Keep one `<p>` label, one `<h2>` heading, and one explanatory `<p>` in that order.
- Use `var(--MaplineAccent, #F4583E)` for the vertical line, `var(--MaplineMuted, #D0D7DE)` for the small uppercase label, and `var(--MaplineText, #FFFFFF)` for the heading and body.
- Preserve the label's 12px font, 3px letter spacing, uppercase transform, and zero margin.
- Preserve the heading's 400 font weight and `4px 0 6px 0` margin.
- Preserve the body paragraph's 14px font, `1.7` line height, and zero margin.
- Put each HTML element on its own line. Do not insert blank lines between the opening `<div>`, its children, and closing `</div>`. Keep the existing line spacing stable.
- Avoid extra inline styles, nested containers, bullets, headings, or decoration inside a section cell. If the explanation needs several distinct points, write clear connected sentences in the body paragraph or split the material into separate numbered sections.
- Do not use hard-coded theme colors for section text or borders. Use the CSS variables with their fallbacks.

## Writing useful explanations

Each section should tell the reader both what the notebook does and why the choice matters. Add detail where it helps the reader assess or reproduce the analysis; avoid padding and generic claims.

When relevant, explain:

- **Question and purpose:** what this stage is trying to learn or verify.
- **Input and scope:** which sample, fields, time period, or subset is used.
- **Decision and rationale:** why a threshold, distance, model, statistic, or filtering rule was selected.
- **Alternatives and trade-offs:** what the chosen method does not capture or why another plausible option is not used.
- **Evaluation discipline:** how training, validation, and test data are separated, and which data must remain untouched until final evaluation.
- **Output reading:** what the axes, values, groups, or table columns mean.
- **Limitations:** sparsity, sampling, label noise, class imbalance, interpretability, or any other limitation that affects the conclusion.
- **Connection to the next step:** how this result informs the next method or decision.

Do not list details that the code does not actually implement. Do not state numerical results in a pre-analysis section. Put result-specific statements in a following interpretation cell and verify them against the actual output. Distinguish an observed association from a causal explanation, and distinguish an unsupervised cluster description from a ground-truth label.

Use precise language and preserve source-data names. Explain specialized terms on first use when a reader may not know them. Mention parameter values and units where they affect the method. If a method is stochastic, state the seed or sampling scope when that information matters to interpretation.

Use labels such as `Step 1.1`, `Interpretation`, `Decision and result`, or `Note` only when they fit the notebook's existing sequence. Keep step labels short and uppercase through CSS; keep headings descriptive and sentence case.

## Pairing documentation with outputs

- Place a section cell immediately before the code cell it introduces.
- One code cell should create one visible output: one plot, one multi-panel figure, or one DataFrame. Use subplots for closely related comparisons rather than producing several unrelated outputs from one cell.
- Use plots for short summaries and small comparisons. Use a DataFrame when the result contains enough detail to warrant rows and columns; transpose it when rows greatly outnumber columns and the transposed view is easier to read.
- Do not use `print()` or text-only `display()` calls for notebook results.
- Add a separate HTML explanation before each independently presented result. Do not combine multiple unrelated tables or plots under one section heading.
- Keep computations and file writes in code cells, not in the HTML documentation.
- A code cell that only prepares data or writes a required artifact may have no visible output; do not add a meaningless plot just to create one.
- Describe the output shape accurately. If the code creates a bar chart, explain what its bars compare; if it creates a table, explain its important columns and sorting.

## Editing workflow

1. Read the nearby HTML cells and the code/output cell being documented.
2. Identify the notebook's current section number, data scope, method parameters, and intended output.
3. Write one standalone HTML cell using the exact section template and spacing above.
4. Explain the decision and its reason, not just the next code operation.
5. Cross-check every technical claim against the code and available outputs. Do not invent counts, metric values, or conclusions.
6. Preserve the existing notebook order, code, output behavior, and file reads/writes unless explicitly asked to change them.
7. Validate that the notebook remains valid JSON and that the documentation cell is placed in the intended sequence.

## Final review checklist

- [ ] The notebook begins with the shared Mapline hero and its `.env`-driven JavaScript theme.
- [ ] Wafae receives the blue accent and black text; Hvllvix receives the red accent and white text.
- [ ] Every section uses the shared spacing, vertical line, typography, and CSS variables.
- [ ] HTML line spacing and element order match the template.
- [ ] Each explanation is specific, accurate, and gives the reason behind the decision.
- [ ] Step numbering and references to other notebook steps are correct.
- [ ] Documentation is separate from code, and each presented output has a clear explanation.
- [ ] No unrelated code, model behavior, input path, or output artifact was changed as part of a documentation-only edit.
