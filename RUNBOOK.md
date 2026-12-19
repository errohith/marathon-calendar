# Daily update runbook

The site is static: `index.html` reads `data/events.json`. The daily job only rewrites `data/events.json`.
Pushing that file to the `main` branch of the GitHub repo makes Vercel redeploy the site.

## Rules for each run (from the project instructions, with Rohith's later changes)

- Search the web fresh every run. Do not copy rows from the previous file without re-checking them.
- Regions, in this order: Tamil Nadu (Chennai, Coimbatore, Madurai, Tiruppur, Trichy, Salem and any other city);
  Bengaluru; Kerala (Kochi, Thiruvananthapuram, Kozhikode and any other city); Other states (well-known marathons such as Mumbai,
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
  "updatedAt": "YYYY-MM-DDTHH:MM:SS+05:30",
  "regions": [
    { "name": "Tamil Nadu", "events": [
      { "name": "...", "city": "...", "date": "YYYY-MM-DD", "link": "https://... or empty",
        "status": "" or "closed", "dateNote": "optional, starts with [TO CONFIRM]",
        "note": "optional short fact from the official page, e.g. registrations opening soon",
        "distances": ["Full", "Half", "10K", "Ultra"],
        "regCloses": "YYYY-MM-DD" }
    ]},
    { "name": "Bengaluru", "events": [] },
    { "name": "Kerala", "events": [] },
    { "name": "Other states", "events": [] }
  ]
}
```

Optional fields, fill them only from the official page:
- `updatedAt`: the time you write the file, ISO 8601 with +05:30. The page shows it as "last updated".
- `distances`: the race categories the official page lists, using only "Full", "Half", "10K", "Ultra"
  (5K or fun runs are not listed). Leave it out if the page does not say. The page shows these as tags.
- `regCloses`: the registration closing date the official page states. The page shows a
  "Registration closing" badge in the last 7 days. Leave it out if the page does not say.
- `district` (new, 2026-12-17): for races in Tamil Nadu, Kerala and Karnataka, the official district name
  (for example "Tiruppur" for Udumalpet, "Ernakulam" for Kochi, "Dindigul" for Kodaikanal). The page's
  state tabs and District dropdown use it. If you leave it out, the page works it out from the city
  with its own table, so fill it mainly for small towns the page may not know.
- `state` (new, 2026-12-17): only for races in "Other states", the state name (for example "Maharashtra",
  "Telangana"). Same fallback as `district`. A Karnataka race outside Bengaluru (for example Mysuru, Mangaluru)
  can stay in "Other states" or "Bengaluru"; the page moves it under Karnataka by itself.
- `fee` (new, 2026-12-19): the entry fee as the official page shows it, short, for example "₹1,200 onwards" or
  "₹800 to ₹2,500". The page shows it on the race card. Leave it out if the page does not show a fee.
- Backfill every run (new, 2026-12-19): after the usual update, pick at least 15 upcoming races that are missing
  `distances`, `regCloses` or `fee`, open their official page, and fill whatever that page states. Start with the
  soonest races and with Tamil Nadu, then Bengaluru, Kerala, Other states. Never guess: if the page does not say,
  leave the field out and move on.
- `distances` matters more now: the page has distance filters, and races without it are hidden when a
  distance is picked (with a "show them" link). Fill it whenever the official page lists categories.

Keep the four regions in that order (Tamil Nadu, Bengaluru, Kerala, Other states) even if one is empty.
Rohith asked on 2026-12-10 for Tamil Nadu first, then Bengaluru, then Kerala, then other states. This overrides the
older Bengaluru-first order in the project instructions. index.html also forces this order (REGION_ORDER), so keep the
region names exactly "Tamil Nadu", "Bengaluru", "Kerala", "Other states".
Do not touch index.html, img/, data/club.json (club links and results, edited by hand) or data/past.json
(filled by the "Archive past races" GitHub workflow from races you drop); the daily job only rewrites data/events.json.
The page sorts by date, hides past dates,
shows "No upcoming events found" for an empty region, and builds the Open items list itself.

## City-by-city sweep (every run, every city below)

Search each city on its own; do not stop at a region-level search.
- Tamil Nadu: Chennai, Coimbatore, Madurai, Tiruchirappalli (Trichy), Salem, Tiruppur, Erode, Vellore, Tirunelveli,
  Thoothukudi, Thanjavur, Karur, Namakkal, Dindigul, Kanyakumari/Nagercoil, Hosur, Krishnagiri, Ooty/Nilgiris,
  Kodaikanal, Yercaud, Puducherry/Auroville, Pollachi, Udumalpet, Mettupalayam, Gobichettipalayam, Bhavani,
  Kumbakonam, Pudukkottai, Sivakasi, Virudhunagar, Rajapalayam, Ramanathapuram, Sivaganga, Karaikudi, Theni,
  Tenkasi, Cuddalore, Villupuram, Kallakurichi, Tiruvannamalai, Kanchipuram, Chengalpattu, Tambaram,
  Tiruvallur, Ranipet, Tirupattur, Dharmapuri, Nagapattinam, Mayiladuthurai, Ariyalur, Perambalur.
- Bengaluru: Bengaluru city, Whitefield, Electronic City, Hosur Road/NICE Road, Nandi Hills.
- Kerala: Kochi/Ernakulam, Thiruvananthapuram, Kozhikode, Thrissur, Kannur, Kollam, Kottayam, Alappuzha, Palakkad,
  Malappuram, Muvattupuzha, Munnar/Idukki, Vagamon, Wayanad, Chalakudy/Athirappilly.
- Other states (well-known races): Mumbai, Thane, Navi Mumbai, Pune, Delhi/New Delhi, Gurugram, Noida, Hyderabad,
  Kolkata, Ahmedabad, Vadodara, Jaipur, Goa, Indore, Bhopal, Chandigarh, Visakhapatnam, Mysuru, Mangaluru, Leh/Ladakh.

For every city, check at least: indiarunning.com/city/<City> (where the city has a page) and its search,
nextlap.in/city/<city>, district.in fitness/running listings for that city, and a web search
"<city> marathon OR half marathon OR 10K run <current year> <next year> registration".

## Where to look (discovery; always confirm on the official or registration page)

- FIRST check RacesIndia state pages, which list small-town races with their own domains:
  racesindia.com/races/india/tamil-nadu, /kerala, /karnataka, /maharashtra, /delhi, /telangana, /west-bengal
  (open every page with ?page=2, ?page=3 ... until no new races). Open each race page to get its official site,
  then confirm on that site. Also check greenmarathon.in (SBI Green Marathon city editions).
- For every Tamil Nadu district (all 38) and every Kerala district (all 14), web search
  "<district or town> marathon <this year> <next year>" and "<town> half marathon 10K run registration".
  Small-town races (for example Udumalpet, Konganapuram, Karimangalam, Ranipet, Peravoor) often have only
  their own .in/.com site or a MyRace (reg.myraceindia.com) / NovaRace form.
- Registration platforms: registrations.indiarunning.com, district.in, procam.in portals, racesregistrations.com,
  novarace.in, reg.myraceindia.com, konfhub.com, tesports.in, battlegroundindia.com, tickets.kynhood.com, mysamay.in, ifinish.in, each race's own site.
- AIMS calendar (aims-worldrunning.org/countries/3.html) for the big annual races.
- Aggregators (fatmarathoner.com, nextlap.in, finishers.com, worldsmarathons.com) are for discovery only, never a source.
- The site shows 5 rows per page per region, so long lists are fine.

## Club-run races (Tamil Nadu first)

Many small races are run by local running clubs and are announced only on the club's own site or registration form.
For each Tamil Nadu city above, also web search "<town> runners club marathon", "<town> runners 10K run" and
"<town> road runners half marathon". Club Instagram/Facebook posts may be used only to discover the race;
list it only once its own site or an official registration page (MyRace, NovaRace, District, IndiaRunning,
Ticketgenie, Konfhub) confirms it. If a club race keeps coming back, add it to the list below.

## Known annual races with their own sites (check every run)

These races sit on their own domain and are often missing from District, IndiaRunning and NextLap, so city searches miss them.
Open each site directly and list the next edition if its date is after today.
- Athirappilly Run (Chalakudy Central Rotary, Athirappilly, Thrissur): athirappillyrun.com, registration on reg.myraceindia.com.
  Held Feb to April each year. Missed on 2026-12-10 because the Kerala sweep had no Chalakudy/Athirappilly search and
  the race is not listed on the aggregators the sweep checks.
- When a new race like this is reported missing, add it to this list.
