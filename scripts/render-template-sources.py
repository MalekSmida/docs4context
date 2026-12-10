"""Print the reader's guide to the origins of the catalog outlines."""

import json
from itertools import groupby
from operator import itemgetter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def attribution(entry):
    source = entry["structure_source"]
    url = source.get("url") or entry["reference"]
    if " " in url:
        url = f"<{url}>"
    return f"{source['note']} [{source['title']}]({url})"


def main():
    catalog = json.loads((ROOT / "src/docs4context/catalog.json").read_text(encoding="utf-8"))
    print("# Where the templates come from\n")
    print("Find a document under its accountable function. Section notes identify a source "
          "specific to that part of the outline.\n")
    print(attribution(catalog))
    documents = sorted(catalog["documents"], key=itemgetter("owner", "title"))
    for owner, roles in groupby(documents, key=itemgetter("owner")):
        print(f"\n## {owner}")
        for role in roles:
            print(f"\n### {role['title']}\n")
            print(attribution(role))
            notes = [(heading, rule) for heading, rule in role["sections"].items()
                     if "structure_source" in rule]
            if notes:
                print()
                for heading, rule in notes:
                    print(f"- **{heading}**. {attribution(rule)}")


    print("""
## Source reuse

Docs4Context licenses its own work under [MIT](LICENSE). Linked publications retain their own terms.
The catalog review on 1 December 2026 found no third-party template text, illustrations or forms in the shipped examples requiring a separate notice.

- **Architecture.** The kit uses arc42 concepts in four independently organized pages. Its diagrams and examples are original. Adaptations of the arc42 template, including its structure, are subject to CC BY-SA 4.0. [arc42 license FAQ](https://faq.arc42.org/questions/A-2/)
- **Decision records.** The kit credits Michael Nygard for the familiar ADR fields and supplies its own questions and decisions. Cognitect dedicated the cited article to the public domain under CC0. [Article and dedication](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- **Defect and privacy records.** The kit uses its own fields and fictional examples. The ISTQB syllabus limits reuse of extracts to noncommercial purposes. Check the applicable terms before copying text from ISTQB or the ICO. [ISTQB notice, page 2](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf#page=2) · [ICO terms](https://ico.org.uk/global/copyright-and-re-use-of-materials/)
- **Outlines aligned on 10 December 2026.** Nine outlines use the section names of their sources, with the kit’s own questions and fictional examples and no copied body text. The Rust RFC template is dual-licensed under MIT and Apache-2.0. NIST publications are public information, and USGS guidance is in the US public domain. UK legislation and the GOV.UK Service Manual are under the Open Government Licence v3.0. The Common Paper Cloud Service Agreement is under CC BY 4.0. Check the W3C document licence before copying text from the evaluation report template.

Of the 46 external URLs cited at that review, it compared 39 directly and inspected four through public web versions.
The GitLab data-team page, ICO guidance index and ICO DPIA overview were unavailable for direct comparison.
A further review on 10 December 2026 replaced 34 document references in the catalog with sources opened that day. Where the table above names such a source for a structure, the outline follows it. Otherwise the reference is further reading. The ICO and ISO sites refused automated access during that review, so their pages were not read again.
The DPIA outline was checked against the ICO’s [published procedure](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/data-protection-impact-assessments-dpias/how-do-we-do-a-dpia/).""")


if __name__ == "__main__":
    main()
