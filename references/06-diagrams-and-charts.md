# 06. Diagrams and charts

A diagram is an argument drawn. If you cannot state what it argues in one sentence, it is decoration.

## 1. State the grammar first

Before drawing anything, write four lines:

```
nodes:      what the boxes are (services, steps, people, states)
edges:      what the lines mean (calls, flows, transitions, dependencies)
direction:  which way it reads (left to right, top to bottom)
labels:     where text sits (inside nodes, on edges, outside the frame)
```

Then draw. A diagram whose nodes are sometimes steps and sometimes actors is unreadable, and that is the most common failure in agent-made diagrams.

## 2. Which diagram for which question

| Question | Diagram | Notes |
|---|---|---|
| How does this process run, with decisions? | Flowchart | Diamonds for decisions, one exit per branch, every branch labelled Yes/No |
| What are the parts of the system? | Architecture or container diagram | Group by boundary, not by technology |
| In what order do services talk? | Sequence diagram | Time runs down, lifelines vertical, no crossing arrows |
| What states can this thing be in? | State machine | Rounded rectangles for states, labelled transitions, one start, all exits marked |
| How is the data structured? | Entity relationship diagram | Crow's foot notation, cardinality on both ends |
| Who does what, across teams? | Swimlane | One lane per actor, handoffs cross lanes horizontally |
| What is the timeline? | Gantt or a milestone strip | Time to scale, milestones labelled, no fake precision |
| How does the number change? | Line or bar chart | See section 6 |

*Source for architecture levels: the C4 model, https://c4model.com/. Source for chart type by relationship: the FT Visual Vocabulary, https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary.*

## 3. Flowcharts

Rules:
- **One direction.** Left to right, or top to bottom, never both.
- **Diamonds are decisions**, and each has exactly two exits, labelled with the condition, not "yes/no" when the condition has a name.
- **Rounded rectangles for start and end**, rectangles for steps, diamonds for decisions, parallelograms only for input/output (and only if the audience expects the convention).
- **Every path reaches an end.** A branch that loops must return to a named step.
- **Maximum 12 nodes** on one diagram. Past that, split into two diagrams or a numbered list.
- **Labels inside the node**, centred, 9pt to 10pt, 2 lines maximum. If a label needs 3 lines, the node is too small or the label is too long.
- **Arrowheads all the same size**, 6px to 8px, filled.

```svg
<svg viewBox="0 0 640 220" role="img" aria-label="Publish pipeline: draft, audit, gate, publish">
  <defs>
    <marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#39424A"/>
    </marker>
  </defs>
  <rect x="8" y="80" width="120" height="56" rx="4" fill="#F3F5F6" stroke="#75828B"/>
  <text x="68" y="112" text-anchor="middle" font-family="Inter" font-size="11" fill="#14181C">Draft</text>
  <line x1="128" y1="108" x2="184" y2="108" stroke="#39424A" marker-end="url(#ar)"/>
  <rect x="184" y="80" width="120" height="56" rx="4" fill="#FFFFFF" stroke="#75828B"/>
  <text x="244" y="112" text-anchor="middle" font-family="Inter" font-size="11" fill="#14181C">Audit</text>
  <line x1="304" y1="108" x2="360" y2="108" stroke="#39424A" marker-end="url(#ar)"/>
  <path d="M360,108 L420,108 L420,80 L480,80 L480,108 L520,108" fill="none" stroke="#39424A" marker-end="url(#ar)"/>
  <text x="420" y="150" text-anchor="middle" font-family="Inter" font-size="9" fill="#5B656D">gate</text>
</svg>
```

## 4. Architecture diagrams

- **Boundaries before boxes.** Draw the system boundary, then the containers inside, then external systems outside. A diagram with 20 ungrouped boxes is a list with lines.
- **Label the arrows with the protocol or the payload**, not "uses".
- **Name the level** in the caption: context, container, component.
- **Consistent shapes**: external systems as dashed outlines, data stores as cylinders, users as a simple figure or a labelled box (a stick figure is fine, a stock icon is not).
- **No vendor logos** unless the diagram is a procurement comparison.

