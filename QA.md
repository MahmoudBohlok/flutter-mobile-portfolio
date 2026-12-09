# QA report · 9 December 2026

## Verified

- Cloned the public, pinned flutter-mobile-portfolio repository and inspected the full tracked tree. Its only file was README.md. There were no earlier assets, scripts or workflows. The personal username repository is private and outside the edit scope.
- Matched all 21 projects and 40 existing store preview URLs to the source. Three projects are open by default, with 18 grouped into two expandable collections.
- Checked 84 unique original external destinations with HTTP HEAD. 82 returned 200, including all 40 image URLs. The LinkedIn profile declined HEAD with 405 and is retained from the previously verified profile. Alfakhera’s Google Play listing returned 404. The refinement pass removed that dead link and retained its working Apple listing.
- Submitted the redesigned Markdown to GitHub’s Markdown rendering API. Its output contains two details sections and 42 image elements (40 remote previews and two repository assets). This did not create a commit or change a repository.
- Parsed both SVG files as XML. Rendered the hero locally in Edge and inspected its title, positioning, illustration and margins.
- Ran the calendar generator with real public data. The packaged snapshot records 57 active days from 20 September through 9 December 2026. No private project names are collected.
- Verified that animation is confined to illustration, glow and byline, with a reduced-motion override. The professional introduction is also readable as native Markdown.
- Workflow permissions are restricted to contents write, the refresh touches one generated SVG, and a zero diff skips the commit. The package contains no credentials.

## Limits

- The redesign is local. Live GitHub image proxy caching, animation playback, exact dark/mobile layout and the scheduled workflow have not been tested against a published revision. The static Edge preview is not evidence of live GitHub playback.
- Store screenshots remain on publisher-controlled URLs and can change. A successful request verifies availability at review time.
- GitHub can change the public calendar markup. A fetch or parse failure exits before replacing the saved calendar. Repository branch protection or disabled Actions can prevent future updates.
- These files target the public portfolio. Publishing there updates the pinned repository. Displaying a README directly on the profile Overview requires a public username-matching repository; that existing repository is private.
