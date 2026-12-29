# ETRUST 2027 — Conference Website (v11)

Static multi-page website (plain HTML/CSS/JS — no framework). Upload the whole
`etrust-2027` folder to any web host (cPanel, GitHub Pages, Netlify, university server).
`index.html` is the homepage.

## Editing content
All page content lives in `_source/build.py`. Change the text there, then run:

```
python3 _source/build.py
```

Quick settings at the top of that file:
- `CONF_DATE` – conference date (2–3 April 2027); `CONF_START_ISO` drives the homepage countdown
- `CMT_LINK` – paste the CMT submission URL to activate the Submit button
- `GOOGLE_FORM` – paste the registration Google Form URL
- `DATES` list – important dates (used on Home and Important Dates pages)
- `EMAIL` – public contact email (conference@grdedu.in); `MONICA_PHONE` – coordinator number

## Pages
Home · Organizing Committee · International / National Advisory Board · Technical Program
Committee · Keynote Speakers · Instructions for Authors · Call for Papers · Important Dates ·
Submission Form · Registration · Publication · Call for Sponsors · Conference Venue ·
Explore Dehradun · Transportation · Visa · Contact Us

## Images
- Logos: `assets/img/logos/` (ETRUST from the Word file, GRD from grdedu.in, IIRF from iirfoundation.org)
- People photos: `assets/img/people/` (from grdedu.in leadership and iirfoundation.org leadership pages)
- Uttarakhand photos: Wikimedia Commons
