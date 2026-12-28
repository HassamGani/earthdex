---
name: report-earth-discovery
description: Checklist for getting a finding about the Earth ready to share or add to Earthdex. Covers any kind of feature or signal, including craters, landslides, volcanic change, gas plumes, buried structures, archaeological sites, fossils and wrecks, and finds about language and history, such as decipherments, word origins, lost texts and corrected records. Use this whenever someone wants to add, submit, announce or write up a discovery or candidate, or asks "is this real?" or "is this new?" about something found in lidar, satellite, radar, sonar, map, field, text or archive data.
---

# Reporting a finding to Earthdex

Work through the location question first, then the five checks. Run the checks you can and record them in the write-up. When a check cannot be done, say so. Match the effort to the claim.

## 0. Can the location be published?

Decide this before you create a branch, commit a file or upload an image. A pull request is public from the first push, and so is every commit in it.

Ask one question: **could someone use the exact spot to loot, poach, damage or disturb it, or to harm people?** If yes, or if you are not sure, withhold it. You can ask a maintainer to make it public later, but you cannot take a published location back.

| `location: withheld` | `location: public` |
|---|---|
| New or little-known archaeology: earthworks, buried walls, burials, rock art | Craters and other landforms |
| Sacred or ceremonial places | Landslides, floods, erosion and river change |
| Fossil sites and meteorites | Volcanoes, faults and sinking ground |
| Caves | Glaciers, sea ice and coastlines |
| Shipwrecks, aircraft wrecks, and lost cargo or anchors | Gas plumes, oil slicks, fires and heat |
| Nests, dens, spawning grounds and habitats of rare or hunted species | Forest loss, mining and other large changes to the land |
| Fragile living things that visitors could ruin, such as record-old trees or untouched reefs | Sounds, waves and weather |
| Graves and human remains of any age, including mass graves and crash sites | |
| Gold, gemstones and other finds that could start illegal digging | |
| Isolated communities, or anything that points to a private person | |
| Weak points in dams, pipelines, cables, power or military sites | |

**Hard cases:**

- **The find is about something else at a well-known site,** such as erosion beside a listed fort. It can be public if an official or scholarly source already publishes the exact spot. Name that source in `location_reason`. A forum post or a pin on a map does not count. If `kind` itself is a site, wreck, cave or fossil, the checker always requires `withheld`.
- **You found something new at a known site.** Withhold it if the new part could be looted, such as an unexcavated tomb.
- **It might be natural or it might be archaeology.** Withhold it until an expert rules archaeology out.
- **A public find has something sensitive beside it,** such as burials exposed by a landslide. Withhold the whole entry, or leave the sensitive part out and report it privately.
- **One item in a group is sensitive.** Withhold the whole group, or submit that item separately.
- **The find is a shipwreck.** Always withhold it, even in deep water, because salvagers can reach it. Leave out the depth, the distance from shore and the ship's name if they would lead someone there. A warship usually still belongs to its country and may be a war grave, so tell that country's navy or heritage agency too.
- **A wreck is leaking or is a danger to ships.** Tell the coast guard or maritime authority at once. An entry about the oil slick can be public. Only name or point to the wreck if `location_reason` can say that an official list already records it there, and that it is a modern commercial ship with no known graves or valuable cargo. Otherwise, leave the wreck out.
- **It could explode or hurt someone,** such as old bombs, mines or an open shaft. Tell the police or emergency services at once, and do not go near it. Withhold it until they say it is safe.
- **It looks like a crime,** such as illegal mining, logging or fishing. Report it to the authority first. Withhold it if publishing could warn the people involved or put local people at risk.
- **The site is already being looted or destroyed.** Report it at once, and still withhold it.

**Use `location: none` only for** `linguistics` and `history` finds that are not about a place, such as a word origin, a decipherment of a published text or a corrected date. If the claim depends on an object or site that nobody has recorded before, use `withheld`, even if the claim is about its text. If the text came from a tomb or similar, say in `location_reason` why there is nothing to protect, for example because the object is in a named museum.

### Report a withheld find before you submit it

Earthdex never receives the real location and does not notify anyone. The finder has to report it, and this comes **before** the pull request:

1. **Find who is responsible.** Look up the official body for that country and type of find, and take the contact details from its own website. This is usually the national or regional heritage agency for archaeology, the heritage or maritime agency for wrecks, a geological survey or natural history museum for fossils and meteorites, and the wildlife agency for species. If you cannot find one, use a relevant expert at a university or museum. Check whether local law sets a deadline or a form.
2. **Write the report with the finder.** Include the exact location, the real images and measurements, how it was found, how sure you are, and the finder's contact details. Ask them to confirm that they received it, and whether they object to an entry without the location.
3. **Let the finder send it.** If you are an AI agent, show them the report and the recipient, and do not send anything without their clear approval. The agency's own reporting form is fine, but never put the location in a public issue, comment or post.
4. **Record it.** Put the organization and the date it was sent in `reported_to`, such as "National heritage agency, 2026-12-27". Never fill this in for a report that has not been sent.
5. **Follow up.** If they ask you to wait or not to publish, do that. If an expert confirms the find, ask whether they agree to be named in `vouched_by`.

### Write an entry with a withheld location

Withholding the location does not make a weak entry. Readers can still judge the work, so give them:

- **What it is:** a plain description with rounded size and height, a sketch and a coarse chart.
- **How it was found:** the data, the method, how much ground was searched and how many candidates were looked at.
- **Why to believe it:** how you tested the method, for example with hidden fake sites or known ones, how often it was wrong, and what else this could be.
- **Whether it is new:** which registers were checked and what they do not cover.
- **Who knows:** the authority it was reported to, and any expert who vouches for it.
- **Proof for later:** the fingerprint of the real files.

Then protect the place:

- **Give only a country or broad region.** Leave `coords` empty. Set `country` to shade the whole country on the globe, using a name from `scripts/countries.json`. Leave `country` out for finds at sea, or if the country and the type of site together give it away.
- **Keep place names out** of the id, title, text, filenames, branch name, commit messages and PR description.
- **Do not publish any real picture of the place.** That covers photos, lidar and satellite images, and plans traced from them. Cropping, blurring or turning a picture does not help, because it can still be matched to open data. The checker blocks picture files.
- **Use an illustration.** Run `python3 scripts/protect.py sketch --shape ring --size 67 --height 0.7 --setting forest` and paste the result into the finding. The site draws a made-up picture from those rounded facts and labels it as an illustration. Use your own values, not the ones in this example. Leave `sketch` out if no shape fits.
  - Shapes: `ring` (a round bank or ditch), `square` (a four-sided bank, ditch or wall line), `mound` (one raised mound or platform), `cluster` (a group of small mounds), `line` (a road, wall or long bank), `pits` (a group of pits or hollows), `hull` (an old wooden wreck), `ship` (a modern steel wreck).
  - Settings: `forest`, `grassland`, `desert`, `farmland`, `mountain`, `coast`, `seabed`.
- **Make charts coarse.** Run `python3 scripts/protect.py chart` on your CSV or finding. Precise profiles can be matched to open data too, so the checker blocks them, along with data tables.
- **Keep the real files as proof.** Run `python3 scripts/protect.py seal` on them. Publish the fingerprint in `evidence_commitment`, keep the secret and the files private, and give the files to the authority you report to.
- **Keep it out of code and data.** Remove coordinates, bounding boxes, tile and scene IDs, and download queries from scripts, tables, notebooks and any linked repo.
- **Consider waiting.** If the region and the type of site together give it away, do not publish yet.
- **Consult Indigenous or local communities** connected to the place, and record it in `community_contact`. If they ask you not to publish, don't.
- **Do not visit, dig or collect without permission**, and do not suggest that readers do.

To be able to prove later that you knew the place, run `python3 scripts/commit_location.py`. Publish the hash and keep the secret and the exact location private.

If a coordinate is pushed by mistake, contact a maintainer. A later commit does not remove it.

## 1. Is it new?

