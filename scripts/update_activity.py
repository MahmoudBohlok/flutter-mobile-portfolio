"""Render the most recent 12 calendar weeks using GitHub's published activity levels."""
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
    start = last - timedelta(days=77 + (last.weekday()+1)%7)
    cells = []
    for index in range((last-start).days+1):
        day = start + timedelta(days=index)
        level = parser.days[day]
        if not 0 <= level <= 4:
            raise ValueError("Unknown GitHub contribution level")
        x = 28 + 20*(index//7)
        y = 53 + 16*(index%7)
        cells.append(f'<rect x="{x}" y="{y}" width="15" height="12" rx="2" fill="{COLORS[level]}"/>')
    span = f"{start:%d %b} – {last:%d %b %Y}"
    active = sum(parser.days[start+timedelta(days=i)]>0 for i in range((last-start).days+1))
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 185" role="img" aria-labelledby="t d">
<title id="t">Contribution calendar, {span}</title><desc id="d">{active} active days. Each column is one week, Sunday first. Darker cells indicate higher activity.</desc>
<rect width="580" height="185" rx="12" fill="#f4f3e9"/>
<g font-family="Verdana,sans-serif" fill="#173e38"><text x="28" y="32" font-size="16">Contribution calendar</text>
<text x="298" y="83" font-family="Georgia,serif" font-size="46">{active}</text>
<text x="299" y="106" font-size="16">active days</text><text x="299" y="143" font-size="14">{span}</text></g>
""" + "\n".join(cells) + "\n</svg>\n"
    TARGET.write_text(svg, encoding="utf-8")

if __name__ == "__main__":
    main()
