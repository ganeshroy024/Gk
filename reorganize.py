#!/usr/bin/env python3
"""
Reorganize GK 2000+ questions HTML file.
Merges scattered sections into 13 unified topics with colorful design.
"""

import re
from collections import OrderedDict

INPUT_FILE = '/projects/sandbox/Gk/gk-2000-questions.html'
OUTPUT_FILE = '/projects/sandbox/Gk/gk-2000-questions.html'

# Define the 13 topics with their section ID matching rules
# Order matters - first match wins
TOPICS = OrderedDict([
    ('history', {
        'id': 'sec-history',
        'title': '\U0001f4dc \u09ad\u09be\u09b0\u09a4\u09c7\u09b0 \u0987\u09a4\u09bf\u09b9\u09be\u09b8',
        'match': ['history', 'india-extra'],
    }),
    ('geo', {
        'id': 'sec-geo',
        'title': '\U0001f30d \u09ad\u09c2\u0997\u09cb\u09b2 (\u09ad\u09be\u09b0\u09a4 \u0993 \u09ac\u09bf\u09b6\u09cd\u09ac)',
        'match': ['geo', 'geography'],
    }),
    ('polity', {
        'id': 'sec-polity',
        'title': '\u2696\ufe0f \u09b8\u0982\u09ac\u09bf\u09a7\u09be\u09a8 \u0993 \u09b0\u09be\u099c\u09a8\u09c0\u09a4\u09bf',
        'match': ['polity', 'constitution'],
    }),
    ('economy', {
        'id': 'sec-economy',
        'title': '\U0001f4b0 \u0985\u09b0\u09cd\u09a5\u09a8\u09c0\u09a4\u09bf',
        'match': ['economy'],
    }),
    ('physics', {
        'id': 'sec-physics',
        'title': '\u26a1 \u09aa\u09a6\u09be\u09b0\u09cd\u09a5\u09ac\u09bf\u099c\u09cd\u099e\u09be\u09a8',
        'match': ['physics'],
    }),
    ('chemistry', {
        'id': 'sec-chemistry',
        'title': '\U0001f9ea \u09b0\u09b8\u09be\u09df\u09a8',
        'match': ['chemistry', 'chem'],
    }),
    ('biology', {
        'id': 'sec-biology',
        'title': '\U0001f9ec \u099c\u09c0\u09ac\u09ac\u09bf\u099c\u09cd\u099e\u09be\u09a8',
        'match': ['biology', 'bio'],
    }),
    ('sports', {
        'id': 'sec-sports',
        'title': '\U0001f3c6 \u0996\u09c7\u09b2\u09be\u09a7\u09c1\u09b2\u09be',
        'match': ['sports'],
    }),
    ('awards', {
        'id': 'sec-awards',
        'title': '\U0001f3c5 \u09aa\u09c1\u09b0\u09b8\u09cd\u0995\u09be\u09b0 \u0993 \u09b8\u09ae\u09cd\u09ae\u09be\u09a8\u09a8\u09be',
        'match': ['awards'],
    }),
    ('books', {
        'id': 'sec-books',
        'title': '\U0001f4d6 \u09ac\u0987 \u0993 \u09b2\u09c7\u0996\u0995',
        'match': ['books'],
    }),
    ('days', {
        'id': 'sec-days',
        'title': '\U0001f4c5 \u0997\u09c1\u09b0\u09c1\u09a4\u09cd\u09ac\u09aa\u09c2\u09b0\u09cd\u09a3 \u09a6\u09bf\u09ac\u09b8',
        'match': ['days'],
    }),
    ('computer', {
        'id': 'sec-computer',
        'title': '\U0001f4bb \u0995\u09ae\u09cd\u09aa\u09bf\u0989\u099f\u09be\u09b0',
        'match': ['computer'],
    }),
    ('misc', {
        'id': 'sec-misc',
        'title': '\U0001f310 \u09b8\u09be\u09ae\u09cd\u09aa\u09cd\u09b0\u09a4\u09bf\u0995 \u0993 \u09ac\u09bf\u09ac\u09bf\u09a7',
        'match': ['current', 'misc', 'science', 'final', 'welfare', 'resources', 'institutions', 'space', 'scientists', 'ultimate'],
    }),
])


