"""Render the last 365 days using GitHub's published activity levels."""
from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

TARGET = Path(__file__).resolve().parents[1] / "assets" / "activity.svg"
COLORS = ["#d7ddd5", "#a4c5ae", "#6ba38f", "#387568", "#174d47"]

class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == "td" and "data-date" in fields and "data-level" in fields:
            self.days[date.fromisoformat(fields["data-date"])] = int(fields["data-level"])

def main():
    parser = Calendar()
    req = Request("https://github.com/users/MahmoudBohlok/contributions",
                  headers={"User-Agent": "mobile-portfolio-calendar"})
    with urlopen(req, timeout=25) as response:
        parser.feed(response.read().decode())
    last = max(parser.days)
    start = last - timedelta(days=364)
    cells = []
    for index in range((last-start).days+1):
        day = start + timedelta(days=index)
        level = parser.days[day]
        if not 0 <= level <= 4:
            raise ValueError("Unknown GitHub contribution level")
        x = 28 + 16*((index+(start.weekday()+1)%7)//7)
        y = 82 + 15*((day.weekday()+1)%7)
        cells.append(f'<rect x="{x}" y="{y}" width="13" height="12" rx="2" fill="{COLORS[level]}"/>')
    span = f"{start:%d %b %Y} – {last:%d %b %Y}"
    active = sum(parser.days[start+timedelta(days=i)]>0 for i in range((last-start).days+1))
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 206" role="img" aria-labelledby="t d">
<title id="t">Contribution calendar, {span}</title><desc id="d">{active} active days. Each column is one week, Sunday first. Darker cells indicate higher activity.</desc>
<rect width="900" height="206" rx="12" fill="#f4f3e9"/>
<g font-family="Verdana,sans-serif" fill="#173e38"><text x="28" y="32" font-size="16">Last 365 days</text>
<text x="705" y="39" font-family="Georgia,serif" font-size="32">{active}</text>
<text x="775" y="38" font-size="16">active days</text><text x="28" y="58" font-size="14">{span}</text></g>
""" + "\n".join(cells) + "\n</svg>\n"
    TARGET.write_text(svg, encoding="utf-8")

if __name__ == "__main__":
    main()