- **Check more than one source, on the day you submit.**
- **Search by name and by location for public finds.** For withheld finds, search registers by region or download a copy and search it on your own machine. Do not type the exact location into a web service.
- **Check whether the source covers the area.** No match means little where a register is incomplete, and many are.
- **Treat a failed lookup as unknown.** It is not a "no match".
- **Look at old maps, older imagery and local knowledge.** People who live there may have known about it for generations. If so, use `claim_type: rediscovery` or `confirmation` and credit them.
- **Write down which sources you checked and when**, in `known_check`.

| Kind of finding | Where to check | Where to report |
|---|---|---|
| Impact craters | Earth Impact Database, geological maps, published crater studies | Paper or research note |
| Volcanic change | Smithsonian Global Volcanism Program, the local observatory | Local volcano observatory |
| Landslides and ground movement | National landslide inventories, geological survey | Geological survey, and emergency services if people are at risk |
| Methane and other plumes | Public plume catalogs, facility registers | Operator or regulator |
| Archaeology | National heritage register, Pleiades for the ancient Mediterranean, a local archaeologist | National or regional heritage authority |
| Fossils | Paleobiology Database, local museum or university | Land manager, museum or geological survey |
| Wrecks | Hydrographic office, national wreck register | Maritime heritage authority |
| Caves | National caving organisation | Caving organisation or land manager |
| Rare species | GBIF, IUCN Red List | Conservation agency |
| Scripts, inscriptions and manuscripts | Published editions and corpora for that script, the holding library's catalogue, Trismegistos for ancient texts | The holding institution, or a specialist in that script |
| Word origins and language links | Etymological dictionaries, Glottolog, published comparative studies | A specialist in that language family, and the community that speaks it |
| Historical records | Library and archive catalogues, scholarly editions, recent papers | The archive that holds the source |

If a find shows an immediate danger to people, contact the responsible authority before you write anything up.

## 2. Is it real?

**Check the inputs**

- **Make sure the data is complete** and that you know its resolution, date and coordinate system.
- **Check your positions against a feature you already know.** Datum and projection mistakes can move a point by hundreds of metres.

**Rule out the ordinary**

- **Lidar and elevation models:** tile seams, flight-line stripes, interpolation over water or gaps, vegetation filtering, and modern ditches, tracks, quarries and drainage.
- **Optical imagery:** shadows, cloud edges, compression, mosaic seams, crop patterns and recent building work.
- **Radar:** layover, shadow, atmospheric delay, soil moisture and phase unwrapping errors.
- **Multispectral and gas data:** bright or dark surfaces that mimic the signal, thin cloud, and calibration stripes.
- **Sonar:** survey-line artifacts, fish, gas and side-lobe echoes.
- **Texts and archives:** copying errors, forgeries, bad provenance, machine transcription mistakes, dates in another calendar, and later sources that all copy one earlier source.
- **Language comparison:** chance resemblance, loanwords, and words picked because they fit.
- **Shape alone is weak evidence.** Nature makes circles, lines and rectangles. So do farmers.

**Test language and history finds**

- **Test a decipherment on text you did not use to build it.** Fix the sign values first, then report how much of the new text they explain.
- **Try the same method on something false:** shuffled text, an unrelated language or a random word list. Report how often that also "works".
- **Go back to the original** or a good photo of it, not a transcription or translation.
- **Count sources as independent only if neither copied the other.**
- **Do not rely on an AI translation alone.** Have someone who reads the language check it, and say who.

**Test it**

- **Look for it in a second source:** another sensor, date, angle or processing run. When that works, set `status: multi-source`.
- **Run the same search on similar ground where you expect nothing.** Report both counts.
- **Check that your method finds known examples** without being told where they are.
- **For change over time, compare the same season and the same sensor**, and show how much stable ground nearby appears to change.
- **Check whether the size, age and setting are physically or historically possible.**
- **Set your rules before you look**, and say which tests you added afterwards.

## 3. What exactly are you claiming?

- **Say "candidate" until someone independent has confirmed it.** The statuses are:
  - `candidate`: one source, or not yet checked
  - `multi-source`: seen in independent data
  - `expert-reviewed`: a named specialist has looked at it, listed in `vouched_by`
  - `ground-confirmed`: checked on site with permission by a qualified person, listed in `vouched_by`
  - `source-confirmed`: checked against the original document or object by a qualified person, listed in `vouched_by`
