# Daily update runbook

The site is static: `index.html` reads `data/events.json`. The daily job only rewrites `data/events.json`.
Pushing that file to the `main` branch of the GitHub repo makes Vercel redeploy the site.

## Rules for each run (from the project instructions)

- Search the web fresh every run. Do not copy rows from the previous file without re-checking them.
- Regions, in this order: Bengaluru; Tamil Nadu (Chennai, Coimbatore, Madurai, Tiruppur, Trichy, Salem and any other city);
  Kerala (Kochi, Thiruvananthapuram, Kozhikode and any other city); Other states (well-known marathons such as Mumbai,
  Delhi, Hyderabad, Kolkata, Pune, Ladakh).
- Only events whose race day is after today. Full marathons, half marathons, 10K and ultra events.
- A fact is only what the event's official website or official registration page says (race site, District, MyRaceIndia,
  Ticketgenie, Procam portal, racesregistrations, etc.). Calendar/blog/news sites can be used to discover events, never as the source.
- Use the event name exactly as the official page writes it, sponsor included. Never invent a name, city, date or link.
- No official registration link: leave `link` empty (the site shows "no link found").
- Date or city not confirmed on an official page: set `dateNote` starting with `[TO CONFIRM]`.
- Registration closed or sold out: keep the event and set `status` to `"closed"`.
- No duplicates. Note: Townscript has shut down, so Townscript links are no longer valid.

## events.json format

```json
{
  "updated": "YYYY-MM-DD",
  "regions": [
    { "name": "Bengaluru", "events": [
      { "name": "...", "city": "...", "date": "YYYY-MM-DD", "link": "https://... or empty",
        "status": "" or "closed", "dateNote": "optional, starts with [TO CONFIRM]" }
    ]},
    { "name": "Tamil Nadu", "events": [] },
    { "name": "Kerala", "events": [] },
    { "name": "Other states", "events": [] }
  ]
}
```

Keep the four regions in that order even if one is empty. The page sorts by date, hides past dates,
shows "No upcoming events found" for an empty region, and builds the Open items list itself.
