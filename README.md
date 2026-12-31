# SerialWombatDocs

The website is generated from the Serial Wombat user guide. Make editorial changes in Google Docs. Prepare and check conversions in [SerialWombatDocsStaging](https://github.com/BroadwellConsultingInc/SerialWombatDocsStaging) before promotion. Keep the published paths in config/page-map.json stable.

See [conversion and preview instructions](tools/README.md). The production build checks the generated pages before deployment and creates the sitemap, search index and plain-text downloads.

For new level 2 headings under Sample Projects and Serial Wombat Board Variants, register individual pages under `/projects/` and `/boards/` respectively. Use descriptive project slugs and lowercase PCB numbers for boards. The converter creates the dropdowns and landing page links from the registry.