- **Readers cannot check a withheld location.** Treat the entry as unverified until an expert who received the location vouches for it.
- **Separate what you measured from what you infer.** "A 40 m rectangular bank, 0.5 m high" is measured. "A Roman fort" is inferred.
- **Give uncertainties**, and only the precision the data supports.
- **Report null results with their limits:** the area searched, the resolution and the smallest feature you could have seen.

## 4. Can you publish the data and images?

- **Check the license before you attach an image.** Entries are published under CC BY 4.0. Google Earth, Bing, Esri and most commercial imagery cannot be relicensed that way.
- **Good defaults:** Sentinel-1 and Sentinel-2, Landsat and USGS 3DEP lidar, credited as each provider asks. National lidar programs vary, so read their terms.
- **Fill in `data.source` and `data.license`.**
- **Get the credit right:** who collected the data, who measured it and who found the feature.

## 5. Can someone else check it?

- **Have one script produce every number you quote**, and test it on a fresh copy.
- **Keep raw data out of git.** Link the dataset and attach the script. For withheld finds, describe the dataset without naming the tile.
- **Put related candidates from one search into a single entry** with `batch_count` and a CSV or JSON table. If any one of them is sensitive, the whole entry is withheld. Leave the table out then, and give the count and rounded ranges in the text.
- **If it turns out to be wrong, withdraw it** with `withdrawn: true` and a dated note under `## Corrections`. Do not delete it.

## Writing the entry

- `topic` is what the claim is about, from `scripts/topics.json`. Change caused by people is `environment`. A site is `archaeology`, what a text says or means is `linguistics`, and other finds about the human past are `history`.
- `unesco` lists 1 to 5 terms from the UNESCO Thesaurus, spelled as in `scripts/unesco_terms.json`. Choose the most specific ones that fit. Broader terms are added for you.
- `categories` is how you found it: 1 to 3 methods from `scripts/categories.json`, main one first.
- `short_description` is a plain-English line of up to 120 characters.
- `claim` is 1 or 2 sentences for a specialist: what was found, the key number, and whether it is a candidate.
- The body has the five short sections in the template, about 250 to 500 words in total. Put long tables and logs in `findings/code/<id>/`.

### Viewers

| `viewer:` | Required fields | Allowed if not public |
|---|---|---|
| `data-plot` (or `graph`) | `viewer_data.plot.series[*]` with a `label` and `points` as `[x, y]` or `[x, y, yerr]` | Yes, but coarse if withheld |
| `sketch` | `sketch` with `shape`, `size_m`, `height_m` and `setting` | Withheld only |
| `before-after` | `images.before` and `images.after` | Not if withheld |
| `satellite-cutout` | `images.cutout`, or `coords` if public | Not if withheld |
| `earth-map` | `viewer_data.earth_map` with `footprints` or `points` | No |
| `figure` | `images.figure` | Not if withheld |

Images are at most 150 KB each and other files at most 500 KB. A 512×512 WebP at quality 82 usually fits. This command also drops EXIF:

```bash
python3 -c 'from PIL import Image; Image.open("raw.png").convert("RGB").resize((512,512)).save("cutout.webp", quality=82, exif=b"")'
```

## Submitting

1. Turn on the pre-commit check: `git config core.hooksPath .githooks`.
2. Copy `findings/_template.md` to `findings/<your-id>.md`. The `id` must match the filename.
3. Run `python3 scripts/check_finding.py --offline findings/<your-id>.md` **before your first commit**.
4. If the location is withheld, confirm with the finder that the report to the authority has been sent, and that `reported_to` says who and when.
5. Get the finder's go-ahead, then open a pull request. Passing PRs merge automatically, including withheld ones, so nobody will catch a location you missed.

You can edit your own entry at any time from the same GitHub account. Only a maintainer can change an entry to `public`.

## Follow-ups

Anyone can add a check, correction or new data to an existing finding without editing it. Read the finding and its existing follow-ups first. Then copy `findings/followups/_template.md` to `findings/followups/<parent-id>/<your-slug>.md`. If the parent is withheld, the same location rules apply to the follow-up.
