# Daily update runbook

The site is static: `index.html` reads `data/events.json`. The daily job only rewrites `data/events.json`.
Pushing that file to the `main` branch of the GitHub repo makes Vercel redeploy the site.

## Rules for each run (from the project instructions)

- Search the web fresh every run. Do not copy rows from the previous file without re-checking them.
- Regions, in this order: Bengaluru; Tamil Nadu (Chennai, Coimbatore, Madurai, Tiruppur, Trichy, Salem and any other city);
  Kerala (Kochi, Thiruvananthapuram, Kozhikode and any other city); Other states (well-known marathons such as Mumbai,
  Delhi, Hyderabad, Kolkata, Pune, Ladakh).
- Window: events whose race day is after today and no more than 12 months ahead (the page hides anything outside it).
  Full marathons, half marathons, 10K and ultra events.
- For big annual races whose next date is not on the official site yet, you may list them with the date from the AIMS calendar
  (aims-worldrunning.org/countries/3.html) and a dateNote starting with [TO CONFIRM]. Replace it once the official site confirms.
- A fact is only what the event's official website or official registration page says (race site, District, MyRaceIndia,
  Ticketgenie, Procam portal, racesregistrations, etc.). Calendar/blog/news sites can be used to discover events, never as the source.
- Use the event name exactly as the official page writes it, sponsor included. Never invent a name, city, date or link.
- No official registration link: leave `link` empty (the site shows "no link found").
- Date or city not confirmed on an official page: set `dateNote` starting with `[TO CONFIRM]`.
- Registration closed or sold out: keep the event and set `status` to `"closed"`.
- Set dateNote to "" once a date is confirmed. No duplicates. Note: Townscript has shut down, so Townscript links are no longer valid.

## events.json format

```json
{
  "updated": "YYYY-MM-DD",
  "regions": [
    { "name": "Bengaluru", "events": [
      { "name": "...", "city": "...", "date": "YYYY-MM-DD", "link": "https://... or empty",
        "status": "" or "closed", "dateNote": "optional, starts with [TO CONFIRM]",
        "note": "optional short fact from the official page, e.g. registrations opening soon" }
    ]},
    { "name": "Tamil Nadu", "events": [] },
    { "name": "Kerala", "events": [] },
    { "name": "Other states", "events": [] }
  ]
}
```

Keep the four regions in that order even if one is empty. The page sorts by date, hides past dates,
shows "No upcoming events found" for an empty region, and builds the Open items list itself.

## Where to look (discovery; always confirm on the official or registration page)

- Tamil Nadu needs a city-by-city sweep: indiarunning.com/city/Chennai (registration platform), nextlap.in/city/<city>
  for chennai, coimbatore, madurai, erode, ooty, trichy, salem, tiruppur, vellore, tirunelveli, pondicherry, and the
  District "fitness-events-in-chennai-book-tickets" page. Organiser sites seen: novarace.in, battlegroundindia.com,
  tickets.kynhood.com, ootyultra.com, racesregistrations.com.
- AIMS calendar (aims-worldrunning.org/countries/3.html) for the big annual races.
- The site shows 5 rows per page per region, so long lists are fine.
