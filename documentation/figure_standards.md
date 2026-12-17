# Course figure standards (Part 7), copied from the course page

## Minimum requirements
- Prototyped visualizations (LaTeX report and slides, made by a script): six report-quality figures, using at least four different chart forms. At least two must show three or more variables at once, through color, shape, size or panels. The correlation heat map from Part 6 counts as one of the six.
- The same visualizations in HTML: every figure in the report appears in the page, rebuilt there and not pasted in as an image. At least three use interaction for a reason: details on hover, zooming into a dense region, switching groups on and off, or stepping through time.
- Explorer: one view in which at least two controls change a chart and a summary number or table. It may be one of the three interactive figures.

## Standards every figure must meet
1. The title states the finding, not the variable names.
2. Both axes are labeled in plain words with units. Categories are in a meaningful order.
3. Color carries meaning, is readable by people with color-vision deficiency, and is the same for the same category in every figure, static or interactive.
4. One style throughout. No default gray background, no 3-D effects, no decoration that carries no data.
5. A caption gives the data source and the number of rows shown.
6. Text is legible at the size it will appear in the report and on a slide.

## Questions to ask of every figure
1. Did you map variables to the axes appropriately? The outcome usually belongs on the vertical axis and the variable you think is related to it on the horizontal axis; time runs left to right. Two numeric variables make a scatter plot. A categorical variable on an axis calls for bars, boxes or points per category, placed in a meaningful order.
2. Did you use color, size and shape appropriately to build a more complex figure? Color suits categories and numeric scales. Shape suits only a handful of categories. Size suits numeric variables. If a figure that uses all three cannot be read at a glance, take one away.
3. Does the comparison call for facet wrapping or for visual overlay? Overlay when the reader must compare groups directly on the same scale and they do not hide one another. Use panels when they overlap, when there are many, or when each group has a pattern of its own worth seeing.
4. What type is each variable you mapped, and does the mapping respect it? A category stored as a number should not be drawn as a continuous scale. An ordered category should keep its order. A numeric variable should not be chopped into a few colors unless the cut points mean something.
