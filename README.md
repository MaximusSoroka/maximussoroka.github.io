# Desire Agency

Static website: an honest, sourced recommendation of n8n, plus a directory of 19 automation and AI-agent tools. English is primary; German lives under `/de/` and European Portuguese (pt-PT) under `/pt/`.

Live URL: [https://desire-agency.com/](https://desire-agency.com/)

## Pages

| Path | Content |
|---|---|
| `/`, `/de/`, `/pt/` | Home (EN / DE / PT) |
| `/websites/`, `/de/websites/`, `/pt/websites/` | Website service, packages and enquiry form |
| `/n8n/`, `/de/n8n/`, `/pt/n8n/` | n8n recommendation article |
| `/templates/`, `/de/templates/`, `/pt/templates/` | Three free n8n workflow templates; the `workflow.json` files live only under `/templates/` |
| `/directory/`, `/de/directory/`, `/pt/directory/` | Tool directory |
| `/legal/`, `/de/legal/`, `/pt/legal/` | Legal notice / Impressum / Aviso legal |
| `/demos/` (PT), `/demos/en/`, `/demos/de/` | Demo overview in three languages (the demo sites themselves come from `demos.py`) |
| `/llms.txt` | Short site map for language models |
| `/tools.json` | Machine-readable directory (EN+DE+PT), no affiliate links, plus template and newsletter URLs |
| `/sitemap.xml` | URL list |

Every page exists in all three languages, has a self-canonical, hreflang (`en`, `de`, `pt-PT`, `x-default` = English) and a language switcher. Copy lives in `build.py` (EN, DE), `i18n_pt.py` (pt-PT), `i18n_de_extra.py` (German templates page) and `data/tools_*.json` (directory texts). `demos_i18n.py` builds the EN/DE demo overviews.

## Affiliate links

There are **no active affiliate links** at the moment. `N8N_AFFILIATE_URL` and `MAKE_AFFILIATE_URL` in `config.js` are empty, so product buttons go to the official vendor sites (`https://n8n.io/`, `https://www.make.com/`).

To add an official partner URL later, set it in `config.js` and redeploy that file. A rebuild (`python3 build.py`) is not required for the link switch. Links then get `rel="sponsored nofollow"` and are labelled **#ad / Anzeige**. Do not invent links.

## Build

```bash
python3 build.py
```

Local preview:

```bash
python3 -m http.server 8080
```

Then open `http://127.0.0.1:8080/` (English), `/de/` (German) or `/pt/` (Portuguese).

Prices and programme figures come from official public pages checked on 18 November 2026. No figures were invented. The free Desire Agency newsletter sign-up is https://desireagency.beehiiv.com/subscribe (button label: “Get the build log”). This is a static site with no cookies, tracking or analytics.

The directory pages include schema.org JSON-LD (`ItemList` of `SoftwareApplication`). `/tools.json` is the canonical machine-readable copy of those entries; it does not include affiliate URLs or unpublished placeholder slots.

## Websites service: /websites/ and /de/websites/

Public since 21 Nov 2026 (prices approved by the owner). Packages and prices live in `WEBSITES` in `build.py`. Contact is enquiry-only via mailto with a prefilled subject per package; there is no payment or checkout on the site.
