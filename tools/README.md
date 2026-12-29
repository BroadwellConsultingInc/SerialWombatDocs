# Guide conversion

Only the material in docs is published by MkDocs. Keep Google exports and other source snapshots outside that directory. The Pages workflow runs build.py on main.

## Reproduce this build

Install Python 3.12 and run the following from the repository root.

```sh
python -m pip install -r requirements.txt
python build.py
python tools/preview.py preview.html
```

The last command creates an optional single-file review copy. The website uses the page paths in config/page-map.json. Page text is stored as Markdown with inline HTML for Google Docs formatting, tables, lists and stable anchors.

## Refresh from the source

1. Obtain the same Google Doc revision as a Google Docs API JSON snapshot including tab content and a DOCX download. Put both under private/ and never commit them. The JSON supplies text, layout, heading IDs, links and object dimensions. The DOCX supplies image bytes in document order.
2. Run `python tools/compare_outline.py private/source.json`. Review changes before conversion. Preserve existing paths and IDs when titles change. Review new sections, splits, deletions, moves and redirects explicitly. Keep the registry in document order.
3. From a clean working tree, run `python tools/convert.py private/source.json private/g.docx`. The tool accepts the single-tab guide and refuses unfamiliar structure. Confirm all figures visually, especially images with matching dimensions. Review obsolete pages and assets separately.
4. Build and verify as above. Compare the diff against the Google Doc. Review all changes in staging before proposing a separate production release.

The live contents navigation replaces print page numbers. Repeating headers, print footers, page breaks and editing metadata are excluded. The converter checks body text ignoring whitespace before writing. The verifier checks each rendered page against its source, validates mapped destinations and local links, and checks search coverage. It does not check external resources.