## 5. Sequence diagrams

- Lifelines vertical, participants across the top in the order they first speak.
- Time runs down; an arrow that goes backwards in time is a bug.
- Activation bars only where a participant is doing work, otherwise omit them.
- Self-calls loop to the right and back.
- Fragments (alt, opt, loop) drawn as a labelled frame with the condition in the top-left corner.

## 6. Charts

### Choose by the relationship in the data

| Relationship | Chart | Do not |
|---|---|---|
| Change over time | Line, or column for few points | Use a pie |
| Ranking | Horizontal bar, sorted | Use a line |
| Part to whole | Stacked bar, or a treemap for many parts | Use a pie over 5 slices, or a donut |
| Distribution | Histogram, or a strip plot for small n | Use an average alone |
| Correlation | Scatter, with a fitted line only if stated | Connect the dots |
| Deviation | Diverging bar around a baseline | Use a gradient |
| Flow | Sankey, or a simple arrow diagram | Use a 3D ribbon |

*Source: FT Visual Vocabulary categories.*

### Rules that make a chart professional

1. **Start bar charts at zero.** Line charts may crop the axis if the crop is labelled.
2. **No 3D, no shadows, no gradients.** Ever.
3. **Label the axes with units**, in the axis title, not in every tick.
4. **Gridlines horizontal only**, in `rule` at 0.3pt, behind the data.
5. **Direct labelling** beats a legend: put the series name at the end of the line.
6. **One accent colour, plus grey** for context series. If you need more than four colours, the chart is doing too much.
7. **State the source and the n** under the chart, 8pt, `ink3`.
8. **Round numbers to two significant figures.** A chart that says 43.718 percent is lying about its precision.
9. **Annotate the one point that matters** with a leader and a short label, not with a caption that repeats the title.
10. **Sort the categories** by value unless the order carries meaning (months, age bands).

### Accessible charts

- Every series distinguishable by lightness as well as hue, or by line style (solid, dashed, dotted) and marker shape.
- Text in the chart at 8pt minimum, `ink2`, 4.5:1 against the background.
- A data table in an appendix for any chart whose values a reader must use.
- Alt text that states the finding, not the chart type.

## 7. Drawing tools in a coding agent

| Tool | When | Command |
|---|---|---|
| Hand-written SVG | Full control, no dependencies, deterministic | write the SVG, inline it |
| Mermaid | Fast flowcharts, sequence, state, ER, Gantt | `mmdc -i d.mmd -o d.svg -t neutral -b transparent` |
| Graphviz | Graph layouts with many nodes, dependency graphs | `dot -Tsvg g.dot -o g.svg` |
| matplotlib | Charts from data | `python3 chart.py data.csv out.svg` |
| TikZ | Maths-heavy or publication-grade diagrams (LaTeX only) | inside the LaTeX document |
| Typst `cetz` | Diagrams in Typst documents | inside the Typst source |

Whichever you use, the output must be **SVG at final size**, with text as text, colours from the theme, and a stated grammar. Rasterising a diagram is the last resort, and then at 600dpi.

## 8. Verification

- Every diagram has a caption and an alt text.
- No text smaller than 8pt inside any diagram.
- No line thinner than 0.25pt.
- Every arrow has a head and a source.
- The diagram fits inside the text block; if it must bleed, it is a deliberate full-page figure.
- Greyscale test: the diagram still reads.

## Sources

- C4 model: https://c4model.com/
- FT Visual Vocabulary: https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary
- Mermaid flowchart syntax: https://mermaid.js.org/syntax/flowchart.html
- Tufte, *The Visual Display of Quantitative Information* (book, data-ink ratio)
- WCAG 2.2 SC 1.4.11 non-text contrast: https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