def classify_section(section_id):
    """Classify a section ID into one of 13 topics."""
    sid = section_id.lower()
    
    # Special handling for mixed sections
    # "sec-geo-polity-extra3" contains both geo and polity questions
    # We'll handle it as geo (first match) since geo comes before polity
    # But actually, looking at content, it's mixed - we'll split by checking content later
    # For now, classify by section ID using first-match logic
    
    # "sec-polity-eco-final" - has both polity and economy
    # "sec-bio-chem-final" - has both bio and chem
    # "sec-science-extra3", "sec-science-extra4", "sec-science-geo-final" - science/misc
    
    for topic_key, topic_info in TOPICS.items():
        for keyword in topic_info['match']:
            if keyword in sid:
                return topic_key
    
    # Default to misc
    return 'misc'


def parse_html(content):
    """Parse sections and their qblocks from the HTML, including orphaned qblocks between sections."""
    # Find all sections with their IDs and content
    section_pattern = re.compile(
        r'<section\s+id="([^"]+)">(.*?)</section>',
        re.DOTALL
    )
    
    sections = []
    last_end = 0
    last_section_id = None
    
    for match in section_pattern.finditer(content):
        # Check for orphaned qblocks between sections
        gap = content[last_end:match.start()]
        if gap and '<div class="qblock">' in gap:
            # Orphaned qblocks - assign them to the previous section's topic
            # or if no previous, treat as "history" (first section)
            orphan_id = last_section_id if last_section_id else 'sec-history'
            sections.append((orphan_id + '-orphan', gap))
        
        section_id = match.group(1)
        section_content = match.group(2)
        sections.append((section_id, section_content))
        last_end = match.end()
        last_section_id = section_id
    
    # Check for orphaned qblocks after the last section
    remaining = content[last_end:]
    if remaining and '<div class="qblock">' in remaining:
        orphan_id = last_section_id if last_section_id else 'sec-misc'
        sections.append((orphan_id + '-orphan', remaining))
    
    return sections


def extract_qblocks(section_content):
    """Extract all qblock divs from section content."""
    qblock_pattern = re.compile(r'<div class="qblock">.*?</div>', re.DOTALL)
    return qblock_pattern.findall(section_content)


def renumber_qblock(qblock_html, new_number):
    """Replace the question number in a qblock."""
    return re.sub(
        r'<span class="qnum">\d+</span>',
        f'<span class="qnum">{new_number}</span>',
        qblock_html
    )


