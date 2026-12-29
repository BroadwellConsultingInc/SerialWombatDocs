# SerialWombatDocs

A central repository for Serial Wombat documentation. The target site is [docs.serialwombat.com](https://docs.serialwombat.com/). The [Arduino API reference](https://broadwellconsultinginc.github.io/SerialWombatArdLib/) remains separate.

## Preview

With Python 3.12 installed, run these commands from the checkout.

```sh
python -m pip install -r requirements.txt
python build.py
python -m mkdocs serve
```

Open http://127.0.0.1:8000/ and edit Markdown under docs. Add new topics to mkdocs.yml. Rerun build.py after changes to regenerate plain text, tables and JSON. The strict build fails on missing page links.

## Release maintenance

The data folder contains reviewed snapshots of firmware-catalog.json from the [firmware repository](https://github.com/BroadwellConsultingInc/SerialWombat). For each chip copy SerialWombat{chip}/releases/latest/firmware-catalog.json to data/{chip}.json using 8B, 8C or 18A_18B. Review data/modes.json against SW4B protocol.c, SW8C swFeatureEnable.h and the Arduino library class index. Update version checks, examples, exceptions and availability labels in build.py before accepting a new release. Compare the generated tables before committing. Do not edit generated pages directly.

## GitHub Pages

1. Set Settings → Pages → Source to GitHub Actions. Push to main or run Build and publish documentation manually. Pull requests build without deploying.
2. Verify domain ownership in the account Pages settings. Set the repository Pages custom domain to docs.serialwombat.com before adding DNS.
3. In the DNS zone for serialwombat.com point only the docs CNAME to broadwellconsultinginc.github.io without a path. Preserve the root and www records. Check for a conflicting record first.
4. Once DNS validation and certificate issuance finish, enable Enforce HTTPS. Test the home page, search, /modes/, /sitemap.xml and /llms.txt.