def generate_html(topic_questions):
    """Generate the final HTML with all CSS and structure."""
    
    css = r"""@import url('https://fonts.googleapis.com/css2?family=Tiro+Bangla:ital@0;1&display=swap');

* { margin:0; padding:0; box-sizing:border-box; }
html { scroll-behavior: smooth; }

body {
  font-family: 'Tiro Bangla', serif;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 25%, #f093fb 50%, #f5576c 75%, #4facfe 100%);
  background-attachment: fixed;
  color: #2d3436;
  line-height: 1.9;
  padding: 15px;
  font-size: 17px;
}

.container {
  max-width: 1100px;
  margin: 0 auto;
  background: rgba(255,255,255,0.95);
  backdrop-filter: blur(10px);
  box-shadow: 0 20px 60px rgba(0,0,0,0.3);
  border-radius: 20px;
  overflow: hidden;
}

header {
  background: linear-gradient(135deg, #6a11cb 0%, #2575fc 30%, #43e97b 60%, #f9d423 100%);
  color: #fff;
  text-align: center;
  padding: 45px 20px;
  border-bottom: 5px solid #ffd700;
  position: relative;
  overflow: hidden;
}
header::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 60%);
  animation: headerShine 4s infinite;
}
@keyframes headerShine {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}
header h1 { font-size: 2.5em; font-weight: 900; text-shadow: 3px 3px 6px rgba(0,0,0,0.4); margin-bottom: 8px; position: relative; }
header h2 { font-size: 1.2em; font-weight: 500; color: #fff8dc; position: relative; }
header p { font-size: 1em; margin-top: 12px; opacity: 0.95; position: relative; }

/* Sections */
section { padding: 30px 25px; border-bottom: none; margin-bottom: 10px; }
section h2.section-title {
  background: linear-gradient(90deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
  color: #fff;
  padding: 16px 25px;
  border-radius: 14px;
  margin-bottom: 25px;
  font-size: 1.7em;
  text-align: center;
  box-shadow: 0 8px 25px rgba(102,126,234,0.4);
  text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
}

/* Question Blocks - VERY COLORFUL */
.qblock {
  background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
  border-left: 6px solid #e74c3c;
  margin-bottom: 20px;
  padding: 16px 20px;
  border-radius: 14px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  transition: all 0.3s ease;
}
.qblock:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 25px rgba(0,0,0,0.2);
}
.qblock:nth-child(4n+1) { background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%); border-left-color: #00b894; }
.qblock:nth-child(4n+2) { background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%); border-left-color: #e17055; }
.qblock:nth-child(4n+3) { background: linear-gradient(135deg, #d4fc79 0%, #96e6a1 100%); border-left-color: #00cec9; }
.qblock:nth-child(4n+4) { background: linear-gradient(135deg, #f3e7e9 0%, #e3eeff 100%); border-left-color: #6c5ce7; }

.qblock .q { color: #2d3436; font-weight: 700; font-size: 1.05em; margin-bottom: 8px; }
.qblock .q .qnum {
  background: linear-gradient(135deg, #6c5ce7, #a29bfe);
  color: #fff;
  padding: 3px 12px;
  border-radius: 50px;
  font-size: 0.82em;
  margin-right: 10px;
  display: inline-block;
}

.qblock .a { color: #d63031; font-weight: 700; margin: 8px 0; font-size: 1.02em; }
.qblock .a .lbl {
  background: linear-gradient(135deg, #fdcb6e, #ffeaa7);
  color: #d63031;
  padding: 3px 12px;
  border-radius: 6px;
  font-weight: 800;
  margin-right: 8px;
  display: inline-block;
}
.qblock .a .ans { color: #d63031; font-weight: 800; }

.qblock .ex {
  color: #2d3436;
  font-size: 0.95em;
  background: linear-gradient(135deg, #dfe6e9 0%, #b2bec3 100%);
  padding: 10px 14px;
  border-radius: 10px;
  border-left: 4px solid #0984e3;
  margin-top: 10px;
}
.qblock .ex .lbl { color: #0984e3; font-weight: 800; }

/* Hamburger Menu */
.hamburger-btn {
  position: fixed;
  top: 15px;
  left: 15px;
  z-index: 10001;
  background: linear-gradient(135deg, #6c5ce7, #a29bfe);
  color: #fff;
  border: none;
  font-size: 26px;
  width: 48px;
  height: 48px;
  border-radius: 12px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4px 15px rgba(108,92,231,0.4);
}
.side-nav-overlay { position:fixed; top:0; left:0; width:100%; height:100%; background:rgba(0,0,0,0.6); z-index:10002; display:none; }
.side-nav-overlay.active { display:block; }
.side-nav {
  position: fixed;
  top: 0;
  left: -320px;
  width: 300px;
  height: 100%;
  background: linear-gradient(180deg, #2d3436 0%, #636e72 100%);
  z-index: 10003;
  transition: left 0.3s ease;
  overflow-y: auto;
  box-shadow: 5px 0 20px rgba(0,0,0,0.4);
}
.side-nav.active { left: 0; }
.side-nav-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px;
  background: linear-gradient(135deg, #6c5ce7, #a29bfe);
}
.side-nav-header h3 { color: #fff; font-size: 1.2em; }
.side-nav-close { background:none; border:none; color:#fff; font-size:28px; cursor:pointer; }
.side-nav ul { list-style:none; padding:10px 0; }
.side-nav ul li { border-bottom: 1px solid rgba(255,255,255,0.1); }
.side-nav ul li a {
  display: block;
  padding: 14px 20px;
  color: #dfe6e9;
  text-decoration: none;
  font-size: 1em;
  transition: all 0.2s;
}
.side-nav ul li a:hover { background: rgba(108,92,231,0.3); color: #ffd700; padding-left: 28px; }

/* Back to top */
.back-to-top {
  position: fixed;
  bottom: 20px;
  right: 20px;
  background: linear-gradient(135deg, #e74c3c, #fd79a8);
  color: #fff;
  border: none;
  width: 48px;
  height: 48px;
  border-radius: 50%;
  font-size: 22px;
  cursor: pointer;
  box-shadow: 0 4px 15px rgba(231,76,60,0.4);
  z-index: 9999;
}

.badge { display:inline-block; background:linear-gradient(135deg,#e74c3c,#fd79a8); color:#fff; padding:3px 10px; border-radius:50px; font-size:.82em; margin-left:8px; }

footer {
  background: linear-gradient(135deg, #2d3436, #636e72);
  color: #dfe6e9;
  text-align: center;
  padding: 30px 20px;
}

@media print { body{background:#fff;padding:0} .container{box-shadow:none} .qblock{page-break-inside:avoid} }"""

    nav_items = [
        ('sec-history', '\U0001f4dc \u09ad\u09be\u09b0\u09a4\u09c7\u09b0 \u0987\u09a4\u09bf\u09b9\u09be\u09b8'),
        ('sec-geo', '\U0001f30d \u09ad\u09c2\u0997\u09cb\u09b2'),
        ('sec-polity', '\u2696\ufe0f \u09b8\u0982\u09ac\u09bf\u09a7\u09be\u09a8 \u0993 \u09b0\u09be\u099c\u09a8\u09c0\u09a4\u09bf'),
        ('sec-economy', '\U0001f4b0 \u0985\u09b0\u09cd\u09a5\u09a8\u09c0\u09a4\u09bf'),
        ('sec-physics', '\u26a1 \u09aa\u09a6\u09be\u09b0\u09cd\u09a5\u09ac\u09bf\u099c\u09cd\u099e\u09be\u09a8'),
        ('sec-chemistry', '\U0001f9ea \u09b0\u09b8\u09be\u09df\u09a8'),
        ('sec-biology', '\U0001f9ec \u099c\u09c0\u09ac\u09ac\u09bf\u099c\u09cd\u099e\u09be\u09a8'),
        ('sec-sports', '\U0001f3c6 \u0996\u09c7\u09b2\u09be\u09a7\u09c1\u09b2\u09be'),
        ('sec-awards', '\U0001f3c5 \u09aa\u09c1\u09b0\u09b8\u09cd\u0995\u09be\u09b0 \u0993 \u09b8\u09ae\u09cd\u09ae\u09be\u09a8\u09a8\u09be'),
        ('sec-books', '\U0001f4d6 \u09ac\u0987 \u0993 \u09b2\u09c7\u0996\u0995'),
        ('sec-days', '\U0001f4c5 \u0997\u09c1\u09b0\u09c1\u09a4\u09cd\u09ac\u09aa\u09c2\u09b0\u09cd\u09a3 \u09a6\u09bf\u09ac\u09b8'),
        ('sec-computer', '\U0001f4bb \u0995\u09ae\u09cd\u09aa\u09bf\u0989\u099f\u09be\u09b0'),
        ('sec-misc', '\U0001f310 \u09b8\u09be\u09ae\u09cd\u09aa\u09cd\u09b0\u09a4\u09bf\u0995 \u0993 \u09ac\u09bf\u09ac\u09bf\u09a7'),
    ]

    nav_html = ''
    for sec_id, label in nav_items:
        nav_html += f'    <li><a href="#{sec_id}" onclick="closeNav()">{label}</a></li>\n'

    sections_html = ''
    global_qnum = 0
    
    for topic_key, topic_info in TOPICS.items():
        questions = topic_questions.get(topic_key, [])
        if not questions:
            # Still create the section even if empty
            sections_html += f'\n<section id="{topic_info["id"]}">\n'
            sections_html += f'<h2 class="section-title">{topic_info["title"]}</h2>\n'
            sections_html += '</section>\n'
            continue
        
        sections_html += f'\n<section id="{topic_info["id"]}">\n'
        sections_html += f'<h2 class="section-title">{topic_info["title"]} <span class="badge">{len(questions)}</span></h2>\n'
        
        for qblock in questions:
            global_qnum += 1
            renumbered = renumber_qblock(qblock, global_qnum)
            sections_html += renumbered + '\n'
        
        sections_html += '</section>\n'

    html = f'''<!DOCTYPE html>
<html lang="bn">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>\u09b8\u09be\u09a7\u09be\u09b0\u09a3 \u099c\u09cd\u099e\u09be\u09a8 \u09e8\u09e6\u09e6\u09e6+ | \u09b8\u09b0\u0995\u09be\u09b0\u09bf \u099a\u09be\u0995\u09b0\u09bf \u09aa\u09cd\u09b0\u09b8\u09cd\u09a4\u09c1\u09a4\u09bf</title>
<style>
{css}
</style>
</head>
<body>
<button class="hamburger-btn" onclick="openNav()">&#9776;</button>
<div class="side-nav-overlay" id="overlay" onclick="closeNav()"></div>
<nav class="side-nav" id="sidenav">
  <div class="side-nav-header">
    <h3>\U0001f4da \u09ac\u09bf\u09b7\u09df\u09b8\u09c2\u099a\u09bf</h3>
    <button class="side-nav-close" onclick="closeNav()">&#10005;</button>
  </div>
  <ul>
{nav_html}  </ul>
</nav>
<button class="back-to-top" onclick="window.scrollTo({{top:0,behavior:'smooth'}})">&#8679;</button>

<div class="container">
<header>
  <h1>\u09b8\u09be\u09a7\u09be\u09b0\u09a3 \u099c\u09cd\u099e\u09be\u09a8 \u09e8\u09e6\u09e6\u09e6+</h1>
  <h2>\u09b8\u09b0\u0995\u09be\u09b0\u09bf \u09aa\u09cd\u09b0\u09a4\u09bf\u09af\u09cb\u0997\u09bf\u09a4\u09be\u09ae\u09c2\u09b2\u0995 \u09aa\u09b0\u09c0\u0995\u09cd\u09b7\u09be\u09b0 \u09b8\u0982\u0995\u09b2\u09a8</h2>
  <p>WBCS \u2022 SSC \u2022 Railway \u2022 Bank \u2022 UPSC \u2022 PSC \u2022 Police</p>
</header>
{sections_html}
<footer>
  <p>\u09b8\u09b0\u09cd\u09ac\u09ae\u09cb\u099f {global_qnum}\u099f\u09bf \u09aa\u09cd\u09b0\u09b6\u09cd\u09a8 \u0993 \u0989\u09a4\u09cd\u09a4\u09b0 | \u09b8\u09b0\u0995\u09be\u09b0\u09bf \u099a\u09be\u0995\u09b0\u09bf \u09aa\u09cd\u09b0\u09b8\u09cd\u09a4\u09c1\u09a4\u09bf\u09b0 \u099c\u09a8\u09cd\u09af \u09b8\u0982\u0995\u09b2\u09bf\u09a4</p>
</footer>
</div>

<script>
function openNav() {{
  document.getElementById('sidenav').classList.add('active');
  document.getElementById('overlay').classList.add('active');
}}
function closeNav() {{
  document.getElementById('sidenav').classList.remove('active');
  document.getElementById('overlay').classList.remove('active');
}}
</script>
</body>
</html>'''

    return html, global_qnum


def main():
    # Read the input file
    with open(INPUT_FILE, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Parse sections
    sections = parse_html(content)
    print(f"Found {len(sections)} sections")
    
    # Classify and collect questions by topic
    topic_questions = {key: [] for key in TOPICS.keys()}
    total_questions = 0
    
    for section_id, section_content in sections:
        topic = classify_section(section_id)
        qblocks = extract_qblocks(section_content)
        topic_questions[topic].extend(qblocks)
        total_questions += len(qblocks)
        print(f"  {section_id} -> {topic} ({len(qblocks)} questions)")
    
    print(f"\nTotal questions collected: {total_questions}")
    print("\nQuestions per topic:")
    for key, questions in topic_questions.items():
        print(f"  {key}: {len(questions)}")
    
    # Generate new HTML
    html, final_count = generate_html(topic_questions)
    
    # Write output
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"\nOutput written to {OUTPUT_FILE}")
    print(f"Final question count: {final_count}")


if __name__ == '__main__':
    main()
